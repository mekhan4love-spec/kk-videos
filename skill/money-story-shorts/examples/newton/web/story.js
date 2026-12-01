// "Newton and the South Sea Bubble" (1720): orchard -> Exchange Alley -> the crash -> his study at night -> the orchard again.
// Every value is a pure function of the frame. Beat frames come from the voice (beats.js, written from word timestamps).
import { clamp, lin, smooth, smoother, easeOut, easeIn, easeInOut, back, spring, lerp, lerp3, add3, camKeys, kick, blinkAt, idle, q } from "./motion.js";
import { NEWTON, TRADER } from "./castdefs.js";
import { B, TOTAL as T_ } from "./beats.js";
export const FPS = 30, TOTAL = T_;

const LP = {
  golden: { az: 205, el: 13, sun: [1.6, 1.08, 0.62], amb: [0.32, 0.3, 0.44], gnd: [0.28, 0.24, 0.16], top: "#4f74c4", mid: "#e8b48e", hor: "#ffd59a", fog: [60, 700], sat: 1.15, lift: [0.03, 0.02, 0.05], gain: [1.04, 1.0, 0.94], card: [1.05, 0.97, 0.88], cloud: [1, 0.88, 0.76], disc: 0.006 },
  dusk: { az: 200, el: 6, sun: [1.35, 0.78, 0.55], amb: [0.26, 0.25, 0.42], gnd: [0.2, 0.17, 0.16], top: "#3a4a8e", mid: "#c98a8a", hor: "#ffb47a", fog: [50, 600], sat: 1.12, lift: [0.03, 0.02, 0.07], gain: [1.03, 0.97, 0.95], card: [1.0, 0.9, 0.85], cloud: [0.95, 0.78, 0.74], disc: 0.006 },
  london: { az: 120, el: 34, sun: [1.42, 1.18, 0.86], amb: [0.32, 0.33, 0.44], gnd: [0.26, 0.22, 0.18], top: "#5b86c8", mid: "#a9c0dc", hor: "#e8dcc4", fog: [40, 260], sat: 1.1, lift: [0.025, 0.025, 0.05], gain: [1.02, 1.0, 0.97], card: [1.03, 1.0, 0.95], cloud: [1, 0.96, 0.9], disc: 0 },
  storm: { az: 120, el: 30, sun: [0.6, 0.62, 0.74], amb: [0.22, 0.24, 0.34], gnd: [0.14, 0.13, 0.14], top: "#2c3448", mid: "#56607a", hor: "#8a8e9c", fog: [30, 200], sat: 0.8, lift: [0.02, 0.02, 0.05], gain: [0.95, 0.97, 1.03], card: [0.78, 0.8, 0.9], cloud: [0.55, 0.58, 0.66], disc: 0 },
  night: { az: 270, el: 26, sun: [0.42, 0.52, 0.85], amb: [0.07, 0.08, 0.15], gnd: [0.04, 0.04, 0.06], top: "#070a18", mid: "#111a33", hor: "#1d2a4a", fog: [40, 300], sat: 0.95, lift: [0.01, 0.012, 0.03], gain: [1.0, 1.0, 1.05], card: [0.62, 0.62, 0.78], cloud: [0.3, 0.35, 0.5], disc: 0 },
};
const hexMix = (a, b, t) => { const A = parseInt(a.slice(1), 16), C = parseInt(b.slice(1), 16); const ch = (s) => Math.round(((A >> s) & 255) * (1 - t) + ((C >> s) & 255) * t).toString(16).padStart(2, "0"); return `#${ch(16)}${ch(8)}${ch(0)}`; };
const blendL = (a, b, t) => { const o = {}; for (const k of Object.keys(a)) { const x = a[k], y = b[k]; o[k] = typeof x === "string" ? hexMix(x, y, t) : Array.isArray(x) ? x.map((v, i) => lerp(v, y[i], t)) : lerp(x, y, t); } let d = b.az - a.az; if (d > 180) d -= 360; if (d < -180) d += 360; o.az = a.az + d * t; return o; };
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const dist = (a, b) => Math.hypot(...sub(a, b));
const norm = (a) => { const l = Math.hypot(...a) || 1; return a.map((v) => v / l); };
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const camRight = (c) => norm(cross(sub(c.look, c.pos), [0, 1, 0]));
const camUp = (c) => norm(cross(camRight(c), sub(c.look, c.pos)));
const H = (i, k = 0) => { const x = Math.sin(i * 127.1 + k * 311.7 + 7.3) * 43758.5453; return x - Math.floor(x); };
const ext = (f, a, b) => f >= a && f < b;
let CAMNOW = null;
const pullTo = (p, d = 0.4) => { if (!CAMNOW) return p; const v = sub(CAMNOW.pos, p), l = Math.hypot(...v) || 1; return add3(p, v.map((x) => (x * Math.min(d, l * 0.5)) / l)); };
const person = (id, o, pos, f, seed, opts = {}, extra = {}) => ({ id, kind: "front", outfit: o, pos, ...extra, opts: { expr: "neutral", blink: blinkAt(f, seed), seed, light: -2.3, tilt: q(idle(f, seed).tilt, 0.5), headTilt: q(idle(f, seed).head * 0.5, 1), ...opts } });
const talkish = (f, seed) => ["laugh", "grin", "laugh", "relief_open"][Math.floor(f / 6 + H(seed) * 4) % 4];
const fallY = (f, f0, f1, y0, y1) => (f < f0 ? y0 : f < f1 ? lerp(y0, y1, easeIn(lin(f0, f1, f))) : y1);
const coinScatter = (out, f, f0, c, n, seed, spread = 0.7, y = 0.012) => {
  for (let i = 0; i < n; i++) {
    const t = Math.max(0, f - f0 - (i % 4)) / 30, a = H(i, seed) * 6.28, v = 0.6 + H(i, seed + 1) * 1.4, up = 1.6 + H(i, seed + 2) * 1.6;
    let hgt = Math.max(0, up * t - 4.9 * t * t);
    const tl = up / 4.9; if (t > tl) hgt = 0.12 * up * Math.max(0, Math.sin((t - tl) * 8)) * Math.exp(-(t - tl) * 5);
    const r = Math.min(spread * (0.4 + 0.6 * H(i, seed + 3)), v * t), still = t > tl + 0.5;
    out.push([c[0] + Math.cos(a) * r, c[1] + y + hgt, c[2] + Math.sin(a) * r, still ? 0 : t * 14, still ? 0.02 : t * 9, a]);
  }
};
const S = []; const shot = (id, a, b, fn) => S.push({ id, a, b, fn });

