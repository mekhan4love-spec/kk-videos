// Staging for "The War Australia Lost to Birds" (Emu War, Western Australia, 1932). Pure functions of the frame.
import { clamp, lin, smooth, smoother, easeOut, easeIn, easeInOut, back, spring, lerp, lerp3, add3, camKeys, kick, blinkAt, idle, q } from "./motion.js";
import { MAJOR, SOLDIER_A, SOLDIER_B, FARMER } from "./castdefs.js";

export const FPS = 30, TOTAL = 1332;

// ---------------- world layout (flat ground, y up; road runs along x at z ~ 24) ----------------
export const FIELD = { x0: -70, x1: 70, z0: -95, z1: 10, row: 1.25, seg: 1.6 };
export const ROAD = [[-460, 30], [-220, 26], [-60, 24], [60, 25], [220, 22], [460, 18]];
export const HOUSE = [42, 46, 0], TANK = [28, 41], MILL = [56, 40, 0.5];
export const DAM = [-140, -44, 12];
export const BALES = [[-126.6, -24], [-124.6, -24.2], [-122.6, -24]];
export const PILE = [-125.4, -20.4];
export const FENCES = [
  [[-72, 12], [72, 12], [72, -97], [-72, -97]],
  [[-72, -97], [-72, -40]], [[-72, -30], [-72, 12]],
  [[100, 12], [330, 12]], [[100, -70], [100, 12]],
];
export const TREES = [[-84, 44, 1.2], [-96, 58, 1.4], [92, 54, 1.3], [112, 4, 1.1], [-18, 62, 1.5], [70, 70, 1.2], [-150, 2, 1.3], [-108, -6, 1.0], [-160, -70, 1.4], [-118, -66, 1.2], [20, 70, 1.1], [130, 40, 1.4], [205, -58, 1.3], [250, 30, 1.5], [-200, 40, 1.4], [-60, 50, 1.1], [86, -30, 1.2], [-88, -60, 1.3]];

// ---------------- light presets ----------------
const LP = {
  day: { az: 112, el: 52, sun: [1.22, 1.13, 0.98], amb: [0.36, 0.37, 0.46], gnd: [0.34, 0.27, 0.2], top: "#2f78d6", mid: "#86b6ea", hor: "#d8e2ee", fog: [140, 1500], sat: 1.12, lift: [0.02, 0.025, 0.05], gain: [1, 1, 1], card: [1, 1, 1], cloud: [1, 1, 1], disc: 0 },
  late: { az: 150, el: 22, sun: [1.42, 1.1, 0.8], amb: [0.33, 0.33, 0.47], gnd: [0.3, 0.24, 0.19], top: "#4580d0", mid: "#a8c2e2", hor: "#f2dcb8", fog: [120, 1400], sat: 1.14, lift: [0.025, 0.02, 0.05], gain: [1.02, 1, 0.97], card: [1.03, 0.99, 0.94], cloud: [1, 0.94, 0.86], disc: 0.003 },
  golden: { az: 170, el: 9, sun: [1.62, 0.98, 0.54], amb: [0.31, 0.28, 0.48], gnd: [0.27, 0.21, 0.19], top: "#5d6fc0", mid: "#e6a98e", hor: "#ffcf8e", fog: [100, 1200], sat: 1.15, lift: [0.03, 0.02, 0.06], gain: [1.04, 0.99, 0.94], card: [1.06, 0.95, 0.83], cloud: [1, 0.84, 0.72], disc: 0.005 },
};

// ---------------- helpers ----------------
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const norm = (a) => { const l = Math.hypot(...a) || 1; return a.map((v) => v / l); };
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const dist = (a, b) => Math.hypot(...sub(a, b));
const camRight = (c) => norm(cross(sub(c.look, c.pos), [0, 1, 0]));
const camUp = (c) => norm(cross(camRight(c), sub(c.look, c.pos)));
const lightAng = (c, L, mirror = 1) => {
  const d = [Math.cos(L.el * Math.PI / 180) * Math.cos(L.az * Math.PI / 180), Math.sin(L.el * Math.PI / 180), Math.cos(L.el * Math.PI / 180) * Math.sin(L.az * Math.PI / 180)];
  const r = camRight(c), u = camUp(c);
  const sx = (d[0] * r[0] + d[1] * r[1] + d[2] * r[2]) * mirror, sy = d[0] * u[0] + d[1] * u[1] + d[2] * u[2];
  return q(Math.atan2(-Math.max(0.25, sy), sx), 0.35);
};
const mirrorOf = (c, dir) => { const r = camRight(c); return dir[0] * r[0] + dir[1] * r[2] < 0 ? -1 : 1; };
const ext = (f, a, b) => f >= a && f < b;
const H = (i, k = 0) => { const x = Math.sin(i * 127.1 + k * 311.7 + 7.3) * 43758.5453; return x - Math.floor(x); };
let CAMNOW = null;
const pullTo = (p, d = 0.6) => { if (!CAMNOW) return p; const v = sub(CAMNOW.pos, p), l = Math.hypot(...v) || 1; return add3(p, v.map((x) => (x * Math.min(d, l * 0.5)) / l)); };
const talk = (f, a, b, seed = 1) => { if (f < a || f >= b) return null; const k = Math.floor((f - a) / 4 + H(seed, Math.floor((f - a) / 4)) * 0.6); return ["talk", "talk2", "neutral", "talk"][k % 4]; };
const gunTip = (g) => [g.pos[0] + Math.cos(g.yaw) * 1.25, g.pos[1] + 0.95, g.pos[2] + Math.sin(g.yaw) * 1.25];
const muzzle = (out, id, f, fi, p, size = 0.9) => { if (f >= fi && f < fi + 3) out.push({ id: id + fi % 2, kind: "burst", pos: p, size, t: q((f - fi + 1) / 3, 0.34), col: "#ffd24a" }); };
const puff = (out, id, f, fi, p, size = 1.4, len = 20, alpha = 0.8) => { if (f >= fi && f < fi + len) out.push({ id, kind: "puff", pos: p, size, t: q((f - fi) / len, 0.05), alpha }); };
const truckLocal = (T, lx, ly, lz) => [T.pos[0] + lx * Math.cos(T.yaw) - lz * Math.sin(T.yaw), ly + (T.bounce || 0), T.pos[1] + lx * Math.sin(T.yaw) + lz * Math.cos(T.yaw)];
const wphase = (d, stride = 1.5) => q((((d / stride) % 1) + 1) % 1, 1 / 8);
const frIdx = (ph) => Math.floor((((ph % 1) + 1) % 1) * 8) % 8;

