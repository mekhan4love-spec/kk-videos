#!/usr/bin/env python3
"""Free fallback narrator (only when ElevenLabs is unavailable or out of credits).

Chatterbox TTS (MIT) cloned from data/narrator_ref.wav (a deep Kokoro am_onyx read, Apache-2.0).
One sentence per line of script; each take is checked with faster-whisper and retried (max 5) until every
word is heard, nothing extra is said and the length is sane. Lines are joined with 0.22 s gaps.

setup (once per container, ~3 GB, ~6 min):
    python3 -m venv ~/cbx && ~/cbx/bin/pip install -q chatterbox-tts faster-whisper soundfile
    (torch comes from PyPI; download.pytorch.org is usually blocked)
usage:
    ~/cbx/bin/python chatterbox_fallback.py script.txt el/take.wav
Settings that sounded best: exaggeration 0.7, cfg_weight 0.3 (faster, more drama).
Spark-TTS is NOT allowed (CC BY-NC-SA, non-commercial).
"""
import os, re, sys
import numpy as np, soundfile as sf, torch

torch.set_num_threads(max(1, os.cpu_count() or 2))
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "data", "narrator_ref.wav")
script, out = sys.argv[1], sys.argv[2]
text = open(script).read().strip()
lines = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
m = ChatterboxTTS.from_pretrained(device="cpu")
asr = WhisperModel("base.en", device="cpu", compute_type="int8")
norm = lambda s: re.sub(r"[^a-z0-9 ]", " ", s.lower()).split()
NUMWORDS = set("zero one two three four five six seven eight nine ten eleven twelve twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion and a".split())
parts = []
for i, t in enumerate(lines):
    best = None
    for a in range(5):
        torch.manual_seed(900 + 37 * a + i)
        w = m.generate(t, audio_prompt_path=REF, exaggeration=0.7, cfg_weight=0.3).squeeze(0).numpy()
        nz = np.where(np.abs(w) > 0.005)[0]
        w = w[max(0, nz[0] - 1200): nz[-1] + 800]
        w16 = np.interp(np.arange(0, len(w), m.sr / 16000), np.arange(len(w)), w).astype(np.float32)  # numpy in: avoids the av decoder
        heard = " ".join(s.text for s in asr.transcribe(w16, language="en")[0])
        want = [x for x in norm(t) if not x.isdigit() and x not in NUMWORDS]
        got = norm(heard)
        ok = all(x in got for x in want) and len(got) <= len(norm(t)) + 3 and len(w) / m.sr < 0.075 * len(t) + 0.8
        print(f"line {i} try {a}: {len(w)/m.sr:.1f}s ok={ok} | {heard.strip()}", flush=True)
        if best is None or ok:
            best = w
        if ok:
            break
    parts += [best, np.zeros(int(0.22 * m.sr), np.float32)]
y = np.concatenate(parts)
y = 0.89 * y / (np.abs(y).max() + 1e-9)
sf.write(out, y, m.sr)
print("wrote", out, f"{len(y)/m.sr:.1f}s")