const NW = [0.55, 0.05];
const HEAD = [0.55, 1.22, 0.05];
const ORCH_DUST = { c: [0.6, 1.4, -0.2], s: [5, 2.6, 4], col: [1.7, 1.35, 0.85], size: 0.016 };

// 1 HOOK: the apple is already falling in frame 0; bonk; then his purse drops and bursts
shot("hook", 0, B.s1, (f) => {
  const cam = camKeys([
    { f: 0, pos: [1.7, 1.25, 2.9], look: [0.6, 2.55, 0.0], fov: 42 },
    { f: 22, pos: [1.75, 1.2, 3.0], look: [0.6, 2.45, 0.0], fov: 42, ease: (t) => t },
    { f: 40, pos: [2.0, 1.05, 3.25], look: [0.47, 1.05, -0.08], fov: 40, ease: easeInOut },
    { f: B.wallet - 10, pos: [1.85, 1.02, 2.95], look: [0.5, 0.95, -0.05], fov: 39, ease: (t) => t },
    { f: B.s1, pos: [1.7, 0.9, 2.5], look: [0.75, 0.45, 0.1], fov: 40, ease: smoother },
  ], f);
  CAMNOW = cam;
  const L = LP.golden, bonk = 38, drop = 25;
  let apple;
  if (f < bonk) apple = { pos: [HEAD[0] + 0.02 + (f < drop ? 0.03 * Math.sin(f * 0.5) : 0), lerp(2.72, HEAD[1] + 0.08, easeIn(lin(drop, bonk, f))), HEAD[2]], rot: [0, 0, f < drop ? 0.25 * Math.sin(f * 0.5) : 0] };
  else { const t = (f - bonk) / 30, x = HEAD[0] + 0.9 * t, y = Math.max(0.1, HEAD[1] + 0.08 + 1.6 * t - 4.9 * t * t); apple = { pos: [Math.min(x, 1.6), y, HEAD[2] + 0.25 * Math.min(t, 1)], rot: [0, 0, -(Math.min(x, 1.6) - HEAD[0]) * 10] }; }
  const dazed = f >= bonk && f < bonk + 26, pf0 = B.wallet - 8, pf1 = B.wallet;
  const sq = f >= pf1 && f < pf1 + 10 ? 0.25 * Math.exp(-(f - pf1) / 3) : 0;
  const purse = f < pf0 ? null : { pos: [0.98, fallY(f, pf0, pf1, 2.6, 0.0), 0.32], rot: [0, 0.4, f >= pf1 ? 0.25 : (f - pf0) * 0.2], scale: [1 + sq, 1 - sq, 1] };
  const coins = []; if (f >= pf1) coinScatter(coins, f, pf1, [0.98, 0.05, 0.36], 22, 3, 0.75);
  const actors = [person("newton", NEWTON, NW, f, 3, { mode: "sit", armL: "knee", armR: "knee", expr: f < bonk ? "calm" : dazed ? "dazed" : f >= B.wallet - 2 ? "shock" : "squint", look: f >= B.wallet - 4 ? 0.6 : 0, headTilt: q(f >= bonk && f < bonk + 8 ? -10 * Math.sin((f - bonk) * 0.6) : idle(f, 3).head * 0.4, 1) })];
  const fx = [];
  if (ext(f, bonk, bonk + 8)) fx.push({ id: "bk", kind: "burst", pos: pullTo([HEAD[0], HEAD[1] + 0.12, HEAD[2]]), size: 0.5, t: q((f - bonk + 1) / 8, 0.125), col: "#fff3b0" });
  if (dazed) fx.push({ id: "st", kind: "stars", pos: pullTo([HEAD[0], HEAD[1] + 0.22, HEAD[2]]), size: 0.62, t: q(((f - bonk) * 0.05) % 1, 0.0625) });
  if (ext(f, pf1, pf1 + 16)) fx.push({ id: "pp", kind: "puff", pos: [0.98, 0.15, 0.4], size: 0.9, t: q((f - pf1) / 16, 0.0625), alpha: 0.7 });
  for (let i = 0; i < 3; i++) fx.push({ id: "bd" + i, kind: "bird", pos: [-6 + f * 0.05 + i * 1.4, 6 + i * 0.5 + Math.sin(f * 0.07 + i) * 0.3, -9 - i], size: 0.6, t: q(((f * 0.1 + i * 0.3) % 1), 0.125) });
  return { cam, L, actors, fx, world: { apple, purse, coins, dust: ORCH_DUST }, kicks: [{ f: bonk, a: 0.012 }, { f: pf1, a: 0.008 }], dof: { focus: dist(cam.pos, f < B.wallet - 6 ? HEAD : [0.98, 0.2, 0.35]), cInf: 10 }, shadow: { c: [0.5, 0, -0.4], r: 6 } };
});