// a person card (front view)
const person = (id, outfit, pos, f, seed, L, opts = {}, extra = {}) => ({
  id, kind: "front", outfit, pos, ...extra,
  opts: { expr: "neutral", blink: blinkAt(f, seed), seed, light: L, tilt: q(idle(f, seed).tilt, 0.5), headTilt: q(idle(f, seed).head * 0.5, 1), ...opts },
});

// ---------------- shots ----------------
const SHOTS = [];
const shot = (id, a, b, fn) => SHOTS.push({ id, a, b, fn });

// hook + payoff staging spot: an emu in the wheat at the south edge, soldiers behind
const E = [6.0, 4.6];

// 1 HOOK: an emu stares down the lens; behind it the army aims a machine gun. On "And lost" a white flag goes up.
shot("hook", 0, 172, (f) => {
  const cam = camKeys([
    { f: 0, pos: [6.6, 1.98, 8.0], look: [5.85, 1.62, 3.0], fov: 38 },
    { f: 96, pos: [6.5, 1.96, 7.6], look: [5.8, 1.64, 3.0], fov: 37, ease: (t) => t },
    { f: 172, pos: [6.4, 1.92, 7.2], look: [5.85, 1.66, 3.0], fov: 35, ease: smooth },
  ], f);
  const L = LP.day;
  const back = f >= 98 && f < 146, foc = smoother(lin(96, 110, f)) * (1 - smoother(lin(140, 152, f)));
  const sm = f >= 152;
  const actors = [
    { id: "emu", kind: "emuF", pos: E, opts: { expr: sm ? "smug" : f >= 124 && f < 152 ? "stare" : "stare", blink: f >= 124 && f < 128 ? 1 : blinkAt(f, 41) * (f < 150 ? 1 : 0), look: q(f >= 100 && f < 146 ? -0.6 : 0, 0.3), seed: 41, light: -2.3, tilt: q(sm ? 8 * smoother(lin(152, 160, f)) : idle(f, 4).head, 1), sway: q(sm ? 6 : 3 * Math.sin(f * 0.05), 1), chew: 0 } },
    person("major", MAJOR, [3.3, -1.6], f, 21, -2.3, { expr: f >= 156 ? "shock" : "proud", armR: f >= 100 && f < 150 ? "point" : "hang", armL: "hip" }),
    person("solA", SOLDIER_A, [4.15, -2.6], f, 23, -2.3, { expr: f >= 150 ? "nervous" : "stern", armR: f >= 150 ? "flag" : "hang", wave: q((f * 0.07) % 1, 0.125) }),
    person("solB", SOLDIER_B, [6.9, -2.2], f, 25, -2.3, { expr: f >= 154 ? "shock" : "stern", armL: "carry", armR: "carry" }),
  ];
  const guns = [{ pos: [4.6, 0, -0.9], yaw: 1.4, pitch: 0.02 }];
  const fx = [];
  if (f >= 150) fx.push({ id: "sw", kind: "sweat", pos: [4.45, 2.0, -2.5], size: 0.14 });
  return { cam, L, actors, fx, world: { eaten: [[E[0], E[1], 1.4], [4.6, -1.8, 2.6]], guns }, kicks: [{ f: 152, a: 0.006 }], dof: { focus: back ? lerp(dist(cam.pos, [E[0], 1.6, E[1]]), dist(cam.pos, [4.2, 1.6, -2.2]), foc) : dist(cam.pos, [E[0], 1.6, E[1]]), cInf: 11 }, shadow: { c: [4.5, 0, 0], r: 12 } };
});

// herd generator: n emus in a block, deterministic
const block = (n, seed, w, d) => Array.from({ length: n }, (_, i) => ({ dx: (H(i, seed) - 0.5) * w, dz: (H(i, seed + 1) - 0.5) * d, ph: H(i, seed + 2), s: 0.92 + 0.16 * H(i, seed + 3) }));
const HERD1 = block(150, 3, 46, 64);

// 2 HERD: aerial; twenty thousand emus march over the fence into the wheat
shot("herd", 172, 382, (f) => {
  const cam = camKeys([
    { f: 172, pos: [-34, 46, 30], look: [-74, 0, -30], fov: 44 },
    { f: 300, pos: [-36, 24, 22], look: [-62, 1, -26], fov: 42, ease: smoother },
    { f: 382, pos: [-40, 5.2, 9.5], look: [-50, 1.6, -10], fov: 40, ease: easeInOut },
  ], f);
  const L = LP.day, cx = lerp(-92, -58, lin(172, 382, f));
  const herd = HERD1.map((e) => {
    const x = cx + e.dx, z = -36 + e.dz;
    return { x, z, dx: 1, dz: 0, fr: "walk" + frIdx(e.ph + f * 0.045), s: e.s };
  });
  const tilt = 1 - smoother(lin(250, 340, f));
  const fx = [];
  for (let i = 0; i < 5; i++) fx.push({ id: "bird" + i, kind: "bird", pos: [-80 + (f - 172) * 0.25 + i * 3, 26 + i * 2 + Math.sin(f * 0.05 + i), 10 - i * 4], size: 1.6, t: q(((f * 0.09 + i * 0.27) % 1), 0.125) });
  return { cam, L, actors: [], herd, herdTilt: tilt, fx, world: {}, inkK: lerp(1, 0.55, tilt), kicks: [], dof: { focus: 40, cInf: 0 }, shadow: { c: lerp3([-60, 0, -30], [-52, 0, -14], smooth(lin(250, 382, f))), r: lerp(70, 22, smooth(lin(250, 382, f))) } };
});

