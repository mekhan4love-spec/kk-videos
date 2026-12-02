#!/usr/bin/env python3
"""Voice -> tightened voice.wav + word frames + caption chunks.

usage: python3 voice_prep.py raw_voice.mp3 script.txt <project_dir> [--gap 0.30] [--twist-gap 0.50] [--no-tighten]

What it does (no speed change, ever: only silences are shortened):
 1. faster-whisper (base.en, CPU int8) word timestamps on the raw take.
    Falls back to the kit's timing.py (script/silence alignment) if faster-whisper is missing.
 2. Every pause between words longer than --gap is cut down to --gap
    (the pause before the LAST sentence -- the twist -- is cut to --twist-gap instead).
    Lead-in is trimmed to 0.08 s, the tail to 0.6 s. Cuts use 12 ms crossfades.
 3. High-pass 70 Hz + gentle compression (2:1) -> <project>/voice.wav (48 kHz mono).
 4. Script words are matched to whisper words (difflib), so captions show the SCRIPT spelling
    ("1720", "Then") even when whisper mishears; unmatched words are interpolated.
 5. Writes:
      <project>/web/words.js      export const TOTAL, W=[{w,f}], S=[sentence start frames], at(word, n=1)
      <project>/work/words.json   [{w, start, end, f}]  (seconds after tightening, f = frame at 30 fps)
      <project>/work/captions.json  caption chunks [[from, to, [[WORD, frame], ...]], ...] for tools/captions.py
"""
import argparse, difflib, json, os, re, subprocess, sys
import numpy as np

SR = 48000
FPS = 30


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def save(path, x):
    p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=8:release=120:makeup=1.5",
                        "-c:a", "pcm_s16le", path], input=x.astype(np.float32).tobytes())
    if p.returncode:
        sys.exit("ffmpeg write failed")


def whisper_words(path):
    from faster_whisper import WhisperModel
    m = WhisperModel("base.en", device="cpu", compute_type="int8")
    import subprocess as _sp, numpy as _np
    _raw = _sp.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    path = _np.frombuffer(_raw, _np.float32)  # decode with ffmpeg (newer PyAV breaks faster-whisper's decoder)
    segs, _ = m.transcribe(path, word_timestamps=True, beam_size=5, vad_filter=False)
    out = []
    for s in segs:
        for w in s.words:
            out.append({"w": w.word.strip(), "start": float(w.start), "end": float(w.end)})
    return out


def norm(t):
    t = t.lower().replace("’", "'")
    return re.sub(r"[^a-z0-9']", "", t)


def script_tokens(text):
    return [t for t in re.split(r"\s+", text.strip()) if t]