const LX = 200;
const CROWD = Array.from({ length: 13 }, (_, i) => ({ x: LX - 2.4 + 4.8 * H(i, 51), z: 4.5 - i * 0.82 - H(i, 52) * 0.6, v: i, seed: 60 + i }));
const crowdActors = (f, mood, cam) => CROWD.filter((c) => !cam || dist([c.x, 1.5, c.z], cam.pos) > 1.8).map((c, i) => {
  const arm = mood === "crash" ? (i % 2 ? "temple" : "hip") : mood === "rich" ? (i % 3 === 0 ? "point" : i % 3 === 1 ? "up" : "belly") : (i % 2 ? "point" : "hang");
  const ex = mood === "crash" ? (i % 3 ? "shock" : "pained") : mood === "rich" ? talkish(f, c.seed) : ["grin", "neutral", "smile", "laugh"][i % 4];
  const bob = mood === "rich" ? q(Math.abs(Math.sin(f * 0.45 + i)) * -10, 1) : 0;
  return person("tr" + i, TRADER(c.v), [c.x, c.z], f, c.seed, { expr: ex, armL: mood === "crash" ? "temple" : arm === "up" ? "up" : "hang", armR: arm, bob, tilt: q(mood === "rich" ? 4 * Math.sin(f * 0.4 + i) : idle(f, c.seed).tilt, 1), facing: i % 2 ? 1 : -1 });
});
const papersFx = (fx, f, n, area, falling = false, seed = 1) => { for (let i = 0; i < n; i++) { const t = ((f * (falling ? 0.012 : 0.008) + H(i, seed)) % 1); fx.push({ id: "pa" + i, kind: "paper", pos: [area[0] + (H(i, seed + 1) - 0.5) * area[3] + Math.sin(t * 7 + i) * 0.5, falling ? area[1] + 4 - 4.2 * t : area[1] + 1.5 * Math.sin(t * 6.28 + i) + 2.4, area[2] + (H(i, seed + 2) - 0.5) * area[4]], size: 0.34, t: q(((f * 0.07 + H(i, seed + 3)) % 1), 0.0625), rot: Math.sin(f * 0.05 + i) * 0.6 }); } };
const chartUp = (k) => [0.05, 0.1, 0.08, 0.2, 0.28, 0.25, 0.45, 0.6, 0.72, 0.9, 1.0].filter((v, i) => i / 10 <= k + 1e-6);
const LON_DUST = { c: [LX, 2.2, -3], s: [5, 3, 12], col: [1.5, 1.3, 1.0], size: 0.02 };