// 3 EAT: low in the wheat; the emus eat everything while the farmer watches
const EATERS = [[-31.5, -7.5, 1], [-28.2, -10.6, -1], [-35.0, -12.5, 1], [-26.2, -15.0, 1], [-33.0, -17.0, -1]];
const EATH = block(26, 9, 26, 22);
shot("eat", 382, 446, (f) => {
  const cam = camKeys([
    { f: 382, pos: [-22.6, 2.5, 2.6], look: [-30.5, 0.7, -9.5], fov: 40 },
    { f: 446, pos: [-23.4, 2.6, 1.4], look: [-30.5, 0.8, -10.2], fov: 38, ease: (t) => t },
  ], f);
  const L = LP.day;
  const grow = smooth(lin(382, 430, f));
  const eaten = EATERS.map(([x, z]) => [x + 0.8, z, 0.8 + 3.2 * grow]);
  const up = f >= 405;
  const actors = EATERS.slice(0, 3).map(([x, z, d], i) => {
    const per = 11 + i * 2, t = ((f - 382 + i * 4) % per) / per, k = up ? lerp(1, 0, smoother(lin(405, 413, f))) : t < 0.4 ? smooth(t / 0.4) : 1 - smooth((t - 0.4) / 0.6);
    return { id: "eat" + i, kind: "emuS", pos: [x, z], dir: [d, 0], opts: { mode: "peck", k: q(k, 0.1), expr: up ? "smug" : "smug", seed: 50 + i, light: lightAng(cam, L, mirrorOf(cam, [d, 0])), wheat: up, chew: up ? q(0.5 + 0.5 * Math.sin(f * 1.3 + i), 0.5) : 0, blink: blinkAt(f, 50 + i) } };
  });
  actors.push(person("farmer", FARMER, [-24.7, -1.1], f, 27, -2.0, { expr: up ? "shock" : "worried", armL: up ? "temple" : "hang", armR: up ? "temple" : "hip", facing: -1 }));
  const herd = EATH.map((e, i) => ({ x: -34 + e.dx, z: -20 + e.dz, dx: H(i, 4) < 0.5 ? 1 : -1, dz: 0, fr: up && i % 2 ? "stand" : "peck" + (Math.floor(f / 3 + i) % 4), s: e.s }));
  for (const [x, z] of EATERS.slice(3)) eaten.push([x, z, 0.8 + 3.2 * grow]);
  for (const e of EATH.slice(0, 12)) eaten.push([-34 + e.dx, -20 + e.dz, 0.5 + 3.5 * grow]);
  const fx = [];
  if (f >= 405) fx.push({ id: "q", kind: "q", pos: [-24.25, 2.45, -0.9], size: 0.3 });
  return { cam, L, actors, herd, fx, world: { eaten }, kicks: [{ f: 406, a: 0.008 }], dof: { focus: dist(cam.pos, [-30.5, 1, -9.5]), cInf: 6 }, shadow: { c: [-29, 0, -9], r: 14 } };
});

// 4 ARMY: one major, two soldiers, two machine guns (a lateral track along the line-up)
const LU = { major: [-42.0, 29.0], a: [-39.65, 29.25], b: [-38.45, 28.85], g1: [-36.3, 0, 29.1], g2: [-35.0, 0, 28.5] };
shot("army", 446, 609, (f) => {
  const cam = camKeys([
    { f: 446, pos: [-41.4, 1.7, 33.0], look: [-42.0, 1.5, 29.0], fov: 37 },
    { f: 508, pos: [-41.6, 1.72, 32.6], look: [-42.0, 1.52, 29.0], fov: 36, ease: (t) => t },
    { f: 528, pos: [-38.6, 1.62, 33.5], look: [-39.05, 1.4, 29.0], fov: 38, ease: smoother },
    { f: 556, pos: [-38.7, 1.6, 33.2], look: [-39.05, 1.42, 29.0], fov: 37, ease: (t) => t },
    { f: 574, pos: [-35.3, 1.8, 33.9], look: [-35.65, 0.85, 28.8], fov: 40, ease: smoother },
    { f: 609, pos: [-35.35, 1.7, 33.2], look: [-35.65, 0.85, 28.8], fov: 38, ease: (t) => t },
  ], f);
  const L = LP.day;
  const salM = f >= 494, salS = f >= 529;
  const actors = [
    person("major", MAJOR, LU.major, f, 21, -2.2, { expr: salM ? "proud" : "stern", armR: salM ? "salute" : "hang", armL: "hang" }),
    person("solA", SOLDIER_A, LU.a, f, 23, -2.2, { expr: "stern", armR: salS ? "salute" : "hang" }),
    person("solB", SOLDIER_B, LU.b, f, 25, -2.2, { expr: salS ? "stern" : "neutral", armR: salS ? "salute" : "hang" }),
  ];
  const guns = [{ pos: LU.g1, yaw: 2.0, pitch: 0.06 }, { pos: LU.g2, yaw: 2.25, pitch: 0.06 }];
  const fx = [];
  for (const [fi, g] of [[562, LU.g1], [578, LU.g2]]) if (ext(f, fi, fi + 8)) fx.push({ id: "ting" + fi, kind: "burst", pos: pullTo([g[0] + 0.1, 1.08, g[2] + 0.3], 0.3), size: 0.35, t: q((f - fi + 1) / 8, 0.125), col: "#ffffff" });
  CAMNOW = cam;
  return { cam, L, actors, fx, world: { guns, truck: { pos: [-30.5, 21.0], yaw: 0.35, wheel: 0 } }, kicks: [{ f: 494, a: 0.006 }, { f: 529, a: 0.006 }], dof: { focus: dist(cam.pos, cam.look), cInf: 8 }, shadow: { c: [-38.5, 0, 28], r: 10 } };
});