def tighten(x, words, gap, twist_gap, twist_idx):
    """Return new audio and a function mapping old time -> new time."""
    cuts = []  # (old_start, old_end) segments to remove
    lead = words[0]["start"] - 0.08
    if lead > 0:
        cuts.append((0.0, lead))
    for i in range(1, len(words)):
        a, b = words[i - 1]["end"], words[i]["start"]
        g = twist_gap if i == twist_idx else gap
        if b - a > g + 0.02:
            mid = (a + b) / 2
            cuts.append((max(a, mid - (b - a - g) / 2), min(b, mid + (b - a - g) / 2)))
    tail_end = words[-1]["end"] + 0.6
    dur = len(x) / SR
    if tail_end < dur:
        cuts.append((tail_end, dur))
    xf = int(0.012 * SR)
    pieces, pos = [], 0
    for a, b in cuts:
        ia, ib = int(a * SR), int(b * SR)
        pieces.append((pos, ia))
        pos = ib
    pieces.append((pos, len(x)))
    out = np.zeros(0, np.float32)
    for (s, e) in pieces:
        seg = x[max(0, s):max(0, e)].copy()
        if len(seg) == 0:
            continue
        if len(out) >= xf and len(seg) >= xf:
            ramp = np.linspace(0, 1, xf, dtype=np.float32)
            out[-xf:] = out[-xf:] * (1 - ramp) + seg[:xf] * ramp
            seg = seg[xf:]
        out = np.concatenate([out, seg])

    def remap(t):
        removed = 0.0
        for a, b in cuts:
            if t >= b:
                removed += b - a
            elif t > a:
                removed += t - a
        n_x = sum(1 for a, b in cuts if b <= t and a > 0)
        return max(0.0, t - removed - n_x * 0.012)
    return out, remap


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("voice"); ap.add_argument("script"); ap.add_argument("project")
    ap.add_argument("--gap", type=float, default=0.30)
    ap.add_argument("--twist-gap", type=float, default=0.50)
    ap.add_argument("--no-tighten", action="store_true")
    a = ap.parse_args()
    os.makedirs(os.path.join(a.project, "work"), exist_ok=True)
    os.makedirs(os.path.join(a.project, "web"), exist_ok=True)
    text = open(a.script).read()
    toks = script_tokens(text)
    x = load(a.voice)

    try:
        ww = whisper_words(a.voice)
    except ImportError:
        print("faster-whisper missing -> falling back to timing.py alignment", file=sys.stderr)
        here = os.path.dirname(os.path.abspath(__file__))
        tp = os.path.join(here, "..", "engine", "timing.py")
        tmp = os.path.join(a.project, "work", "align")
        subprocess.run([sys.executable, tp, a.voice, a.script, "--out", tmp], check=True)
        ww = [{"w": w["w"] if "w" in w else w["word"], "start": w["start"], "end": w["end"]}
              for w in json.load(open(os.path.join(tmp, "words.json")))]
    if not ww:
        sys.exit("no words recognised")

    # map script tokens -> whisper words
    A = [norm(t) for t in toks]
    Bn = [norm(w["w"]) for w in ww]
    sm = difflib.SequenceMatcher(a=A, b=Bn, autojunk=False)
    times = [None] * len(toks)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            times[blk.a + k] = (ww[blk.b + k]["start"], ww[blk.b + k]["end"])
    for op, i1, i2, j1, j2 in sm.get_opcodes():  # replaced spans: spread the whisper span over the script words
        if op == "replace" and j2 > j1:
            s0, e0 = ww[j1]["start"], ww[j2 - 1]["end"]
            n = i2 - i1
            for k in range(n):
                times[i1 + k] = (s0 + (e0 - s0) * k / n, s0 + (e0 - s0) * (k + 1) / n)
    # interpolate any still-missing
    known = [i for i, t in enumerate(times) if t]
    for i in range(len(times)):
        if times[i] is None:
            prev = max([k for k in known if k < i], default=None)
            nxt = min([k for k in known if k > i], default=None)
            if prev is not None and nxt is not None:
                s = times[prev][1]; e = times[nxt][0]
                span = (e - s) / (nxt - prev)
                times[i] = (s + span * (i - prev - 1), s + span * (i - prev))
            elif prev is not None:
                times[i] = (times[prev][1], times[prev][1] + 0.25)
            else:
                times[i] = (max(0, times[nxt][0] - 0.25), times[nxt][0])
    words = [{"w": t, "start": s, "end": e} for t, (s, e) in zip(toks, times)]
    for i in range(1, len(words)):  # monotonic
        if words[i]["start"] < words[i - 1]["start"]:
            words[i]["start"] = words[i - 1]["start"]
        words[i]["end"] = max(words[i]["end"], words[i]["start"] + 0.02)

    # sentence starts
    sent = [0] + [i + 1 for i, t in enumerate(toks[:-1]) if re.search(r"[.!?][\"'”)]*$", t)]
    twist_idx = sent[-1] if len(sent) > 1 else -1

    if a.no_tighten:
        y, remap = x, (lambda t: t)
    else:
        y, remap = tighten(x, words, a.gap, a.twist_gap, twist_idx)
    for w in words:
        w["start"], w["end"] = remap(w["start"]), remap(w["end"])
        w["f"] = int(round(w["start"] * FPS))
    save(os.path.join(a.project, "voice.wav"), y)
    dur = len(y) / SR
    total = int(round(dur * FPS))

    json.dump(words, open(os.path.join(a.project, "work", "words.json"), "w"), indent=1)
    W = [{"w": w["w"], "f": w["f"]} for w in words]
    S = [words[i]["f"] for i in sent]
    js = ("// written by tools/voice_prep.py -- word start frames at 30 fps (after pause tightening)\n"
          f"export const TOTAL = {total};\n"
          f"export const W = {json.dumps(W)};\n"
          f"export const S = {json.dumps(S)};\n"
          "const n_ = (t) => t.toLowerCase().replace(/[^a-z0-9']/g, '');\n"
          "// frame of the n-th occurrence of a word (n starts at 1)\n"
          "export function at(word, n = 1) { const k = n_(word); for (const x of W) if (n_(x.w) === k && --n === 0) return x.f; throw new Error('word not in script: ' + word); }\n")
    open(os.path.join(a.project, "web", "words.js"), "w").write(js)

    # caption chunks: <=3 words, break after punctuation
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or re.search(r"[.,!?;:—-]$", w["w"]):
            chunks.append(cur); cur = []
    if cur:
        chunks.append(cur)
    cap = []
    for i, c in enumerate(chunks):
        a0 = max(0, c[0]["f"] - 1)
        b0 = chunks[i + 1][0]["f"] - 1 if i + 1 < len(chunks) else total
        b0 = min(b0, int(round((c[-1]["end"] + 0.9) * FPS))) if i + 1 < len(chunks) else total
        cap.append([a0, max(b0, a0 + 6), [[w["w"].upper(), w["f"]] for w in c]])
    json.dump(cap, open(os.path.join(a.project, "work", "captions.json"), "w"))
    print(f"voice.wav {dur:.2f}s  TOTAL={total} frames  words={len(words)}  sentences at {S}")
    print("whisper heard:", " ".join(w["w"] for w in ww))


if __name__ == "__main__":
    main()