// 2 LONDON: crane down Exchange Alley through the crowd to the price board
shot("london", B.s1, B.s2, (f) => {
  const cam = camKeys([
    { f: B.s1, pos: [LX + 1.0, 6.5, 14], look: [LX, 2.6, -9], fov: 46 },
    { f: B.s2, pos: [LX + 0.4, 2.2, -1.2], look: [LX, 3.3, -9], fov: 44, ease: easeInOut, path: [[LX + 1.2, 4.0, 6]] },
  ], f);
  CAMNOW = cam;
  const fx = []; papersFx(fx, f, 7, [LX, 0, -1, 4, 10], false, 5);
  for (let i = 0; i < 3; i++) fx.push({ id: "sm" + i, kind: "smoke", pos: [LX - 5 + i * 5, 9.5, -6 - i * 9], size: 2.4, t: q(((f * 0.012 + i * 0.3) % 1), 0.02), alpha: 0.8 });
  for (let i = 0; i < 4; i++) fx.push({ id: "bd" + i, kind: "bird", pos: [LX - 8 + (f - B.s1) * 0.08 + i * 1.6, 12 + i * 0.6, -20 - i * 3], size: 1.0, t: q(((f * 0.1 + i * 0.27) % 1), 0.125) });
  return { cam, L: LP.london, actors: crowdActors(f, "busy", cam), fx, world: { board: { price: 128, up: false, chart: chartUp(0.1) }, dust: LON_DUST }, kicks: [], dof: { focus: dist(cam.pos, [LX, 2.5, -4]), cInf: 4 }, shadow: { c: [LX, 0, -3], r: 13 } };
});

// 3 SELL: at the counter, Newton sells; his coin stack doubles with two pops
const NL = [LX + 0.95, -7.2];
const stackAt = (out, base, n, seed) => { for (let i = 0; i < n; i++) out.push([base[0] + (H(i, seed) - 0.5) * 0.012, base[1] + 0.006 + i * 0.013, base[2] + (H(i, seed + 1) - 0.5) * 0.012, 0, (H(i, seed + 2) - 0.5) * 0.08, H(i, seed + 3) * 6]); };
shot("sell", B.s2, B.s3, (f) => {
  const cam = camKeys([
    { f: B.s2, pos: [LX + 0.95, 2.3, -2.3], look: [LX + 0.35, 2.45, -8.3], fov: 44 },
    { f: B.s3, pos: [LX + 0.85, 2.3, -2.8], look: [LX + 0.35, 2.5, -8.3], fov: 44, ease: (t) => t },
  ], f);
  CAMNOW = cam;
  const coins = [], d1 = B.doubled - 2, n = f < d1 - 14 ? 0 : f < d1 ? 12 : 24;
  const sq = (fi) => (f >= fi && f < fi + 9 ? 1 + 0.35 * Math.exp(-(f - fi) / 2.5) * Math.cos((f - fi) * 1.2) : 1);
  stackAt(coins, [LX + 0.15, 1.12, -7.75], Math.min(n, 12), 3);
  if (n > 12) stackAt(coins, [LX + 0.35, 1.12, -7.72], n - 12, 7);
  coins.forEach((c, i) => { const s = i < 12 ? sq(d1 - 14) : sq(d1); c[1] = 1.12 + (c[1] - 1.12) * s; });
  const actors = [person("newton", NEWTON, NL, f, 3, { expr: f >= d1 ? "proud" : "smile", armL: f >= d1 ? "point" : "hip", armR: "hip", look: f >= d1 ? -0.5 : 0 }), ...crowdActors(f, "busy", cam).slice(0, 5)];
  const fx = [];
  for (const fi of [d1 - 14, d1]) if (ext(f, fi, fi + 7)) fx.push({ id: "pop" + fi, kind: "burst", pos: pullTo([LX + 0.25, 1.38, -7.7], 0.3), size: 0.4, t: q((f - fi + 1) / 7, 0.14), col: "#fff3b0" });
  return { cam, L: LP.london, actors, fx, world: { coins, board: { price: 300, up: true, chart: chartUp(0.35) }, dust: LON_DUST }, kicks: [{ f: d1, a: 0.006 }], dof: { focus: dist(cam.pos, [NL[0], 1.6, NL[1]]), cInf: 8 }, shadow: { c: [LX + 1.5, 0, -7.5], r: 6 } };
});