// 5 SPLIT: aerial over the paddock; the gun fires and the mob bursts into little groups, every direction
const P0 = [182, -26];
const HERD2 = block(120, 21, 22, 20).map((e, i) => ({ ...e, g: Math.floor(H(i, 30) * 9) }));
shot("split", 609, 740, (f) => {
  const cam = camKeys([
    { f: 609, pos: [182, 30, 4], look: [182, 0, -22], fov: 46, roll: 0 },
    { f: 740, pos: [182, 44, 10], look: [182, 0, -25], fov: 46, roll: 5, ease: (t) => smooth(t) },
  ], f);
  const L = LP.day;
  const herd = HERD2.map((e, i) => {
    const t0 = 628 + e.g * 2 + Math.floor(H(i, 31) * 4);
    const ang = (e.g / 9) * Math.PI * 2 + 0.35, dirx = Math.cos(ang), dirz = Math.sin(ang);
    const run = Math.max(0, f - t0) / 30, d = run * 11 - (run > 0 ? 0 : 0);
    const x = P0[0] + e.dx * 0.6 + dirx * (d + 3 * smooth(clamp(run * 3))), z = P0[1] + e.dz * 0.6 + dirz * (d + 3 * smooth(clamp(run * 3)));
    return { x, z, dx: f >= t0 ? dirx : H(i, 5) < 0.5 ? 1 : -1, dz: f >= t0 ? dirz : 0, fr: f >= t0 ? "run" + frIdx(e.ph + f * 0.1) : "peck" + (Math.floor(f / 4 + i) % 4), s: e.s };
  });
  const g = { pos: [182, 0, -6.5], yaw: -Math.PI / 2, pitch: 0.04 };
  const actors = [person("solA", SOLDIER_A, [181.2, -5.6], f, 23, -2.2, { expr: f >= 630 ? "shock" : "stern", armL: "carry", armR: "carry" }), person("major", MAJOR, [183.3, -5.2], f, 21, -2.2, { expr: f >= 632 ? "shock" : "proud", armR: f < 630 ? "point" : "temple", armL: f >= 632 ? "temple" : "hip" })];
  const fx = [];
  for (const fi of [612, 616, 620, 624]) muzzle(fx, "mz", f, fi, gunTip(g), 1.6);
  for (let k = 0; k < 9; k++) puff(fx, "d" + k, f, 628 + k * 2, [P0[0] + Math.cos((k / 9) * 6.28 + 0.35) * 6, 0.6, P0[1] + Math.sin((k / 9) * 6.28 + 0.35) * 6], 6, 26, 0.7);
  return { cam, L, actors, herd, herdTilt: 1, fx, world: { guns: [g] }, inkK: 0.6, kicks: [{ f: 612, a: 0.006 }, { f: 628, a: 0.01 }], dof: { focus: 50, cInf: 0 }, shadow: { c: [182, 0, -22], r: 50 } };
});

// 6 MOUNT: two soldiers heave the gun up onto the truck bed
const TP = { pos: [150, -2], yaw: 0, wheel: 0 };
shot("mount", 740, 816, (f) => {
  const cam = camKeys([
    { f: 740, pos: [148.0, 1.9, 6.4], look: [148.7, 1.35, -1.8], fov: 40 },
    { f: 816, pos: [148.2, 1.8, 5.2], look: [148.7, 1.4, -1.8], fov: 38, ease: (t) => t },
  ], f);
  const L = LP.day;
  const lift = smoother(lin(752, 792, f)), land = f >= 796;
  const T = { ...TP };
  let gun;
  if (!land) {
    const a = [148.6, 0.12, -0.05], b = [148.55, 1.35, -1.4];
    const p = lerp3(a, b, lift); p[1] += 0.25 * Math.sin(lift * Math.PI);
    gun = { pos: p, yaw: 0, pitch: 0.05 * Math.sin(f * 0.6) * (1 - lift), legs: false };
  } else gun = { mount: "truck", pos: [-1.45, 1.06 + 0.04 * Math.max(0, 1 - (f - 796) / 4), 0], yaw: 0, pitch: 0.04 };
  const arm = land ? "hip" : lift > 0.4 ? "lift" : "carry";
  const actors = [
    person("solA", SOLDIER_A, [147.55, 0.0], f, 23, -2.2, { expr: land ? "proud" : "pained", armL: arm, armR: land ? "hang" : arm, facing: 1 }),
    person("solB", SOLDIER_B, [149.65, 0.05], f, 25, -2.2, { expr: land ? "relief" : "pained", armL: land ? "hang" : arm, armR: arm, facing: -1 }),
  ];
  const fx = [];
  puff(fx, "thunk", f, 797, [148.6, 1.3, -1.1], 1.6, 16);
  if (ext(f, 797, 803)) fx.push({ id: "tb", kind: "burst", pos: [148.6, 1.9, -1.0], size: 0.6, t: q((f - 796) / 6, 0.17), col: "#fff3b0" });
  return { cam, L, actors, fx, world: { truck: T, guns: [gun] }, kicks: [{ f: 797, a: 0.014 }], dof: { focus: dist(cam.pos, [148.6, 1.3, -0.4]), cInf: 7 }, shadow: { c: [149, 0, -1], r: 10 } };
});

