#!/usr/bin/env python3
"""Music + SFX stems for "The War Australia Lost to Birds" (all original synthesis).
usage: python3 audio.py <voice> <outdir>   -> outdir/music.wav, outdir/sfx.wav (48 kHz stereo, exact voice length)
Music: a pompous little military march (field snare, tuba bass, fife tune) that keeps getting deflated: a sad-trombone
"wah-wah" on "And lost", a tuba slide when the truck can't keep up, tiptoe pizzicato for the ambush that dies on the jam,
a sleepy golden pad for "ten thousand bullets later", a timpani build into "tanks", a lonely fife for the drive home and a
smug little button on "stayed". SFX: gunfire, emu patter + low emu booms, pecking, munching, engine, spring boing,
casings tinkle, ricochet pings, wind, birds. Event times in frames / 30.
"""
import sys, subprocess
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, write_wav
from instruments import m2f, pluck, pad, fife, glock, triangle, timpani, cymbal, brush, brass, snare, snare_roll
from sfx_gen import rattle, clink, whoosh, bird_chirps, breeze, flag_flutter, oof, whoa, push_thump

FPS = 30.0
F = lambda f: f / FPS
TAU = 2 * np.pi


def voice_len(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return len(raw) // 4


# ================================================================ sfx synths
def gunshot(r, a=1.0):
    t = tt(0.45)
    nz = r.standard_normal(len(t))
    crack = bp(nz, 500, 7000, 1) * np.exp(-t / 0.012) * 1.6
    body = lp(nz, 900, 2) * np.exp(-t / 0.05) * 1.2
    thump = np.sin(phase(85 * (1 + 0.8 * np.exp(-t / 0.01)))) * np.exp(-t / 0.06) * 1.2
    mech = bp(nz, 2500, 9000, 1) * np.exp(-np.maximum(t - 0.03, 0) / 0.004) * (t > 0.03) * 0.5
    return fades((crack + body + thump + mech) * a, 0.0, 0.1)


def peck(r, a=0.5):
    t = tt(0.12)
    y = modal(0.12, [(r.uniform(1100, 1500), 0.7, 0.012), (r.uniform(2600, 3200), 0.3, 0.008)], r)
    y += bp(r.standard_normal(len(t)), 800, 5000, 1) * np.exp(-t / 0.004) * 0.6
    return y * a


def munch(r, a=0.5, dur=0.18):
    t = tt(dur)
    y = bp(r.standard_normal(len(t)), 1200, 6000, 1) * (np.clip(t / 0.01, 0, 1) * np.exp(-t / 0.05)) * (0.5 + 0.5 * (smooth_noise(len(t), r, 40) > 0))
    return y * a


def emu_step(r, a=0.4):
    t = tt(0.18)
    y = lp(r.standard_normal(len(t)), 450, 2) * np.exp(-t / 0.02) * 1.2 + bp(r.standard_normal(len(t)), 900, 3500, 1) * np.exp(-t / 0.03) * 0.25
    return y * a


def patter(dur, r, rate, a=0.4, env=None):
    n = ns(dur)
    out = np.zeros(n)
    tm = 0.0
    while tm < dur:
        s = emu_step(r, a * r.uniform(0.5, 1.0))
        i = ns(tm)
        out[i: i + len(s)] += s[: n - i]
        tm += r.exponential(1.0 / rate)
    if env is not None:
        out *= env[:n]
    return out


def emu_boom(r, a=0.6, n=3):
    """emus 'drum': low hollow booms"""
    out = np.zeros(ns(0.4 * n + 0.6))
    for k in range(n):
        t = tt(0.45)
        y = np.sin(phase(np.full(len(t), r.uniform(62, 74)))) * np.sin(np.pi * np.clip(t / 0.4, 0, 1)) ** 2
        y += 0.3 * np.sin(2 * phase(np.full(len(t), 68.0))) * np.sin(np.pi * np.clip(t / 0.4, 0, 1)) ** 3
        i = ns(k * 0.4)
        out[i: i + len(y)] += y
    return out * a


def engine(dur, r, f0=36.0, a=0.6, sputter=None):
    n = ns(dur)
    f = f0 * (1 + 0.06 * smooth_noise(n, r, 2.0))
    if sputter is not None:
        f = f * sputter[:n]
    ph = phase(f)
    saw = ((ph / TAU) % 1.0) * 2 - 1
    y = lp(saw, 420, 2) * (0.75 + 0.25 * np.sin(ph * 0.5)) + 0.35 * lp(colored(n, r, 1.0), 300, 2)
    y += 0.15 * bp(r.standard_normal(n), 900, 3000, 1) * (0.5 + 0.5 * np.sin(ph * 2))
    return y * a


def backfire(r, a=1.0):
    t = tt(0.4)
    return (lp(r.standard_normal(len(t)), 700, 2) * np.exp(-t / 0.03) * 1.6 + np.sin(phase(np.full(len(t), 55.0))) * np.exp(-t / 0.08)) * a


def boing(r, a=0.7):
    t = tt(0.9)
    f = 260 * (1 + 0.35 * np.exp(-t / 0.35) * np.sin(TAU * 13 * t)) * (1 + 0.6 * np.exp(-t / 0.05))
    y = np.sin(phase(f)) * np.exp(-t / 0.3) + 0.3 * np.sin(2.01 * phase(f)) * np.exp(-t / 0.2)
    return fades(y * a, 0.002, 0.1)


def click(r, a=0.7):
    t = tt(0.15)
    y = modal(0.15, [(1800, 0.7, 0.01), (3400, 0.4, 0.006), (5200, 0.2, 0.004)], r) + hp(r.standard_normal(len(t)), 3000) * np.exp(-t / 0.002)
    return y * a


def ricochet(r, a=0.6):
    t = tt(0.6)
    f = 3400 * np.exp(-t / 0.5) + 900
    y = np.sin(phase(f)) * np.exp(-t / 0.2) * np.clip(t / 0.004, 0, 1)
    y += modal(0.6, [(4200, 0.5, 0.05), (6300, 0.3, 0.03)], r)
    return y * a


def tinkle(dur, r, density=40, a=0.5):
    n = ns(dur)
    out = np.zeros(n)
    for _ in range(int(dur * density)):
        c = clink(r, f0=r.uniform(3000, 6000), dur=0.09, bright=0.8) * r.uniform(0.2, 0.7)
        i = ns(r.uniform(0, dur - 0.1))
        out[i: i + len(c)] += c[: n - i]
    return out * a


def thud_big(r, a=1.0):
    t = tt(1.2)
    y = np.sin(phase(48 * (1 + 0.7 * np.exp(-t / 0.02)))) * np.exp(-t / 0.2) * 2.0
    y += lp(colored(len(t), r, 1.0), 260, 2) * np.exp(-t / 0.3) * 1.4
    y += bp(r.standard_normal(len(t)), 500, 4000, 1) * np.exp(-t / 0.03)
    return fades(y * a, 0.0, 0.2)


def shh(r, a=0.4):
    t = tt(0.5)
    return bp(r.standard_normal(len(t)), 2500, 8000, 2) * np.clip(t / 0.05, 0, 1) * np.clip((0.5 - t) / 0.15, 0, 1) * a


# ================================================================ music
def music(N):
    r = rng(5)
    out = np.zeros((2, N))
    END = N / SR
    beat = 60 / 112.0
    e8 = beat / 2
    Bb1, F1, Eb2 = m2f(34), m2f(29), m2f(39)

    def march(t0, t1, inten=1.0, fifeOn=True, tuneShift=0):
        t, i = t0, 0
        roots = [Bb1, F1, Bb1, F1, Eb2, Bb1, F1, Bb1]
        while t < t1 - 0.01:
            b = i % 8
            if b in (0, 2, 4, 6):
                place(out, pan(snare(0.55 * inten * r.uniform(0.9, 1.05), r, tune=1.05), 0.15), t, 0.55)
            if b in (3, 7):
                for k in range(3):
                    place(out, pan(snare(0.3 * inten, r, tune=1.05, buzz=True), 0.15), t + k * e8 / 3, 0.45)
            if b % 2 == 0:
                bar = i // 8
                root = roots[(bar * 2 + b // 4) % 8]
                place(out, pan(brass(root if b % 4 == 0 else root * 1.5, beat * 0.42, 0.62 * inten, r, kind="tuba"), -0.1), t, 0.8)
            t += e8
            i += 1
        if fifeOn:
            tune = [(0, 0.5, 70), (0.5, 0.5, 72), (1, 1, 74), (2, 0.5, 74), (2.5, 0.5, 75), (3, 1, 77), (4, 0.5, 75), (4.5, 0.5, 74), (5, 0.5, 72), (5.5, 0.5, 70), (6, 1, 72), (7, 1, 69),
                    (8, 0.5, 70), (8.5, 0.5, 72), (9, 1, 74), (10, 0.5, 77), (10.5, 0.5, 75), (11, 1, 74), (12, 0.5, 72), (12.5, 0.5, 74), (13, 0.5, 72), (13.5, 0.5, 69), (14, 2, 70)]
            tb = t0
            while tb < t1 - 0.3:
                for (b, d, m) in tune:
                    ts = tb + b * beat
                    if ts + d * beat * 0.9 > t1:
                        break
                    place(out, pan(fife(m2f(m + tuneShift), d * beat * 0.9, 0.5, r, rel=0.05), 0.2), ts, 0.9)
                tb += 16 * beat

    # hook: snare roll builds to "war", brass stab; sad trombone on "And lost"
    for (tm, v) in snare_roll(0.15, F(104), 0.08, 0.6, r, rate=22):
        place(out, pan(snare(v, r, buzz=True), 0.1), tm, 0.5)
    place(out, pan(brass(m2f(46), 0.5, 0.9, r, kind="stab"), 0.0), F(106), 0.7)
    place(out, pan(brass(m2f(50), 0.5, 0.8, r, kind="stab"), 0.1), F(106), 0.5)
    place(out, pan(cymbal(0.5, r, 1.6), 0.2), F(106), 0.35)
    for k, (m, d) in enumerate([(55, 0.32), (54, 0.32), (53, 0.32), (52, 0.9)]):
        place(out, pan(brass(m2f(m - 12), d, 0.7, r, kind="horn", scoop=-30, fall=(-1.5 if k == 3 else 0)), -0.1), F(150) + k * 0.34, 0.8)
    # march: herd, eating, army
    march(F(176), F(604), 1.0)
    place(out, pan(cymbal(0.4, r, 1.4), 0.2), F(500), 0.3)
    # split: cymbal + glock scatter, march carries on
    place(out, pan(cymbal(0.7, r, 2.2), 0.0), F(628), 0.5)
    for j, m in enumerate([86, 82, 89, 79, 84, 91, 77, 88, 81]):
        place(out, pan(glock(m2f(m), 0.5, r, 1.0), -0.6 + 0.15 * j), F(628) + j * 0.06, 0.6)
    march(F(609), F(842), 1.05)
    # "couldn't keep up": tuba slides down
    place(out, pan(brass(m2f(34), 1.2, 0.8, r, kind="tuba", scoop=0, fall=-12), 0.0), F(842), 0.9)
    # ambush: tiptoe pizzicato, dies on the jam
    t, i = F(876), 0
    pat = [46, 53, 46, 53, 45, 53, 46, 50]
    while t < F(950):
        place(out, pan(pluck(m2f(pat[i % 8]), 0.6, r, dur=0.35, bright=0.25, pos=0.3), -0.1 if i % 2 else 0.1), t, 0.9)
        t += beat * 0.5
        i += 1
    # bullets later: sleepy golden pad, glock sting on "still there"
    place(out, pad([m2f(46), m2f(53), m2f(58), m2f(62)], F(1194) - F(978), 0.3, r, att=0.8, rel=0.6, warm=700), F(978), 1.0)
    for j, m in enumerate([70, 69, 67, 65]):
        place(out, pan(fife(m2f(m), 0.7, 0.32, r, rel=0.2), 0.15), F(990) + j * 0.75, 1.0)
    for j, m in enumerate([82, 86, 89]):
        place(out, pan(glock(m2f(m), 0.55, r, 1.6), 0.25), F(1098) + j * 0.09, 0.7)
    # tank: timpani build to "tanks"
    tm, k = F(1194), 0
    while tm < F(1213):
        u = (tm - F(1194)) / (F(1213) - F(1194))
        place(out, pan(timpani(m2f(34), 0.15 + 0.6 * u ** 1.4, r, 0.7), 0.1 if k % 2 else -0.1), tm, 0.8)
        tm += 0.2 - 0.12 * u
        k += 1
    place(out, pan(timpani(m2f(34), 1.0, r, 2.0), 0.0), F(1214), 1.0)
    place(out, pan(brass(m2f(34), 0.9, 0.9, r, kind="tuba", scoop=-40), 0.0), F(1214), 0.9)
    place(out, pan(brass(m2f(41), 0.9, 0.8, r, kind="horn", scoop=-40), 0.1), F(1214), 0.6)
    # home: lonely fife over a soft pad
    place(out, pad([m2f(46), m2f(53), m2f(58)], END - F(1246), 0.26, r, att=0.6, rel=0.5, warm=900), F(1246), 1.0)
    for (b, d, m) in [(0, 1, 70), (1, 0.5, 72), (1.5, 0.5, 74), (2, 1.5, 72), (3.5, 0.5, 70), (4, 1.5, 69)]:
        place(out, pan(fife(m2f(m), d * beat * 0.9, 0.42, r, rel=0.12), 0.15), F(1250) + b * beat, 1.0)
    # stayed: smug button
    place(out, pan(pluck(m2f(46), 0.8, r, dur=0.6, bright=0.4), 0.0), F(1310), 0.9)
    place(out, pan(brass(m2f(58), 0.35, 0.55, r, kind="soft"), 0.0), F(1312), 0.8)
    place(out, pan(glock(m2f(94), 0.55, r, 1.4), 0.25), F(1312), 0.6)
    ir = make_ir(1.1, 5, hf=1.4)
    out = out + 0.14 * convolve_st(out, ir)
    return fades(out, 0.0, 0.2)


# ================================================================ sfx
def sfx(N):
    r = rng(29)
    out = np.zeros((2, N))
    END = N / SR
    amb = breeze(END, r, 0.35, 0.15, 900)
    lvl = np.interp(np.arange(N) / SR, [0, F(170), F(176), F(380), F(446), F(950), F(960), F(975), END], [1, 1, 0.8, 0.8, 1, 1, 0.4, 1, 1])
    out += amb[:, :N] * lvl[None, :] * 0.6
    place(out, widen(bird_chirps(F(172), r, 0.8, "blackbird"), r), 0.0, 0.07)
    place(out, widen(bird_chirps(F(609) - F(446), r, 0.6), r), F(446), 0.06)
    place(out, widen(bird_chirps(F(1194) - F(978), r, 0.5, "blackbird"), r), F(978), 0.05)
    # hook
    place(out, pan(emu_boom(r, 0.6, 2), -0.1), F(8), 0.5)
    place(out, pan(click(r, 0.25), 0.0), F(124), 0.4)
    place(out, pan(whoosh(0.4, r, 0.25, 500, 2600, 0.7, 0.1), -0.3), F(148), 0.3)
    place(out, pan(flag_flutter(F(172) - F(150), r), -0.3), F(150), 0.18)
    # herd
    n = ns(F(382) - F(172))
    env = np.interp(np.arange(n) / SR, [0, 2, 5, 7], [0.3, 0.7, 1.0, 0.8])
    place(out, widen(patter(F(382) - F(172), r, 38, 0.35, env), r), F(172), 0.5)
    place(out, pan(emu_boom(r, 0.5, 3), 0.2), F(262), 0.45)
    place(out, pan(whoosh(1.4, r, 0.9, 200, 1400, 0.9, 0.4, 0.05), 0.0), F(250), 0.2)
    # eat
    for k, fi in enumerate(np.arange(384, 405, 2.7)):
        place(out, pan(peck(r, r.uniform(0.35, 0.6)), [-0.3, 0.2, 0.0][k % 3]), F(fi), 0.6)
    for fi in np.arange(406, 446, 3.1):
        place(out, pan(munch(r, r.uniform(0.3, 0.5)), r.uniform(-0.3, 0.3)), F(fi), 0.55)
    place(out, pan(whoa(r, 120, 0.45), 0.3), F(405), 0.35)
    # army
    place(out, pan(push_thump(r), -0.1), F(494), 0.45)
    place(out, pan(whoosh(0.25, r, 0.15, 600, 3000, 0.6, 0.05), -0.1), F(490), 0.2)
    for p in (-0.1, 0.1):
        place(out, pan(push_thump(r), p), F(529), 0.4)
    for fi in (562, 578):
        place(out, pan(triangle(0.4, r, 1.0, f=2640), 0.25), F(fi), 0.5)
    # split
    for fi in (612, 616, 620, 624):
        place(out, pan(gunshot(r, 0.9), 0.0), F(fi), 0.5)
    place(out, pan(whoosh(0.8, r, 0.2, 300, 3000, 1.0, 0.5, 0.2), 0.0), F(626), 0.4)
    n = ns(F(740) - F(628))
    env = np.interp(np.arange(n) / SR, [0, 0.3, 2.5, 3.7], [0.2, 1.0, 0.6, 0.2])
    place(out, widen(patter(F(740) - F(628), r, 60, 0.4, env), r), F(628), 0.55)
    # mount
    place(out, pan(oof(r, "ugh", 120), -0.3), F(756), 0.35)
    place(out, pan(oof(r, "oof", 140), 0.3), F(776), 0.35)
    place(out, pan(thud_big(r, 0.55), 0.0), F(797), 0.5)
    place(out, pan(clink(r, f0=2200, dur=0.2), 0.0), F(798), 0.25)
    # chase
    n = ns(F(876) - F(816))
    tl = np.arange(n) / SR
    sp = np.where(tl > F(846) - F(816), 1 - 0.35 * np.clip((tl - (F(846) - F(816))) / 1.0, 0, 1), 1.0)
    place(out, pan(engine(F(876) - F(816), r, 38, 0.55, sp), -0.1), F(816), 0.6)
    for fi in range(818, 876, 9):
        place(out, pan(push_thump(r), -0.1), F(fi), 0.25)
    for fi in (820, 824, 828, 832, 836):
        place(out, pan(gunshot(r, 0.8), -0.15), F(fi), 0.45)
    place(out, widen(patter(F(876) - F(816), r, 30, 0.35, np.linspace(1, 0.3, n)), r), F(816), 0.45)
    place(out, pan(backfire(r, 1.0), -0.1), F(846), 0.45)
    place(out, pan(backfire(r, 0.7), -0.1), F(853), 0.35)
    # ambush
    for fi in np.arange(878, 930, 7.5):
        place(out, pan(emu_step(r, 0.3), r.uniform(-0.4, 0.4)), F(fi), 0.5)
    place(out, pan(shh(r, 0.5), 0.2), F(899), 0.4)
    place(out, pan(whoosh(0.3, r, 0.2, 400, 2600, 0.6, 0.05), 0.0), F(903), 0.3)
    # jam
    for fi in (936, 940, 944):
        place(out, pan(gunshot(r, 0.85), 0.1), F(fi), 0.5)
    place(out, pan(click(r, 0.7), 0.1), F(950), 0.55)
    place(out, pan(boing(r, 0.7), 0.1), F(951), 0.45)
    # bullets later
    place(out, pan(whoosh(0.9, r, 0.6, 300, 3500, 0.9, 0.2, 0.3), 0.0), F(975) - 0.6, 0.35)
    place(out, widen(tinkle(1.4, r, 35, 0.6), r), F(976), 0.4)
    place(out, pan(whoosh(1.6, r, 1.0, 200, 1300, 1.0, 0.5, 0.05), 0.0), F(1030), 0.18)
    place(out, pan(emu_boom(r, 0.45, 2), 0.3), F(1070), 0.4)
    # tank
    for k, fi in enumerate(np.arange(1194, 1213, 4.2)):
        place(out, pan(emu_step(r, 0.3 + 0.5 * k / 5), 0.0), F(fi), 0.7)
    for fi in (1199, 1204, 1209):
        place(out, pan(gunshot(r, 0.4), -0.5), F(fi) - 0.06, 0.25)
        place(out, pan(ricochet(r, 0.6), 0.3), F(fi), 0.45)
    place(out, pan(thud_big(r, 1.0), 0.0), F(1214), 0.55)
    place(out, pan(rattle(0.8, r, 40, np.exp(-np.linspace(0, 1, ns(0.8)) * 4), heavy=True), 0.0), F(1215), 0.25)
    # home
    n = ns(F(1290) - F(1246))
    place(out, pan(engine(F(1290) - F(1246), r, 34, 0.5) * np.linspace(0.7, 0.15, n), -0.2), F(1246), 0.5)
    place(out, pan(flag_flutter(F(1290) - F(1246), r), -0.2), F(1246), 0.12)
    # stayed
    for fi in np.arange(1292, 1308, 3.2):
        place(out, pan(munch(r, 0.4), 0.0), F(fi), 0.5)
    place(out, pan(triangle(0.4, r, 1.4, f=2900), 0.2), F(1312), 0.45)
    return fades(out, 0.01, 0.2)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N)
    s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