// 4 RISE: the board climbs past a thousand; the crowd gets rich; Newton sweats in the foreground
shot("rise", B.s3, B.s4, (f) => {
  const cam = camKeys([
    { f: B.s3, pos: [LX + 0.2, 3.5, -5.6], look: [LX, 3.5, -9], fov: 40 },
    { f: B.rich - 14, pos: [LX + 1.6, 2.4, 1.8], look: [LX - 0.3, 2.3, -6], fov: 44, ease: easeInOut, path: [[LX + 1.0, 3.2, -2.5]] },
    { f: B.s4, pos: [LX + 1.75, 2.1, 2.6], look: [LX - 0.3, 2.0, -6], fov: 44, ease: (t) => t },
  ], f);
  CAMNOW = cam;
  const k = easeInOut(lin(B.s3 + 4, B.rich, f)), price = Math.round(lerp(300, 1050, k) / 10) * 10;
  const coins = [];
  for (let i = 0; i < 70; i++) { const t0 = B.s3 + 20 + (i % 35) * 1.6, t = (f - t0) / 30; if (t < 0) continue; const x = LX - 2.4 + 4.8 * H(i, 81), z = -5 + 9 * H(i, 82), y = 6 - 5.9 * t * t; coins.push(y > 0.02 ? [x, y, z, t * 10, t * 7, i] : [x, 0.012, z, 0, 0, i]); }
  const actors = crowdActors(f, "rich", cam);
  actors.push(person("newton", NEWTON, [LX + 1.15, 0.2], f, 3, { expr: f >= B.rich - 6 ? "nervous" : "worried", armL: "hang", armR: "hip", look: q(Math.sin(f * 0.15), 0.25), facing: -1 }));
  const fx = []; papersFx(fx, f, 9, [LX, 0, -1, 4.5, 10], false, 9);
  if (f >= B.rich - 6) fx.push({ id: "sw", kind: "sweat", pos: pullTo([LX + 1.42, 2.05, 0.3], 0.2), size: 0.11 });
  return { cam, L: LP.london, actors, fx, world: { coins, board: { price, up: true, chart: chartUp(0.35 + 0.65 * k) }, dust: LON_DUST }, kicks: [], dof: { focus: dist(cam.pos, f < B.rich - 20 ? [LX, 3.5, -9] : [LX + 1.15, 1.7, 0.2]), cInf: 7 }, shadow: { c: [LX, 0, -2], r: 11 } };
});