// 7 CHASE: the truck bounces after the emus; they pull away
const truckX = (f) => { const t = (f - 816) / 30; return 120 + 8.5 * t - (f > 846 ? 0.5 * 4.5 * ((f - 846) / 30) ** 2 : 0); };
const CH_EMU = block(12, 40, 6, 7);
shot("chase", 816, 876, (f) => {
  const tx = truckX(f), z0 = -18;
  const T = { pos: [tx, z0], yaw: 0, wheel: (tx - 120) / 0.55, bounce: 0.09 * Math.abs(Math.sin(f * 0.85)), pitch: 0.035 * Math.sin(f * 0.7), roll: 0.025 * Math.sin(f * 1.1) };
  const cam = { pos: [tx - 7.0, 3.3 + 0.05 * Math.sin(f * 0.85), z0 + 4.6], look: [tx + 10, 1.1, z0 - 3.0], fov: 44 };
  CAMNOW = cam;
  const L = LP.day;
  const herd = CH_EMU.map((e, i) => {
    const rel = 7 + i * 1.3 + e.dx + ((f - 816) / 30) * 1.5 + (f > 840 ? 0.5 * 9 * ((f - 840) / 30) ** 2 : 0);
    return { x: tx + rel, z: z0 - 2.5 + e.dz, dx: 1, dz: 0, fr: "run" + frIdx(e.ph + f * 0.11), s: e.s };
  });
  const gun = { mount: "truck", pos: [-1.45, 1.06, 0], yaw: 0.12 * Math.sin(f * 0.3), pitch: 0.06 + 0.05 * Math.sin(f * 0.9) };
  const gp = truckLocal(T, -2.3, 1.06, 0.55);
  const actors = [{ ...person("solA", SOLDIER_A, [gp[0], gp[2]], f, 23, lightAng(cam, L), { expr: f >= 842 ? "dazed" : "pained", armL: "carry", armR: "carry", tilt: q(5 * Math.sin(f * 0.85), 1) }), y: gp[1] }];
  const fx = [];
  const tip = truckLocal(T, -1.45 + 1.25 * Math.cos(gun.yaw), 1.06 + 0.95, 1.25 * Math.sin(gun.yaw));
  for (const fi of [820, 824, 828, 832, 836]) muzzle(fx, "mz", f, fi, tip, 0.9);
  for (const [fi, k] of [[822, 0], [826, 1], [830, 2], [834, 3], [838, 4]]) puff(fx, "hit" + k, f, fi, [tx + 9 + k * 2.2, 0.4, z0 - 4.5 + (k % 2) * 3.5], 1.6, 14);
  for (let k = 0; k < 6; k++) { const fi = 816 + k * 9 + (f - 816 - k * 9 >= 0 ? 0 : 0); const age = (((f - 816 - k * 9) % 54) + 54) % 54; fx.push({ id: "dust" + k, kind: "puff", pos: [tx - 2.6 - age * 0.12, 0.5 + age * 0.01, z0 + 0.95], size: 1.6 + age * 0.05, t: q(age / 54, 0.04), alpha: 0.75 }); void fi; }
  if (f >= 846) for (let k = 0; k < 3; k++) puff(fx, "ex" + k, f, 846 + k * 7, truckLocal(T, -2.6, 0.7, -0.9), 1.2, 16);
  for (const p of fx) if (p.id.startsWith("ex")) p.kind = "puffc";
  return { cam, L, actors, herd, herdTilt: 0, fx, world: { truck: T, guns: [gun] }, kicks: [{ f: 820, a: 0.005 }, { f: 828, a: 0.005 }, { f: 836, a: 0.005 }, { f: 846, a: 0.01 }], dof: { focus: dist(cam.pos, [tx + 1, 1, z0]), cInf: 2 }, shadow: { c: [tx + 6, 0, z0], r: 16 } };
});

// 8 AMBUSH: behind the hay bales by the dam, heads pop up and down
const AMB_EMU = [[-126.6, -29.0, 1, 0.0], [-122.6, -30.0, -1, 0.4], [-128.2, -27.4, 1, 0.7], [-121.0, -27.8, -1, 0.2]];
const peekY = (f, s, a = 875) => { const duck = smoother(lin(903, 908, f)) * (1 - smoother(lin(916 + s * 2, 928 + s * 2, f))); return q(lerp(0.36, -0.75, duck) - 0.9 * (1 - smoother(lin(a + s * 3, a + 10 + s * 3, f))), 0.02); };
shot("ambush", 876, 932, (f) => {
  const cam = camKeys([
    { f: 876, pos: [-124.6, 1.95, -36.0], look: [-124.6, 1.35, -23.4], fov: 40 },
    { f: 932, pos: [-124.6, 1.95, -34.6], look: [-124.6, 1.4, -23.4], fov: 38, ease: (t) => t },
  ], f);
  const L = LP.day;
  const actors = [
    { ...person("solA", SOLDIER_A, [-126.6, -22.75], f, 23, -2.0, { expr: f >= 903 ? "nervous" : "stern", look: q(Math.sin(f * 0.08), 0.5) }), y: peekY(f, 0) },
    { ...person("solB", SOLDIER_B, [-124.5, -22.6], f, 25, -2.0, { expr: f >= 903 ? "nervous" : "stern", look: q(-Math.sin(f * 0.08), 0.5) }), y: peekY(f, 1) },
    { ...person("major", MAJOR, [-122.6, -22.8], f, 21, -2.0, { expr: f >= 903 ? "whistle" : "stern", armL: "binoc", armR: "binoc" }), y: peekY(f, 2) },
  ];
  for (const [i, [x, z, d, o]] of AMB_EMU.entries()) {
    const dx = (f - 876) / 30 * 1.0 * d;
    actors.push({ id: "ae" + i, kind: "emuS", pos: [x + dx, z], dir: [d, 0], opts: { mode: "walk", phase: wphase(Math.abs(dx) + o * 1.5), expr: "stare", seed: 60 + i, light: lightAng(cam, L, mirrorOf(cam, [d, 0])), blink: blinkAt(f, 60 + i) } });
  }
  const guns = [{ pos: [-124.5, 0.78, -23.6], yaw: -Math.PI / 2, pitch: -0.02, legs: false }];
  return { cam, L, actors, fx: [], world: { guns }, kicks: [{ f: 905, a: 0.006 }], dof: { focus: dist(cam.pos, [-124.6, 1.5, -23]), cInf: 7 }, shadow: { c: [-124.6, 0, -26], r: 11 } };
});

