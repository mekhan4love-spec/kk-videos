#!/usr/bin/env python3
"""Music + SFX stems for "Newton and the South Sea Bubble" (25 s). Music: a light baroque minuet in D (harpsichord-like
plucks, cello bass, soft string pad) that climbs with the price, stops dead on "crashed", a lonely music box for the night
study and a final ting on "did". SFX timed to the picture (frames / 30)."""
import sys, subprocess
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, place, widen, make_ir, convolve_st, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, triangle, timpani, cymbal, brass
from sfx_gen import rattle, clink, whoosh, bird_chirps, breeze, flag_flutter, babble, hurrah, whoa, push_thump
F = lambda f: f / 30.0
# STARTER = the Newton cue sheet. For a new story keep the synths, rewrite music() and sfx() cue tables,
# and take beat frames from web/beats.js:   from beats_load import load_beats; B, TOTAL, W = load_beats("../web")
from types import SimpleNamespace
B = SimpleNamespace(s1=149, s2=269, s3=346, s4=475, s5=560, s6=614, s7=702, wallet=127, doubled=311, rich=453, bought=488, higher=540, crashed=587, lost=643, fall=748, sell=791, did=818)

def voice_len(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return len(raw) // 4

def harpsi(f, r, vel=0.6, dur=0.7):
    a = pluck(f, vel, r, dur=dur, bright=0.85, pos=0.11); b = pluck(f * 2, vel * 0.5, r, dur=dur * 0.7, bright=0.9, pos=0.09)
    a[: len(b)] += 0.35 * b[: len(a)]
    return a

def music(N):
    r = rng(17); out = np.zeros((2, N)); END = N / SR
    beat = 60 / 132.0
    # minuet in D, 3/4: bass on 1, chord plucks on 2-3, melody on top
    prog = [(50, [62, 66, 69]), (45, [61, 64, 69]), (47, [62, 66, 71]), (42, [61, 66, 69]), (43, [62, 67, 71]), (50, [62, 66, 69]), (45, [61, 64, 67]), (50, [62, 66, 69])]
    mel = [74, 76, 78, 76, 74, 73, 74, 71, 69, 71, 73, 74, 76, 78, 79, 81, 78, 74, 76, 73, 69, 71, 73, 74]
    def minuet(t0, t1, up=0, vel=0.55, mels=True):
        t, b = t0, 0
        while t < t1 - 0.05:
            bass, ch = prog[(b // 3) % 8]
            if b % 3 == 0: place(out, pan(pluck(m2f(bass - 12 + up), 0.7, r, dur=1.1, bright=0.4, pos=0.2), -0.2), t, 0.8 * vel / 0.55)
            else:
                for m in ch: place(out, pan(harpsi(m2f(m - 12 + up), r, 0.35, 0.4), 0.15), t, 0.35 * vel / 0.55)
            if mels: place(out, pan(harpsi(m2f(mel[b % len(mel)] + up), r, 0.55, 0.5), 0.25), t, vel)
            t += beat; b += 1
    # orchard: gentle minuet from the start (stops for the bonk + purse)
    minuet(0.2, F(B.s1), 0, 0.42)
    # London: brighter, then climbs a semitone at "doubled" and again during the rise
    minuet(F(B.s1), F(B.doubled), 0, 0.5)
    minuet(F(B.doubled), F(B.s3 + 40), 1, 0.52)
    minuet(F(B.s3 + 40), F(B.rich), 3, 0.56)
    minuet(F(B.rich), F(B.crashed) - 0.05, 5, 0.6)
    place(out, pad([m2f(57), m2f(61), m2f(64)], F(B.crashed) - F(B.s3), 0.22, r, att=1.2, rel=0.1, warm=1600), F(B.s3), 1.0)
    # crash: dead stop, low hit, then a dark drone into the night study
    place(out, pan(timpani(m2f(38), 1.0, r, 2.2), 0.0), F(B.crashed), 1.0)
    place(out, pan(brass(m2f(38), 1.0, 0.7, r, kind="tuba", scoop=0, fall=-5), 0.0), F(B.crashed), 0.6)
    place(out, pad([m2f(38), m2f(45), m2f(50)], F(B.s7) - F(B.crashed) + 0.5, 0.26, r, att=0.8, rel=0.8, warm=500), F(B.crashed) + 0.3, 1.0)
    for j, m in enumerate([74, 71, 69, 66, 64, 62]):
        place(out, pan(musicbox(m2f(m), 0.35, r, 1.6), 0.2), F(B.s6 + 8) + j * 0.42, 0.75)
    # twist: harpsichord comes back softly, a slow rising figure, ting + button on "did"
    for j, m in enumerate([62, 66, 69, 74]):
        place(out, pan(harpsi(m2f(m), r, 0.4, 0.9), 0.1), F(B.s7 + 4) + j * 0.45, 0.6)
    place(out, pan(pluck(m2f(38), 0.8, r, dur=1.4, bright=0.4), 0.0), F(B.did), 0.9)
    place(out, pan(glock(m2f(86), 0.55, r, 1.6), 0.25), F(B.did), 0.6)
    out = out + 0.18 * convolve_st(out, make_ir(1.4, 5, hf=1.3))
    return fades(out, 0.0, 0.25)

def thock(r, a=1.0, f0=420):
    t = tt(0.3); y = modal(0.3, [(f0, 1.0, 0.05), (f0 * 2.3, 0.5, 0.03)], r) + bp(r.standard_normal(len(t)), 600, 4000, 1) * np.exp(-t / 0.006)
    return y * a
def boing(r, a=0.6):
    t = tt(0.7); f = 300 * (1 + 0.3 * np.exp(-t / 0.3) * np.sin(2 * np.pi * 12 * t))
    return np.sin(phase(f)) * np.exp(-t / 0.25) * a
def coin_spill(r, dur=1.2, n=26, a=0.6):
    out = np.zeros(ns(dur + 0.3))
    for k in range(n):
        c = clink(r, f0=r.uniform(2800, 5200), dur=0.15, bright=0.9) * r.uniform(0.3, 0.9) * (1 - k / n * 0.6)
        i = ns(min(dur, (k / n) ** 1.6 * dur + r.uniform(0, 0.04))); out[i: i + len(c)] += c[: len(out) - i]
    return out * a
def chalk(r, a=0.4):
    t = tt(0.12); return bp(r.standard_normal(len(t)), 1800, 7000, 2) * np.clip(t / 0.01, 0, 1) * np.exp(-t / 0.05) * a
def tick(r, a=0.3):
    t = tt(0.08); return modal(0.08, [(3200, 0.6, 0.01), (5100, 0.3, 0.006)], r) * a
def crackle(dur, r, a=0.3):
    n = ns(dur); y = np.zeros(n)
    for _ in range(int(dur * 9)):
        c = bp(r.standard_normal(ns(0.02)), 1500, 8000, 1) * np.exp(-tt(0.02) / 0.004) * r.uniform(0.2, 1); i = ns(r.uniform(0, dur - 0.03)); y[i: i + len(c)] += c
    return y * a

def sfx(N):
    r = rng(29); out = np.zeros((2, N)); END = N / SR
    amb = breeze(END, r, 0.3, 0.15, 900)
    lvl = np.interp(np.arange(N) / SR, [0, F(B.s1), F(B.s1) + 0.1, F(B.s6), F(B.s6) + 0.1, F(B.s7), F(B.s7) + 0.1, END], [1, 1, 0.5, 0.5, 0.15, 0.15, 0.9, 0.9])
    out += amb[:, :N] * lvl[None, :] * 0.6
    place(out, widen(bird_chirps(F(B.s1), r, 0.9), r), 0.0, 0.08)
    place(out, widen(bird_chirps(END - F(B.s7), r, 0.4, "blackbird"), r), F(B.s7), 0.05)
    # leaves rustle at the start, apple drop + bonk + boing, birds scatter
    place(out, pan(bp(colored(ns(0.8), r, 0.5), 1500, 6000, 1) * np.hanning(ns(0.8)) * 0.5, 0.2), 0.0, 0.3)
    place(out, pan(whoosh(0.4, r, 0.3, 600, 3000, 0.6, 0.06), 0.1), F(26), 0.3)
    place(out, pan(thock(r, 1.0, 520), 0.0), F(38), 0.55)
    place(out, pan(boing(r, 0.6), 0.0), F(39), 0.4)
    # purse falls, thumps, coins spill
    place(out, pan(whoosh(0.35, r, 0.25, 500, 2600, 0.6, 0.05), 0.3), F(B.wallet - 9), 0.3)
    place(out, pan(push_thump(r), 0.3), F(B.wallet), 0.55)
    place(out, pan(coin_spill(r, 1.1, 24, 0.7), 0.35), F(B.wallet) + 0.03, 0.5)
    # London: crowd murmur bed, papers, a coin pop on each stack
    crowd = sum(babble(F(B.s6) - F(B.s1), r, r.uniform(100, 180), r.uniform(0.9, 1.1)) for _ in range(5))
    env = np.interp(np.arange(len(crowd)) / SR, [0, 0.4, F(B.rich) - F(B.s1), F(B.crashed) - F(B.s1), F(B.crashed) - F(B.s1) + 0.2, len(crowd) / SR], [0, 0.6, 1.0, 1.0, 0.2, 0.0])
    place(out, widen(crowd * env * 0.35, r), F(B.s1), 0.5)
    place(out, pan(whoosh(1.6, r, 1.0, 250, 1800, 1.0, 0.4, 0.1), 0.0), F(B.s1), 0.25)
    place(out, pan(flag_flutter(F(B.s6) - F(B.s1), r), 0.3), F(B.s1), 0.05)
    for fi in (B.doubled - 16, B.doubled - 2):
        place(out, pan(clink(r, f0=3200, dur=0.2) + 0.6 * clink(r, f0=4400, dur=0.2), -0.1), F(fi), 0.5)
    # rise: chalk ticks on the board, coins raining, a cheer on "rich"
    for fi in range(B.s3 + 6, B.rich, 6):
        place(out, pan(chalk(r, 0.45), -0.1), F(fi), 0.4)
    place(out, widen(coin_spill(r, 2.4, 40, 0.5), r), F(B.s3 + 22), 0.35)
    for k in range(3):
        place(out, pan(hurrah(r, r.uniform(110, 170), r.uniform(0.95, 1.08)), r.uniform(-0.4, 0.4)), F(B.rich - 8) + k * 0.12, 0.25)
    # buy: purse slam
    place(out, pan(whoosh(0.25, r, 0.18, 500, 3000, 0.6, 0.04), 0.1), F(B.bought - 7), 0.3)
    place(out, pan(push_thump(r), 0.0), F(B.bought), 0.6)
    place(out, pan(coin_spill(r, 0.25, 6, 0.5), 0.0), F(B.bought) + 0.01, 0.4)
    # crash: board clatter, crowd gasp, papers
    place(out, pan(rattle(0.9, r, 60, np.exp(-np.linspace(0, 1, ns(0.9)) * 4), heavy=True), 0.0), F(B.crashed), 0.35)
    for k in range(4):
        place(out, pan(whoa(r, r.uniform(110, 190)), r.uniform(-0.5, 0.5)), F(B.crashed + 2) + k * 0.05, 0.25)
    place(out, pan(whoosh(0.9, r, 0.2, 300, 2500, 1.0, 0.6, 0.3), 0.0), F(B.crashed), 0.3)
    # study: clock ticks, candle crackle, the last coin rolls and drops
    for k in range(int((F(B.s7) - F(B.s6)) / 0.5)):
        place(out, pan(tick(r, 0.35), -0.4), F(B.s6) + 0.2 + k * 0.5, 0.5)
    place(out, pan(crackle(F(B.s7) - F(B.s6), r, 0.4), -0.2), F(B.s6), 0.5)
    t0 = F(B.lost); n = ns(0.6)
    roll = bp(r.standard_normal(n), 2000, 6000, 1) * (0.5 + 0.5 * np.sin(np.arange(n) / SR * 2 * np.pi * 14)) * np.hanning(n) * 0.3
    place(out, pan(roll, 0.2), t0, 0.5)
    place(out, pan(clink(r, f0=3600, dur=0.3) + 0.6 * clink(r, f0=2400, dur=0.3), 0.25), t0 + 0.6 + 0.4, 0.55)
    # twist: apple lands on the empty purse
    place(out, pan(whoosh(0.3, r, 0.2, 600, 3000, 0.6, 0.05), 0.2), F(B.fall - 6), 0.25)
    place(out, pan(thock(r, 0.8, 300), 0.25), F(B.fall + 6), 0.5)
    place(out, pan(triangle(0.4, r, 1.4, f=2900), 0.1), F(B.did), 0.4)
    return fades(out, 0.01, 0.25)

if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice); m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems", N / SR)