// 5 BUY: he slams his purse on the counter at a much higher price
shot("buy", B.s4, B.s5, (f) => {
  const slam = B.bought;
  const cam = camKeys([
    { f: B.s4, pos: [LX + 0.9, 2.25, -2.5], look: [LX + 0.35, 2.4, -8.3], fov: 44 },
    { f: B.s5, pos: [LX + 0.8, 2.0, -3.6], look: [LX + 0.35, 2.2, -8.3], fov: 43, ease: easeOut },
  ], f);
  CAMNOW = cam;
  const py = slam - 6, sq = f >= slam && f < slam + 10 ? 0.3 * Math.exp(-(f - slam) / 3) : 0;
  const purse = { pos: [LX + 0.25, fallY(f, py, slam, 1.75, 1.12), -7.75], rot: [0, 0.3, 0], scale: [1 + sq, 1 - sq, 1] };
  const actors = [person("newton", NEWTON, NL, f, 3, { expr: f >= slam ? "stubborn" : "nervous", armL: f >= py - 4 && f < slam + 8 ? "lift" : "hip", armR: f >= B.higher ? "point" : "hip", look: f >= B.higher ? -0.4 : 0 })];
  const fx = [];
  if (ext(f, slam, slam + 7)) fx.push({ id: "sl", kind: "burst", pos: pullTo([LX + 0.25, 1.38, -7.7], 0.3), size: 0.5, t: q((f - slam + 1) / 7, 0.14), col: "#fff3b0" });
  if (ext(f, slam, slam + 14)) fx.push({ id: "sp", kind: "puff", pos: [LX + 0.25, 1.2, -7.6], size: 0.8, t: q((f - slam) / 14, 0.07), alpha: 0.6 });
  return { cam, L: LP.london, actors, fx, world: { purse, board: { price: 1000, up: true, chart: chartUp(1) }, dust: LON_DUST }, kicks: [{ f: slam, a: 0.016 }], dof: { focus: dist(cam.pos, [LX + 1.9, 1.5, -7.6]), cInf: 8 }, shadow: { c: [LX + 1.5, 0, -7.5], r: 6 } };
});

// 6 CRASH: the board drops to 175, the sky goes grey, papers rain down, everyone panics
shot("crash", B.s5, B.s6, (f) => {
  const hit = B.crashed - 1;
  const cam = camKeys([
    { f: B.s5, pos: [LX + 0.6, 2.6, -2.0], look: [LX, 3.3, -9], fov: 44, roll: 0 },
    { f: B.s6, pos: [LX + 0.9, 2.3, 0.4], look: [LX, 3.0, -9], fov: 46, roll: -4, ease: easeOut },
  ], f);
  CAMNOW = cam;
  const k = smooth(lin(hit - 2, hit + 10, f)), L = blendL(LP.london, LP.storm, k);
  const price = f < hit ? 1050 : Math.round(lerp(1050, 175, easeOut(lin(hit, hit + 12, f))) / 5) * 5;
  const ch = chartUp(1); if (f >= hit) ch.push(lerp(1, 0.12, easeOut(lin(hit, hit + 10, f))));
  const fx = []; papersFx(fx, f, 12, [LX, 0, -2, 5, 10], true, 13);
  return { cam, L, actors: crowdActors(f, f >= hit ? "crash" : "rich", cam), fx, flash: f >= hit && f < hit + 4 ? [0.55, 0.35, 0.18, 0.06][f - hit] : 0, world: { board: { price, crash: f >= hit, chart: ch }, lanternGlow: f >= hit ? (Math.floor(f / 2) % 3 ? 0.3 : 1.0) : 1, dust: LON_DUST }, kicks: [{ f: hit, a: 0.03 }, { f: hit + 4, a: 0.012 }], dof: { focus: dist(cam.pos, [LX, 3.3, -9]), cInf: 3 }, shadow: { c: [LX, 0, -4], r: 12 } };
});

// 7 STUDY: night, moonlight through the window, dust in the beam, a candle; the last coin rolls off the desk
const SX = -200;
shot("study", B.s6, B.s7, (f) => {
  const cam = camKeys([
    { f: B.s6, pos: [SX + 1.0, 1.55, 2.3], look: [SX - 0.25, 1.45, -2.2], fov: 44 },
    { f: B.s7, pos: [SX + 0.8, 1.45, 1.45], look: [SX - 0.2, 1.35, -2.0], fov: 42, ease: (t) => smooth(t) },
  ], f);
  CAMNOW = cam;
  const coins = [], r0 = B.lost, t = Math.max(0, f - r0) / 30;
  const x = Math.min(SX + 1.1, SX + 0.55 + 0.9 * t), fall = Math.max(0, t - 0.6), y = 0.83 - 4.9 * fall * fall;
  coins.push([x + 0.3 * fall, Math.max(0.04, y), -1.12, Math.PI / 2, 0, -t * 14]);
  for (let i = 0; i < 2; i++) coins.push([SX + 0.25 + i * 0.12, 0.827, -1.25 - i * 0.05, 0, 0, i]);
  const purse = { pos: [SX + 0.45, 0.82, -1.35], rot: [0, 0.5, 0], scale: [1.0, 0.55, 1.0] };
  const actors = [{ ...person("newton", NEWTON, [SX + 0.15, -2.2], f, 3, { expr: "sad", armL: "hang", armR: f >= B.millions ? "temple" : "hang", headTilt: q(-6 + idle(f, 3).head * 0.4, 1), look: f >= r0 + 6 ? 0.5 : 0 }), y: -0.42 }];
  const fx = [{ id: "cg", kind: "glow", pos: [SX - 0.35, 1.1, -1.45], size: 1.1, alpha: 0.75 }];
  return { cam, L: LP.night, actors, fx, vign: 0.42, world: { coins, purse, candle: 1, beam: { pos: [SX - 0.9, 1.35, -2.1], rot: [-0.55, 0, 0], o: 0.22 }, dust: { c: [SX - 0.8, 1.6, -2.1], s: [1.6, 1.8, 1.6], col: [0.9, 1.05, 1.6], size: 0.014 } }, kicks: [], dof: { focus: dist(cam.pos, [SX + 0.2, 1.2, -1.6]), cInf: 10 }, shadow: { c: [SX - 1, 0, -1], r: 5 } };
});