// 9 JAM: close on the gun; it clicks, a spring pops out, an emu leans in to look
shot("jam", 932, 975, (f) => {
  const cam = camKeys([
    { f: 932, pos: [-121.2, 2.05, -25.6], look: [-124.3, 1.72, -23.3], fov: 40 },
    { f: 975, pos: [-121.6, 2.0, -25.2], look: [-124.3, 1.74, -23.3], fov: 37, ease: (t) => t },
  ], f);
  CAMNOW = cam;
  const L = LP.day, jam = f >= 950;
  const actors = [{ ...person("solB", SOLDIER_B, [-124.5, -22.6], f, 25, -2.0, { expr: jam ? (f >= 958 ? "nervous" : "shock") : "pained", look: jam ? 0.5 : 0 }), y: 0.36 }];
  const lean = smoother(lin(958, 972, f));
  actors.push({ id: "peek", kind: "emuS", pos: [lerp(-127.6, -126.1, lean), -25.2], dir: [1, 0], opts: { mode: "stand", expr: "stare", look: 1, seed: 66, light: lightAng(cam, L), blink: blinkAt(f, 66), neckUp: q(0.3 * lean, 0.1) } });
  const g = { pos: [-124.5, 0.78, -23.6], yaw: -Math.PI / 2, pitch: jam ? 0.04 * Math.max(0, 1 - (f - 950) / 6) * Math.sin(f * 3) : -0.02, legs: false };
  const fx = [];
  const tip = gunTip(g);
  for (const fi of [936, 940, 944]) muzzle(fx, "mz", f, fi, pullTo(tip, 0.3), 0.7);
  if (f >= 950 && f < 975) fx.push({ id: "spr", kind: "spring", pos: [-124.25, 2.2, -24.1], size: 0.55, t: q(lin(950, 962, f), 0.05) });
  puff(fx, "jp", f, 951, [-124.4, 1.75, -24.2], 0.8, 18);
  for (const p of fx) if (p.id === "jp") { p.kind = "puffc"; }
  if (f >= 960) fx.push({ id: "sw", kind: "sweat", pos: [-124.2, 2.3, -22.7], size: 0.1 });
  return { cam, L, actors, fx, world: { guns: [g] }, kicks: [{ f: 951, a: 0.012 }], dof: { focus: dist(cam.pos, [-124.4, 1.65, -23.5]), cInf: 9 }, shadow: { c: [-124.5, 0, -24], r: 6 } };
});

// 10 BULLETS: golden, the casings pile; crane up over the tired soldiers to the dam, still full of emus
const DAM_EMU = Array.from({ length: 110 }, (_, i) => {
  const a = Math.PI * (0.05 + 0.9 * H(i, 70)) + Math.PI, r = 4 + 26 * Math.sqrt(H(i, 71));
  return { x: DAM[0] + Math.cos(a) * (DAM[2] + 2 + r * 0.6) + (H(i, 72) - 0.5) * 8, z: DAM[1] + Math.sin(a) * -1 * (DAM[2] * 0.3 + r) * -1 + 10 + (H(i, 73) - 0.5) * 6, k: H(i, 74), dxs: H(i, 75) < 0.5 ? 1 : -1, s: 0.92 + 0.16 * H(i, 76) };
}).filter((e) => e.z < -29 && Math.hypot(e.x - DAM[0], e.z - DAM[1]) > DAM[2] + 1);
const damHerd = (f, walk = 0) => DAM_EMU.map((e, i) => ({ x: e.x + walk * e.dxs * 0, z: e.z, dx: e.dxs, dz: 0, fr: e.k < 0.45 ? "peck" + (Math.floor(f / 5 + i) % 4) : e.k < 0.65 ? "sit" : e.k < 0.85 ? "stand" : "walk" + frIdx(H(i, 77) + f * 0.03), s: e.s }));
shot("bullets", 975, 1130, (f) => {
  const cam = camKeys([
    { f: 975, pos: [-125.0, 0.95, -16.6], look: [-125.4, 0.3, -20.6], fov: 40 },
    { f: 1018, pos: [-124.6, 1.6, -15.4], look: [-125.2, 0.6, -21.4], fov: 40, ease: (t) => smooth(t) },
    { f: 1080, pos: [-122.0, 7.0, -12.5], look: [-134, 0.6, -40], fov: 42, ease: easeInOut, path: [[-123.4, 4.0, -13.0]] },
    { f: 1130, pos: [-121.8, 7.6, -11.8], look: [-134, 0.6, -40.5], fov: 42, ease: (t) => t },
  ], f);
  CAMNOW = cam;
  const L = LP.golden;
  const actors = [
    person("solA", SOLDIER_A, [-127.3, -22.0], f, 23, -2.6, { mode: "sit", expr: "tired", armL: "knee", armR: "knee" }),
    person("solB", SOLDIER_B, [-123.8, -21.9], f, 25, -2.6, { mode: "sit", expr: "dazed", armL: "knee", armR: "knee", tilt: q(4 * Math.sin(f * 0.1), 1) }),
    person("major", MAJOR, [-120.9, -21.7], f, 21, -2.6, { expr: f >= 1060 ? "shock" : "tired", armL: "hang", armR: f >= 1060 ? "temple" : "hang" }),
  ];
  const fx = [{ id: "stars", kind: "stars", pos: [-123.8, 1.55, -21.8], size: 0.75, t: q((f * 0.04) % 1, 0.0625) }];
  const flash = f < 981 ? [0.88, 0.7, 0.45, 0.25, 0.1, 0.03][f - 975] : 0;
  return { cam, L, actors, herd: damHerd(f), herdTilt: 0.25 * smooth(lin(1040, 1090, f)), fx, flash, world: { casings: lerp(0.55, 1, smoother(lin(975, 1012, f))), guns: [{ pos: [PILE[0] + 1.6, -0.72, PILE[1] + 0.3], yaw: 0.4, pitch: 0.12, roll: 0.2, legs: false }] }, kicks: [], dof: { focus: dist(cam.pos, f < 1030 ? [-125.4, 0.4, -20.6] : [-130, 0, -32]), cInf: lerp(10, 0, smooth(lin(1030, 1070, f))) }, shadow: { c: lerp3([-125, 0, -21], [-132, 0, -34], smooth(lin(1030, 1090, f))), r: lerp(7, 26, smooth(lin(1030, 1090, f))) } };
});

// 11 MAJOR: "the birds faced machine guns..."
shot("major", 1130, 1194, (f) => {
  const cam = camKeys([
    { f: 1130, pos: [-120.55, 1.72, -18.1], look: [-120.9, 1.62, -21.7], fov: 34 },
    { f: 1194, pos: [-120.6, 1.7, -18.9], look: [-120.9, 1.62, -21.7], fov: 32, ease: (t) => t },
  ], f);
  const L = LP.golden;
  const ex = talk(f, 1133, 1192, 3) || "stern";
  const actors = [person("major", MAJOR, [-120.9, -21.7], f, 21, -2.6, { expr: ex, armL: "hip", armR: f >= 1166 ? "point" : "hang", facing: -1, look: f >= 1166 ? -0.6 : 0 })];
  const fx = [];
  if (f >= 1150) fx.push({ id: "sw", kind: "sweat", pos: [-120.62, 2.02, -21.55], size: 0.09 });
  return { cam, L, actors, herd: damHerd(f), herdTilt: 0, fx, world: { casings: 1, guns: [{ pos: [PILE[0] + 1.6, -0.72, PILE[1] + 0.3], yaw: 0.4, pitch: 0.12, roll: 0.2, legs: false }] }, kicks: [], dof: { focus: dist(cam.pos, [-120.9, 1.6, -21.7]), cInf: 12 }, shadow: { c: [-121, 0, -22], r: 8 } };
});

// 12 TANK: an emu in a steel helmet charges the lens; bullets ping off; it stops dead on "tanks"
const TK_EMU = block(10, 80, 14, 10);
shot("tank", 1194, 1248, (f) => {
  const stop = 1214, zE = f < stop ? lerp(-44, -28.6, easeIn(lin(1194, stop, f)) * 0.35 + lin(1194, stop, f) * 0.65) : -28.6 + 0.12 * (1 - Math.exp(-(f - stop) / 3));
  const cam = camKeys([
    { f: 1194, pos: [-108.6, 0.62, -24.6], look: [-108.6, 1.55, -40], fov: 42 },
    { f: stop, pos: [-108.6, 0.6, -24.9], look: [-108.6, 1.45, -36], fov: 40, ease: (t) => t },
    { f: 1248, pos: [-108.6, 0.58, -25.3], look: [-108.6, 1.4, -34], fov: 38, ease: easeOut },
  ], f);
  CAMNOW = cam;
  const L = LP.golden, running = f < stop + 2;
  const actors = [{ id: "tank", kind: "emuF", pos: [-108.6, zE], opts: { mode: running ? "run" : "stand", phase: q(((f - 1194) * 0.09) % 1, 1 / 16), expr: f >= stop ? "angry" : "angry", blink: f >= 1232 && f < 1236 ? 1 : 0, seed: 81, light: -2.6, helmet: true, bob: running ? 0 : q(-14 * Math.exp(-(f - stop) / 4) * Math.cos((f - stop) * 0.9), 1), tilt: q(running ? 3 * Math.sin(f * 0.6) : 0, 1) } }];
  const herd = TK_EMU.map((e, i) => ({ x: -108.6 + e.dx * 1.4, z: -54 + e.dz + (f - 1194) * 0.22, dx: e.dx > 0 ? -1 : 1, dz: 0, fr: "run" + frIdx(e.ph + f * 0.1), s: e.s }));
  const fx = [];
  for (const [k, fi] of [1199, 1204, 1209].entries()) if (ext(f, fi, fi + 6)) fx.push({ id: "ping" + k, kind: "burst", pos: pullTo([-108.6 + (k - 1) * 0.12, 2.15, zE], 0.4), size: 0.5, t: q((f - fi + 1) / 6, 0.17), col: "#ffe27a" });
  puff(fx, "stopd", f, stop, [-108.6, 0.35, zE - 0.2], 3.0, 26, 0.85);
  for (let k = 0; k < 4; k++) { const age = (((f - 1194 - k * 5) % 20) + 20) % 20; if (f < stop) fx.push({ id: "kd" + k, kind: "puff", pos: [-108.6 + (k % 2 ? 0.4 : -0.4), 0.3, zE - 0.6 - age * 0.15], size: 1.2 + age * 0.06, t: q(age / 20, 0.05), alpha: 0.7 }); }
  return { cam, L, actors, herd, herdTilt: 0, fx, world: {}, kicks: [{ f: 1199, a: 0.004 }, { f: 1204, a: 0.004 }, { f: 1209, a: 0.004 }, { f: stop, a: 0.03 }], dof: { focus: dist(cam.pos, [-108.6, 1.6, zE]), cInf: 9 }, shadow: { c: [-108.6, 0, -32], r: 12 } };
});