// 8 TWIST: dusk orchard; the apple drops past him onto the empty purse; deadpan; a new apple starts to fall (loops to frame 0)
shot("twist", B.s7, TOTAL, (f) => {
  const cam = camKeys([
    { f: B.s7, pos: [2.2, 1.15, 3.6], look: [0.45, 1.05, -0.1], fov: 40 },
    { f: TOTAL, pos: [1.95, 1.06, 3.1], look: [0.47, 1.0, -0.1], fov: 40, ease: (t) => smooth(t) },
  ], f);
  CAMNOW = cam;
  const af = B.fall - 6, land = B.fall + 6;
  let apple = f < af ? null : f < land ? { pos: [0.98, lerp(3.0, 0.32, easeIn(lin(af, land, f))), 0.32], rot: [0, 0, f * 0.1] } : { pos: [0.98 + 0.12 * Math.min(1, (f - land) / 10), Math.max(0.1, 0.32 + 0.12 * Math.sin(lin(land, land + 8, f) * Math.PI) - 0.22 * Math.min(1, (f - land) / 8)), 0.34], rot: [0, 0, 0.6 - (f - land) * 0.04] };
  const purse = { pos: [0.98, 0, 0.32], rot: [0, 0.4, 0.25], scale: [1.05, 0.5, 1.05] };
  const actors = [person("newton", NEWTON, NW, f, 3, { mode: "sit", armL: "knee", armR: "knee", expr: f < af ? "sad" : f < B.sell ? "squint" : "neutral", look: f >= B.sell ? 0 : f >= af ? 0.6 : -0.3, headTilt: q(f >= af && f < B.sell ? 8 : 0, 1) })];
  const fx = [];
  if (ext(f, land, land + 7)) fx.push({ id: "tk", kind: "burst", pos: pullTo([0.98, 0.45, 0.32], 0.3), size: 0.35, t: q((f - land + 1) / 7, 0.14), col: "#fff3b0" });
  return { cam, L: LP.dusk, actors, fx, world: { apple, purse, dust: { ...ORCH_DUST, col: [1.6, 1.1, 0.8] } }, kicks: [{ f: land, a: 0.006 }], dof: { focus: dist(cam.pos, f < af ? HEAD : [0.9, 0.6, 0.25]), cInf: 10 }, shadow: { c: [0.5, 0, -0.4], r: 6 } };
});

export const shotAt = (f) => S.find((s) => f >= s.a && f < s.b) || S[S.length - 1];
export const frameState = (f) => {
  CAMNOW = null;
  const s = shotAt(f), r = s.fn(f);
  const cam = { ...r.cam, pos: [...r.cam.pos], look: [...r.cam.look] };
  const [kx, ky] = kick(f, r.kicks || []);
  if (kx || ky) { const d = dist(cam.pos, cam.look), R = camRight(cam), U = camUp(cam); cam.look = add3(cam.look, [R[0] * kx * d + U[0] * ky * d, R[1] * kx * d + U[1] * ky * d, R[2] * kx * d + U[2] * ky * d]); }
  const world = { eaten: [], guns: [], truck: null, casings: 0, ...(r.world || {}) };
  return { shot: s.id, cam, light: r.L, actors: r.actors || [], herd: [], herdTilt: 0, fx: r.fx || [], world, flash: r.flash || 0, vign: r.vign ?? 0.2, inkK: 1, dof: r.dof, shadow: r.shadow };
};