// 13 HOME: golden; the truck drives off into the sunset, white flag flapping
const ROADSIDE = block(9, 90, 30, 4);
shot("home", 1248, 1290, (f) => {
  const tx = -58 - 6.5 * (f - 1248) / 30;
  const T = { pos: [tx, 24.2], yaw: Math.PI, wheel: -(tx + 58) / 0.55, bounce: 0.04 * Math.abs(Math.sin(f * 0.7)), pitch: 0.015 * Math.sin(f * 0.6), roll: 0 };
  const cam = camKeys([
    { f: 1248, pos: [-50.5, 2.2, 26.4], look: [-75, 2.0, 23.4], fov: 40 },
    { f: 1290, pos: [-51.0, 2.4, 26.4], look: [-75, 2.1, 23.4], fov: 38, ease: (t) => t },
  ], f);
  const L = LP.golden;
  const gp = truckLocal(T, -2.0, 1.06, -0.3), gp2 = truckLocal(T, -1.1, 1.06, 0.45);
  const actors = [
    { ...person("solA", SOLDIER_A, [gp[0], gp[2]], f, 23, -2.6, { expr: "tired", armR: "flag", wave: q((f * 0.09) % 1, 0.125) }), y: gp[1] },
    { ...person("solB", SOLDIER_B, [gp2[0], gp2[2]], f, 25, -2.6, { expr: "tired", armL: "hang", armR: "hang", tilt: q(-6 + 2 * Math.sin(f * 0.2), 1) }), y: gp2[1] },
  ];
  const herd = ROADSIDE.map((e, i) => ({ x: -66 + e.dx, z: i % 2 ? 29 + e.dz * 0.5 : 19 - e.dz * 0.5, dx: -1, dz: 0, fr: i % 3 === 0 ? "peck" + (Math.floor(f / 5 + i) % 4) : "stand", s: e.s }));
  const fx = [];
  for (let k = 0; k < 5; k++) { const age = (((f - 1248 - k * 8) % 40) + 40) % 40; fx.push({ id: "dd" + k, kind: "puff", pos: [tx + 3 + age * 0.12, 0.5 + age * 0.012, 24.2], size: 1.6 + age * 0.05, t: q(age / 40, 0.05), alpha: 0.7 }); }
  return { cam, L, actors, herd, herdTilt: 0, fx, world: { truck: T, guns: [{ mount: "truck", pos: [-1.45, 1.06, 0], yaw: Math.PI, pitch: 0.3 }] }, kicks: [], dof: { focus: dist(cam.pos, [tx, 1.5, 24]), cInf: 3 }, shadow: { c: [tx + 4, 0, 24], r: 16 } };
});

// 14 STAYED: the emu wears the major's cap, chewing; blink and tilt on "stayed"
shot("stayed", 1290, TOTAL, (f) => {
  const cam = camKeys([
    { f: 1290, pos: [6.6, 1.96, 7.9], look: [5.9, 1.64, 3.0], fov: 37 },
    { f: TOTAL, pos: [6.4, 1.92, 7.0], look: [5.9, 1.68, 3.0], fov: 33, ease: (t) => smooth(t) },
  ], f);
  const L = LP.golden;
  const tl = f >= 1310 ? 9 * smoother(lin(1310, 1318, f)) : 0;
  const actors = [{ id: "emu", kind: "emuF", pos: E, opts: { expr: "smug", blink: f >= 1312 && f < 1316 ? 1 : 0, seed: 41, light: -2.7, cap: true, wheat: true, chew: f < 1308 ? q(0.5 + 0.5 * Math.sin(f * 0.9), 0.5) : 0, tilt: q(tl + idle(f, 4).head * 0.5, 1), sway: q(4 + 2 * Math.sin(f * 0.05), 1) } }];
  const herd = block(14, 95, 16, 10).map((e, i) => ({ x: 6 + e.dx, z: -6 + e.dz, dx: i % 2 ? 1 : -1, dz: 0, fr: i % 3 ? "peck" + (Math.floor(f / 4 + i) % 4) : "stand", s: e.s }));
  const eaten = [[E[0], E[1], 6], [6, -6, 9], [-2, -4, 6], [13, -3, 6]];
  const fx = [];
  if (ext(f, 1312, 1322)) fx.push({ id: "ting", kind: "burst", pos: [E[0] + 0.22, 1.86, E[1] + 0.6], size: 0.2, t: q((f - 1311) / 10, 0.1), col: "#ffffff" });
  return { cam, L, actors, herd, herdTilt: 0, fx, world: { eaten }, kicks: [{ f: 1312, a: 0.006 }], dof: { focus: dist(cam.pos, [E[0], 1.6, E[1]]), cInf: 11 }, shadow: { c: [5, 0, 1], r: 12 } };
});

export const SHOTLIST = SHOTS.map((s) => ({ id: s.id, a: s.a, b: s.b }));
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f < s.b) || SHOTS[SHOTS.length - 1];

export const frameState = (f) => {
  CAMNOW = null;
  const s = shotAt(f), r = s.fn(f);
  const cam = { ...r.cam, pos: [...r.cam.pos], look: [...r.cam.look] };
  const [kx, ky] = kick(f, r.kicks || []);
  if (kx || ky) {
    const d = dist(cam.pos, cam.look), R = camRight(cam), U = camUp(cam);
    cam.look = add3(cam.look, [R[0] * kx * d + U[0] * ky * d, R[1] * kx * d + U[1] * ky * d, R[2] * kx * d + U[2] * ky * d]);
  }
  const world = { eaten: [], guns: [], truck: null, casings: 0, ...(r.world || {}) };
  return { shot: s.id, cam, light: r.L, actors: r.actors || [], herd: r.herd || [], herdTilt: r.herdTilt ?? 0, fx: r.fx || [], world, flash: r.flash || 0, vign: r.vign ?? 0.18, inkK: r.inkK ?? 1, dof: r.dof, shadow: r.shadow };
};
