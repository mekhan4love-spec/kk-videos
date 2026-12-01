
// ===================== cast for "The Man Who Moved a Mountain" (appended to toonbase.js) =====================
// Rural Bihar 1960-82: dhoti + kurta/vest, gamchha pagri, saris with a head pallu, bare feet, beards that grey.
// Same Pen / bean-head construction as the base; new: lower garments, pagri/pallu, beard, arm-pose library, a
// two-handed sledgehammer in side view, water pot. Design space 600 x 1000 per body, soles at y = 975.

FACE.sad = { eye: ["lid", "lid"], brow: [-4, 4], mouth: "frown" };
FACE.stubborn = { eye: ["lid", "lid"], brow: [6, -2], mouth: "dash" };
FACE.strain = { eye: ["squeeze", "squeeze"], brow: [5, -2], mouth: "teeth" };
FACE.soft = { eye: ["happy", "happy"], brow: [-3, 3], mouth: "smile" };
FACE.squint = { eye: ["slit", "slit"], brow: [3, -1], mouth: "dash" };
FACE.mock = { eye: ["happy", "happy"], brow: [-3, -3], mouth: "smileWide" };
FACE.worried = { eye: ["small", "small"], brow: [-4, 3], mouth: "wave" };
FACE.calm = { eye: ["lid", "lid"], brow: [-1, 1], mouth: "smile" };

const GAM_W = "#f4ead8";
/** red gamchha band with two thin cream stripes (check cloth) */
const checkBand = (p, a, b, w, col) => {
  p.band([a, b], col, w, 0.9 * w / 7);
  const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l;
  for (const s of [-0.22, 0.22]) p.stroke([[a[0] + nx * w * s, a[1] + ny * w * s], [b[0] + nx * w * s, b[1] + ny * w * s]], w * 0.09, GAM_W);
};

/** pagri: wrapped cloth on the crown, two wrap lines, small knot tail on one side */
const pagriOn = (p, o, hp, H, cx, hc, light, side, facing) => {
  const HH = 2 * H.b, u = (2 * H.a) / 100, crown = hc - H.b, cut = crown + 0.36 * HH, ow = 0.85 * 5 * u;
  const keep = (x, y) => y < cut;
  const n = hp.length, startIdx = Math.max(0, hp.findIndex(([x, y], i) => keep(x, y) && !keep(hp[(i + n - 1) % n][0], hp[(i + n - 1) % n][1])));
  const arc = [...hp.slice(startIdx), ...hp.slice(0, startIdx)].filter(([x, y]) => keep(x, y)).map(([x, y]) => [cx + (x - cx) * 1.1, hc + (y - hc) * 1.1 - 6 * u]);
  if (arc.length < 3) return;
  const [x0, y0] = arc[arc.length - 1], [x1, y1] = arc[0];
  for (let i = 1; i < 8; i++) arc.push([x0 + ((x1 - x0) * i) / 8, y0 + ((y1 - y0) * i) / 8 + 3 * u * Math.sin((i / 8) * Math.PI)]);
  const col = o.pagri;
  p.shadedFill(arc, col, mul(col, SH_FELT), light, H.a, 0.35);
  // wrap folds
  for (const k of [0.32, 0.62]) {
    const y = crown + k * 0.36 * HH * 1.05 - 6 * u, w = H.a * (0.8 + 0.25 * k);
    p.arc(cx + (side ? 4 * u : 0), y + 10 * u, w, 12 * u, 195, 345, 2.4 * u, shade(col, 0.62));
    p.arc(cx + (side ? 4 * u : 0), y + 7 * u, w * 0.95, 11 * u, 200, 340, 1.4 * u, GAM_W);
  }
  p.poly(arc, null, ow);
  // knot + tail
  const s = side ? -1 : (facing || 1) * -1;
  const kx = cx + s * H.a * 0.98, ky = cut - 14 * u;
  p.ell(kx, ky, 10 * u, 8 * u, shade(col, 0.9), ow * 0.8);
  p.poly([[kx + s * 4 * u, ky + 4 * u], [kx + s * 22 * u, ky + 30 * u], [kx + s * 8 * u, ky + 34 * u]], shade(col, 0.85), ow * 0.7);
};

/** pallu: the sari end over the head (drawn behind the head) + its border over the crown (drawn after the head) */
const palluBehind = (p, o, H, cx, hc, light, thick, ow, side) => {
  const bb = side ? blobPts(cx - 14 * (H.a / 50), hc + 0.06 * 2 * H.b, { ...H, a: H.a * 1.1, b: H.b * 1.16, asym: 0, egg: 0.2, seed: H.seed + 3 })
    : blobPts(cx, hc + 0.1 * 2 * H.b, { ...H, a: H.a * 1.18, b: H.b * 1.26, asym: 0, egg: 0.25, seed: H.seed + 3 });
  p.shadedFill(bb, o.sari, mul(o.sari, SH_CLOTH), light, H.a * 1.2);
  p.inkRing(bb, ow * 0.85, thick);
};
const palluFront = (p, o, hp, H, cx, hc, light, side) => {
  const HH = 2 * H.b, u = (2 * H.a) / 100, crown = hc - H.b, ow = 0.85 * 5 * u;
  // hair parting under the cloth
  p.clip(hp, () => {
    p.ell(cx + (side ? 8 * u : 0), crown + 0.1 * HH, H.a * 0.9, 0.2 * HH, o.hairCol || "#241a18", 0);
    if (!side) p.stroke([[cx, crown + 0.04 * HH], [cx, crown + 0.2 * HH]], 3.2 * u, "#d0302c");
  });
  const cut = crown + 0.14 * HH;
  const keep = (x, y) => y < cut;
  const n = hp.length, startIdx = Math.max(0, hp.findIndex(([x, y], i) => keep(x, y) && !keep(hp[(i + n - 1) % n][0], hp[(i + n - 1) % n][1])));
  const arc = [...hp.slice(startIdx), ...hp.slice(0, startIdx)].filter(([x, y]) => keep(x, y)).map(([x, y]) => [cx + (x - cx) * 1.12, hc + (y - hc) * 1.12]);
  if (arc.length > 2) {
    p.shadedFill(arc, o.sari, mul(o.sari, SH_CLOTH), light, H.a);
    p.poly(arc, null, ow);
    p.arc(cx + (side ? 6 * u : 0), cut + 2 * u, H.a * 1.0, 9 * u, 190, 350, 5 * u, o.border);
  }
  if (!side) p.dot(cx, hc - 0.36 * H.b, 3.2 * u, "#d0302c"); // bindi
};

/** beard on the lower jaw (below the mouth line), mouth + moustache are drawn over it */
const beardOn = (p, o, hp, H, cx, hc, side, facing) => {
  if (!o.beard) return;
  const u = (2 * H.a) / 100, k = o.beardSize ?? 1;
  p.clip(hp, () => {
    if (side) {
      p.ell(cx + 0.18 * H.a, hc + (0.92 - 0.06 * k) * H.b, 0.86 * H.a, (0.38 + 0.08 * k) * H.b, o.beard, 0);
      p.ell(cx - 0.42 * H.a, hc + 0.3 * H.b, 0.16 * H.a, 0.34 * H.b, o.beard, 0); // sideburn
    } else {
      p.ell(cx + 5 * u * facing, hc + (0.95 - 0.05 * k) * H.b, 0.9 * H.a, (0.4 + 0.1 * k) * H.b, o.beard, 0);
      for (const s of [-1, 1]) p.ell(cx + s * 0.86 * H.a, hc + 0.3 * H.b, 0.16 * H.a, 0.4 * H.b, o.beard, 0); // sideburns
    }
  });
  if (k > 1.2) { // full beard hangs below the jaw
    const by = hc + H.b * 0.88, bx = cx + (side ? 0.3 * H.a : 5 * u * facing), w = side ? 0.5 * H.a : 0.62 * H.a;
    p.ell(bx, by + 4 * u, w * 0.8, 30 * u * (k - 1) + 10 * u, o.beard, 2.6 * u, 0, 180);
  }
};

const potDraw = (p, x, y, r, col = "#b4532f") => { // round clay matka sitting on (x, y) bottom-centre
  p.ell(x, y - r, r, r * 0.92, col, 0.13 * r);
  p.ell(x, y - r * 1.92, r * 0.42, r * 0.16, shade(col, 0.8), 0.1 * r);
  p.arc(x, y - r * 0.95, r * 0.9, r * 0.35, 20, 160, 0.08 * r, shade(col, 0.7));
};

/** sledgehammer: handle from the grip g along angle ang (deg, canvas), head across the far end */
const hammerDraw = (p, g, ang, L, u) => {
  const a = rad(ang), e = [g[0] + Math.cos(a) * L, g[1] + Math.sin(a) * L], b = [g[0] - Math.cos(a) * 14 * u, g[1] - Math.sin(a) * 14 * u];
  p.band([b, e], "#8a5a34", 6 * u, 1.6 * u, "round");
  const hw = 26 * u, hh = 15 * u, c = Math.cos(a), s = Math.sin(a);
  const R = (dx, dy) => [e[0] + dx * c - dy * s, e[1] + dx * s + dy * c];
  p.poly([R(-hh, -hw), R(hh, -hw), R(hh * 0.85, hw), R(-hh * 0.85, hw)], "#6f767e", 2.6 * u);
  p.stroke([R(-hh * 0.6, -hw * 0.7), R(-hh * 0.6, hw * 0.6)], 2.2 * u, "#9aa2aa");
  return e;
};

// ---------------- front view ----------------
export const bodyFrontX = (p, o, opts) => {
  const { expr = "neutral", look = 0, blink = false, light = DEF_LIGHT, facing = 0, seed = 1, mode = "stand",
    tilt = 0, headTilt = 0, armL = "hang", armR = "hang", hammer = null, swirl = -1, bob = 0, pot = false } = opts;
  const Bd = BUILD[o.build ?? "adult"], skin = o.skin ?? SKIN, lid = lidOf(blink);
  const H = headBlob(seed, Bd.a, facing), W = 2 * H.a, HH = 2 * H.b, u = W / 100;
  const sole = 975;
  const torsoBot = mode === "sit" ? sole - 0.22 * HH : sole - Bd.legs * HH + bob;
  const chin = torsoBot - Bd.torso * HH, hc = chin - H.b, crown = hc - H.b, hipY = torsoBot - 0.12 * HH;
  const thick = thickAngle(light), ow = 5 * u;
  const skinLeg = mix(skin, INK, 0.1), cloth = o.dhoti || o.pants || o.sari;
  const foot = (x, y, side) => { p.ell(x + side * 5 * u, y - 3 * u, 11 * u, 5 * u, o.barefoot ? skin : o.boots || INK, 2.4 * u); };
  p.rot = null;
  // ---- legs / lower garment ----
  if (mode === "sit") {
    for (const side of [-1, 1]) {
      const h = [300 + side * 15 * u, hipY], k = [300 + side * 46 * u, hipY + 0.12 * HH], f = [300 + side * 20 * u, sole - 8 * u];
      p.line([h, k], cloth, 13 * u);
      p.stroke([k, f], 6 * u, o.stockings || skinLeg);
      foot(f[0], f[1] + 4 * u, -side);
    }
    if (o.dhoti) p.ell(300, hipY + 0.03 * HH, 40 * u, 16 * u, o.dhoti, ow * 0.8);
  } else if (o.sari && !o.dhoti) {
    for (const side of [-1, 1]) foot(300 + side * 14 * u, sole - 2 * u, side);
    const D = { a: 0.5 * W * 0.92, b: 0.5 * ((sole - 0.06 * HH) - (chin + 0.2 * HH)), nTop: 2.0, nBot: 3.2, egg: 0.32, asym: 0.02 * facing, rot: 0, noise: 0.006, seed: seed + 9 };
    const dp = blobPts(300, sole - 0.06 * HH - D.b, D);
    p.gradFill(dp, o.sari, mul(o.sari, SH_CLOTH), light);
    p.clip(dp, () => p.band([[150, sole - 0.12 * HH], [450, sole - 0.12 * HH]], o.border, 0.07 * HH, 1.2 * u));
    p.inkRing(dp, ow, thick);
    // pleats
    for (const dx of [-6, 0, 6]) p.stroke([[300 + dx * u, hipY + 0.2 * HH], [300 + dx * 1.6 * u, sole - 0.12 * HH]], 1.6 * u, mul(o.sari, [0.7, 0.7, 0.75]));
  } else if (o.pants) {
    for (const side of [-1, 1]) {
      const fx = 300 + side * 19 * u, fy = sole - 6 * u;
      p.line([[300 + side * 14 * u, hipY - 0.02 * HH], [fx, fy - 4 * u]], side < 0 ? mul(o.pants, [0.85, 0.85, 0.9]) : o.pants, 15 * u);
      if (o.puttee) p.band([[fx, fy - 0.2 * HH], [fx, fy - 6 * u]], o.puttee, 15 * u, 1.2 * u);
      foot(fx, fy + 3 * u, side);
    }
    p.poly([[300 - 30 * u, hipY - 0.08 * HH], [300 + 30 * u, hipY - 0.08 * HH], [300 + 26 * u, hipY + 0.1 * HH], [300 - 26 * u, hipY + 0.1 * HH]], o.pants, ow * 0.7);
  } else {
    const hem = hipY + (o.shorts ? 0.3 : 0.7) * (sole - hipY);
    for (const side of [-1, 1]) {
      const fx = 300 + side * 20 * u, fy = sole - 4 * u;
      p.stroke([[300 + side * 15 * u, hem - 10 * u], [fx, fy]], o.stockings ? 7 * u : 5.6 * u, o.stockings || skinLeg);
      foot(fx, fy + 3 * u, side);
    }
    const lowCol = o.dhoti || o.shorts;
    if (lowCol) {
      const pts = [[300 - 34 * u, hipY - 0.05 * HH], [300 + 34 * u, hipY - 0.05 * HH], [300 + 44 * u, hem], [300 + 10 * u, hem + 6 * u], [300, hem - 14 * u], [300 - 10 * u, hem + 6 * u], [300 - 44 * u, hem]];
      p.gradFill(pts, lowCol, mul(lowCol, SH_CLOTH), light);
      p.poly(pts, null, ow * 0.85);
      p.stroke([[300 + 4 * u, hipY + 0.05 * HH], [300 + 2 * u, hem - 16 * u]], 1.8 * u, mul(lowCol, [0.7, 0.7, 0.75]));
      if (o.dhoti) p.stroke([[300 - 22 * u, hipY + 0.2 * HH], [300 - 28 * u, hem - 4 * u]], 1.4 * u, mul(lowCol, [0.75, 0.75, 0.8]));
    }
  }
  // ---- upper body ----
  p.rot = tilt ? [rad(tilt), 300, hipY] : null;
  const long = o.kurta ? 0.22 * HH : 0;
  const T = { a: ((Bd.tw / 2) * W) / 1.06, b: 0.5 * (torsoBot + long - (chin - 0.25 * HH)), nTop: 2.2, nBot: 2.6, egg: 0.12, asym: 0.04 * facing, rot: 0, noise: 0.006, seed: seed + 7 };
  const tcx = 300 + 3 * u * facing, tcy = torsoBot + long - T.b, tp = blobPts(tcx, tcy, T);
  const sh = (side) => [tcx + side * 0.85 * T.a, chin + 0.12 * HH];
  const pose = (name, side) => {
    const S = sh(side), X = (k) => tcx + side * k;
    switch (name) {
      case "hip": return { pts: [S, [X(1.25 * T.a + 12 * u), S[1] + 0.34 * HH], [X(0.92 * T.a), torsoBot - 0.28 * HH]], front: true };
      case "belly": return { pts: [S, [X(1.12 * T.a + 6 * u), S[1] + 0.42 * HH], [X(0.22 * T.a), torsoBot - 0.36 * HH]], front: true };
      case "point": return { pts: [S, [X(1.15 * T.a + 24 * u), S[1] - 0.04 * HH], [X(1.15 * T.a + 56 * u), S[1] - 0.16 * HH]], front: false, finger: true };
      case "temple": return { pts: [S, [X(1.3 * T.a + 16 * u), S[1] + 0.02 * HH], [300 + side * (H.a + 2 * u), hc - 0.08 * HH]], front: true, finger: true };
      case "up": return { pts: [S, [X(1.1 * T.a + 12 * u), S[1] - 0.3 * HH], [X(1.02 * T.a + 18 * u), S[1] - 0.76 * HH]], front: false };
      case "pot": return { pts: [S, [X(1.3 * T.a + 18 * u), S[1] - 0.3 * HH], [300 + side * 0.34 * HH, crown - 0.3 * HH]], front: false, late: true };
      case "shoulder": return { pts: [S, [X(1.22 * T.a + 12 * u), S[1] + 0.34 * HH], [X(0.8 * T.a), S[1] + 0.02 * HH]], front: true };
      case "chin": return { pts: [S, [X(1.15 * T.a + 6 * u), S[1] + 0.36 * HH], [300 + side * 0.35 * H.a, chin + 0.02 * HH]], front: true };
      case "salute": return { pts: [S, [X(1.3 * T.a + 22 * u), S[1] - 0.06 * HH], [300 + side * 0.45 * H.a, hc - 0.34 * HH]], front: true, late: true, flat: true };
      case "flag": return { pts: [S, [X(1.05 * T.a + 10 * u), S[1] - 0.28 * HH], [X(0.98 * T.a + 14 * u), S[1] - 0.72 * HH]], front: false, flag: true };
      case "binoc": return { pts: [S, [X(1.1 * T.a + 6 * u), S[1] + 0.12 * HH], [300 + side * 0.2 * H.a, hc + 0.02 * HH]], front: true, late: true, binoc: true };
      case "carry": return { pts: [S, [X(1.12 * T.a + 8 * u), S[1] + 0.3 * HH], [X(0.55 * T.a), S[1] + 0.2 * HH]], front: true };
      case "lift": return { pts: [S, [X(1.15 * T.a + 12 * u), S[1] - 0.02 * HH], [X(0.6 * T.a), S[1] - 0.26 * HH]], front: true };
      case "wipe": return { pts: [S, [X(1.2 * T.a + 14 * u), S[1] + 0.06 * HH], [300 + side * 0.5 * H.a, hc - 0.32 * HH]], front: true, late: true };
      case "knee": return { pts: [S, [X(1.1 * T.a + 8 * u), S[1] + 0.34 * HH], [X(1.3 * T.a + 10 * u), torsoBot + 0.02 * HH]], front: false };
      default: { // hang
        const ex = tcx + side * (1.12 * T.a + 4 * u);
        return { pts: [S, [ex, S[1] + 0.48 * HH], [ex + side * 3 * u, chin + 1.04 * HH]], front: false };
      }
    }
  };
  const arms = [pose(armL, -1), pose(armR, 1)];
  const armCol = o.sleeve === false ? skin : mix(o.top, INK, 0.38);
  const drawArm = (a) => {
    p.stroke(curve(a.pts[0], a.pts[1], a.pts[2]), 5.2 * u, armCol);
    if (o.sleeve === false || o.short) p.stroke(curve(a.pts[0], a.pts[1], a.pts[2]).slice(4), 5.2 * u, skin);
    p.dot(a.pts[2][0], a.pts[2][1], 5.5 * u, INK);
    p.dot(a.pts[2][0], a.pts[2][1], 3.6 * u, skin);
    if (a.finger) { const [hx, hy] = a.pts[2], [ex, ey] = a.pts[1], d = Math.hypot(hx - ex, hy - ey) || 1; p.stroke([[hx, hy], [hx + ((hx - ex) / d) * 13 * u, hy + ((hy - ey) / d) * 13 * u]], 3 * u, INK); }
  };
  for (const a of arms) if (!a.front && !a.late) drawArm(a);
  p.gradFill(tp, o.top, mul(o.top, SH_CLOTH), light);
  p.clip(tp, () => {
    if (o.kurta) { p.stroke([[tcx + 2 * u * facing, chin + 0.04 * HH], [tcx + 2 * u * facing, chin + 0.38 * HH]], 1.8 * u, mul(o.top, [0.7, 0.7, 0.75])); for (let i = 0; i < 3; i++) p.dot(tcx + 2 * u * facing, chin + 0.12 * HH + i * 0.09 * HH, 1.8 * u, shade(o.top, 0.6)); }
    if (o.sari) { // blouse + pallu across the chest from the right hip over the left shoulder
      p.band([[tcx + 1.1 * T.a, torsoBot - 0.1 * HH], [tcx - 0.9 * T.a, chin - 0.02 * HH]], o.sari, 0.42 * HH, 1.6 * u);
      p.band([[tcx + 1.1 * T.a + 0.21 * HH * 0.6, torsoBot - 0.1 * HH + 0.21 * HH * 0.8], [tcx - 0.9 * T.a + 0.21 * HH * 0.6, chin - 0.02 * HH + 0.21 * HH * 0.8]], o.border, 0.05 * HH, 1 * u);
    }
    if (o.gamchha) checkBand(p, [tcx - 0.62 * T.a, chin - 0.04 * HH], [tcx - 0.42 * T.a, torsoBot + long - 0.04 * HH], 0.17 * HH, o.gamchha);
    if (o.vest) p.poly([[tcx - 0.34 * T.a, chin], [tcx + 0.34 * T.a, chin], [tcx + 0.3 * T.a, torsoBot - 0.05 * HH], [tcx - 0.3 * T.a, torsoBot - 0.05 * HH]], o.vest, 1.6 * u);
    if (o.coatTrim) { p.stroke([[tcx - 0.36 * T.a, chin], [tcx - 0.32 * T.a, torsoBot]], 3 * u, o.coatTrim); p.stroke([[tcx + 0.36 * T.a, chin], [tcx + 0.32 * T.a, torsoBot]], 3 * u, o.coatTrim); }
    if (o.buttons) for (let i = 0; i < 4; i++) p.dot(tcx + 0.42 * T.a, chin + 0.16 * HH + i * 0.13 * HH, 2.4 * u, o.buttons);
  });
  p.inkRing(tp, ow, thick);
  if (o.cravat) { p.ell(300, chin + 0.02 * HH, 16 * u, 9 * u, o.cravat, 1.8 * u); p.poly([[300 - 9 * u, chin + 0.04 * HH], [300 + 9 * u, chin + 0.04 * HH], [300 + 6 * u, chin + 0.26 * HH], [300, chin + 0.3 * HH], [300 - 6 * u, chin + 0.26 * HH]], o.cravat, 1.8 * u); }
  if (o.gamchha) p.poly([[tcx - 0.62 * T.a - 0.09 * HH, chin - 0.06 * HH], [tcx - 0.62 * T.a + 0.09 * HH, chin - 0.06 * HH], [tcx - 0.62 * T.a + 0.06 * HH, chin + 0.06 * HH], [tcx - 0.62 * T.a - 0.1 * HH, chin + 0.05 * HH]], o.gamchha, 1.4 * u);
  for (const a of arms) if (a.front) drawArm(a);
  // props in the right hand
  if (armR === "shoulder" && hammer === "shoulder") {
    const [hx, hy] = arms[1].pts[2];
    hammerDraw(p, [hx, hy], -78, 0.9 * HH, u);
    p.dot(hx, hy, 5.5 * u, INK); p.dot(hx, hy, 3.6 * u, skin);
  }
  // ---- head ----
  const Ah = tilt + headTilt, [cpx, cpy] = rotAbout([300, chin], rad(tilt), [300, hipY]);
  p.rot = Ah ? [rad(Ah), 300, chin, cpx - 300, cpy - chin] : null;
  if (o.sari) palluBehind(p, o, H, 300, hc, light, thick, ow, false);
  if (o.wig) wigBehind(p, o, H, 300, hc, light, thick, ow);
  const hp = blobPts(300, hc, H);
  p.shadedFill(hp, skin, mul(skin, SH_SKIN), light, H.a);
  p.inkRing(hp, ow, thick);
  if (o.hairWhite) p.clip(hp, () => { for (const s of [-1, 1]) p.ell(300 + s * 0.9 * H.a, hc - 0.1 * H.b, 0.22 * H.a, 0.4 * H.b, o.hairWhite, 0); });
  if (o.hair) { p.clip(hp, () => p.ell(300, crown + 0.1 * HH, H.a * 1.08, 0.3 * HH, o.hair, 0)); p.arc(300, crown + 0.1 * HH, H.a * 1.0, 0.3 * HH, 20, 160, 2 * u, mix(o.hair, INK, 0.5)); }
  beardOn(p, o, hp, H, 300, hc, false, facing);
  faceFront(p, 300, hc, W, expr, facing, look, lid, !!o.hat, skin, o.moustache, o.build === "stout");
  if (o.pagri) pagriOn(p, o, hp, H, 300, hc, light, false, facing);
  if (o.sari) palluFront(p, o, hp, H, 300, hc, light, false);
  if (o.wig) wigTop(p, o, hp, H, 300, hc, light, ow);
  if (o.hat) hatAus2(p, o, H, 300, hc, light, false, facing);
  if (pot) potDraw(p, 300 + 6 * u, crown + 0.06 * HH, 0.36 * HH);
  p.rot = tilt ? [rad(tilt), 300, hipY] : null;
  for (const a of arms) if (a.late) drawArm(a);
  if (arms.some((a) => a.binoc)) {
    for (const s of [-1, 1]) { p.ell(300 + s * 13 * u, hc - 2 * u, 9 * u, 11 * u, "#3a3630", 2.6 * u); p.ell(300 + s * 13 * u, hc + 2 * u, 6 * u, 6 * u, "#8fb6c8", 2 * u); }
    p.band([[300 - 6 * u, hc - 4 * u], [300 + 6 * u, hc - 4 * u]], "#3a3630", 4 * u, 1.2 * u);
  }
  for (const a of arms) if (a.flag) {
    const [hx, hy] = a.pts[2], top = [hx + 2 * u, hy - 0.95 * HH], w = opts.wave ?? 0;
    p.band([[hx - 1 * u, hy + 12 * u], top], "#8a6a44", 3.4 * u, 1.2 * u, "round");
    const fl = [];
    for (let i = 0; i <= 8; i++) fl.push([top[0] + i * 9 * u, top[1] + 4 * u + 5 * u * Math.sin(i * 0.9 + w * 6.28)]);
    for (let i = 8; i >= 0; i--) fl.push([top[0] + i * 9 * u, top[1] + 0.34 * HH + 5 * u * Math.sin(i * 0.9 + w * 6.28 + 0.6)]);
    p.poly(fl, "#fbfaf4", 2.6 * u);
  }
  // madman swirl next to the temple finger
  if (swirl >= 0 && armR === "temple") {
    const [hx, hy] = arms[1].pts[2], s = [];
    for (let t = 0; t < 26; t++) { const a = t * 0.55 + swirl * Math.PI * 2, r = (4 + t * 0.9) * u; s.push([hx + 22 * u + Math.cos(a) * r, hy - 30 * u + Math.sin(a) * r * 0.8]); }
    p.stroke(s, 2.6 * u, INK);
  }
  p.rot = null;
};

// ---------------- side view (facing screen-right) ----------------
/** modes: walk (planted feet, cycloid swing), stand, hammer (two-handed sledge: k 0 raised .. 1 struck), fallen */
export const bodySideX = (p, o, opts) => {
  const { phase = 0, expr = "neutral", mode = "walk", blink = false, k = 0, stride = 1, light = DEF_LIGHT, seed = 1, lean0 = 0, pot = false, look = 0.6 } = opts;
  const Bd = BUILD[o.build ?? "adult"], skin = o.skin ?? SKIN, two = Math.PI * 2, lid = lidOf(blink);
  const H = { ...headBlob(seed, Bd.a, 1), asym: 0.12, rot: rad(3 + 3 * (rnd(seed, 7) - 0.5)) };
  const W = 2 * H.a, HH = 2 * H.b, u = W / 100, sole = 975, ankY = sole - 4 * u;
  const thick = thickAngle(light), ow = 5 * u;
  const legLen = (Bd.legs + 0.12) * HH - 4 * u, l1 = legLen / 2, l2 = legLen / 2;
  const legs = [];
  let hipY = ankY - legLen * 0.995, lean = lean0, nearFwd = 0;
  if (mode === "walk") {
    const S = 370 * stride * 0.85, liftH = 26;
    const st = (ph) => {
      const c = (((phase + ph) % 1) + 1) % 1;
      if (c < 0.5) { const s = c / 0.5; return { x: S / 2 - S * s, h: 0, stance: true, s }; }
      const s = (c - 0.5) / 0.5;
      return { x: -S / 2 + S * s - (S / Math.PI) * Math.sin(2 * Math.PI * s), h: liftH * Math.sin(Math.PI * s), stance: false, s };
    };
    const nL = st(0), fL = st(0.5), stance = nL.stance ? nL : fL;
    const Leff = legLen * (1 - 0.03 * Math.sin(Math.PI * stance.s));
    hipY = ankY - Math.sqrt(Math.max(1, Leff * Leff - stance.x * stance.x));
    for (const [L, near] of [[fL, false], [nL, true]]) legs.push({ ank: [300 + L.x, ankY - L.h], pitch: L.stance ? 0 : rad(30 * Math.sin(Math.PI * L.s) * (1 - 1.6 * L.s)), near });
    lean += 3 + 2 * Math.cos(2 * two * phase);
    nearFwd = nL.x / (S / 2);
  } else if (mode === "hammer") {
    hipY = ankY - 0.9 * legLen;
    legs.push({ ank: [300 - 0.42 * legLen, ankY], pitch: 0, near: false }, { ank: [300 + 0.36 * legLen, ankY], pitch: 0, near: true });
    lean += -6 + 22 * k;
  } else {
    legs.push({ ank: [300 - 6 * u, ankY], pitch: 0, near: false }, { ank: [300 + 6 * u, ankY], pitch: 0, near: true });
  }
  const torsoBot = hipY + 0.12 * HH, chin = torsoBot - Bd.torso * HH, hc = chin - H.b, crown = hc - H.b, hip = [300, hipY];
  p.rot = null;
  const skinLeg = mix(skin, INK, 0.1), skinFar = mix(skin, INK, 0.3);
  const knees = legs.map((L) => ik(hip, L.ank, l1, l2));
  const footS = (L, near) => {
    const c = Math.cos(L.pitch), s = Math.sin(L.pitch);
    const a = [L.ank[0] - 3 * u * c, L.ank[1] - 3 * u * s], b = [L.ank[0] + 13 * u * c, L.ank[1] + 13 * u * s + 0.5 * u];
    p.stroke([a, b], 7.5 * u + 3, INK); p.stroke([a, b], 7.5 * u, o.boots ? o.boots : near ? skin : skinFar);
  };
  if (o.sari && !o.dhoti) {
    legs.forEach((L) => footS(L, L.near));
    const xs = legs.map((L) => L.ank[0]), front = Math.max(300 + 30 * u, Math.max(...xs) + 4 * u), back = Math.min(300 - 30 * u, Math.min(...xs) - 4 * u);
    const pts = [[300 - 26 * u, hipY - 0.12 * HH], [300 + 28 * u, hipY - 0.12 * HH], [front + 4 * u, ankY - 10 * u], [back - 4 * u, ankY - 10 * u]];
    p.gradFill(pts, o.sari, mul(o.sari, SH_CLOTH), light);
    p.clip(pts, () => p.band([[back - 20 * u, ankY - 18 * u], [front + 20 * u, ankY - 18 * u]], o.border, 0.06 * HH, 1 * u));
    p.poly(pts, null, ow * 0.85);
    p.stroke([[300 + 4 * u, hipY], [(front + back) / 2 + 6 * u, ankY - 14 * u]], 1.6 * u, mul(o.sari, [0.7, 0.7, 0.75]));
  } else {
    legs.forEach((L, i) => {
      const kn = knees[i], hp0 = [300 + (L.near ? 0 : -5 * u), hipY];
      p.stroke([kn, L.ank], 5.4 * u, L.near ? skinLeg : skinFar);
      if (o.dhoti) p.line([hp0, kn, lerp2(kn, L.ank, 0.18)], L.near ? o.dhoti : mul(o.dhoti, [0.8, 0.8, 0.86]), 13 * u);
      else if (o.pants) { p.line([hp0, kn, L.ank], L.near ? o.pants : mul(o.pants, [0.8, 0.8, 0.86]), 13 * u); } else p.stroke([hp0, kn], 5.8 * u, mix(o.pants || "#555", INK, 0.5));
      footS(L, L.near);
    });
    if (o.dhoti) p.poly([[300 + 6 * u, hipY - 0.04 * HH], [300 + 20 * u, hipY - 0.02 * HH], [300 + 16 * u, hipY + 0.42 * HH], [300 + 4 * u, hipY + 0.4 * HH]], mul(o.dhoti, [0.92, 0.92, 0.95]), 1.8 * u);
  }
  // ---- upper body ----
  p.rot = lean ? [rad(lean), 300, hipY] : null;
  const long = o.kurta ? 0.2 * HH : 0;
  const T = { a: 0.31 * W, b: 0.5 * (torsoBot + long - (chin - 0.25 * HH)), nTop: 2.2, nBot: 2.5, egg: 0.1, asym: 0.06, rot: 0, noise: 0.006, seed: seed + 7 };
  const tcx = 300 + 2 * u, tcy = torsoBot + long - T.b, tp = blobPts(tcx, tcy, T);
  const armCol = mix(o.top, INK, 0.38), farArm = mix(o.top, INK, 0.6);
  const S = [tcx + 0.05 * T.a, chin + 0.14 * HH], aLen = 0.95 * HH;
  const swingArm = (ang) => {
    const e = [S[0] + Math.sin(ang) * aLen * 0.5, S[1] + Math.cos(ang) * aLen * 0.5], a2 = ang + rad(16) * Math.sign(ang || 1);
    return [S, e, [e[0] + Math.sin(a2) * aLen * 0.5, e[1] + Math.cos(a2) * aLen * 0.5]];
  };
  const hand = (q, col) => { p.dot(q[0], q[1], 5.5 * u, INK); p.dot(q[0], q[1], 3.6 * u, col); };
  let near = null, far = null, grip = null, hAng = 0;
  if (mode === "hammer") {
    // grip arcs from above/behind the head (k 0) to in front of the chest (k 1); the handle swings with it
    const kk = clamp(k, 0, 1), a0 = rad(-120), a1 = rad(28), ga = a0 + (a1 - a0) * kk;
    const R0 = 0.62 * HH;
    grip = [S[0] + 0.12 * HH + Math.cos(ga) * R0, S[1] - 0.05 * HH + Math.sin(ga) * R0];
    hAng = -128 + 160 * kk;
    const el = (dx, dy) => [(S[0] + grip[0]) / 2 + dx * u, (S[1] + grip[1]) / 2 + dy * u];
    far = [S, el(-10, 14), [grip[0] - 4 * u, grip[1] + 6 * u]];
    near = [S, el(10, 16), grip];
  } else if (pot) {
    far = [S, [S[0] - 22 * u, S[1] - 0.32 * HH], [300 - 30 * u, crown - 0.08 * HH]];
    near = swingArm(rad(-25) * nearFwd);
  } else {
    near = swingArm(rad(-28) * nearFwd);
    far = mode === "walk" ? swingArm(rad(28) * nearFwd) : null;
  }
  if (far) { p.stroke(curve(far[0], far[1], far[2]), 5.2 * u, farArm); hand(far[2], skinFar); }
  if (mode === "hammer" && k < 0.5) hammerDraw(p, grip, hAng, 0.95 * HH, u); // raised: behind the body
  p.gradFill(tp, o.top, mul(o.top, SH_CLOTH), light);
  p.clip(tp, () => {
    if (o.sari) p.band([[tcx + 0.8 * T.a, torsoBot - 0.05 * HH], [tcx - 0.6 * T.a, chin - 0.05 * HH]], o.sari, 0.4 * HH, 1.4 * u);
    if (o.gamchha) checkBand(p, [tcx + 0.4 * T.a, chin - 0.04 * HH], [tcx + 0.55 * T.a, torsoBot + long - 0.06 * HH], 0.15 * HH, o.gamchha);
  });
  p.inkRing(tp, ow, thick);
  if (mode === "hammer" && k >= 0.5) hammerDraw(p, grip, hAng, 0.95 * HH, u);
  p.stroke(curve(near[0], near[1], near[2]), 5.2 * u, armCol); hand(near[2], skin);
  // ---- head ----
  const hx = 300 + 4 * u;
  if (o.sari) palluBehind(p, o, H, hx, hc, light, thick, ow, true);
  const hp = blobPts(hx, hc, H);
  p.shadedFill(hp, skin, mul(skin, SH_SKIN), light, H.a);
  p.inkRing(hp, ow, thick);
  if (o.hairWhite) p.clip(hp, () => p.ell(hx - 0.75 * H.a, hc - 0.05 * H.b, 0.3 * H.a, 0.45 * H.b, o.hairWhite, 0));
  if (o.hair) p.clip(hp, () => p.ell(hx - 10 * u, crown + 0.12 * HH, H.a * 1.1, 0.32 * HH, o.hair, 0));
  beardOn(p, o, hp, H, hx, hc, true, 1);
  faceSide(p, hx, hc, W, expr, lid, false, skin, o.moustache, false);
  if (o.pagri) pagriOn(p, o, hp, H, hx, hc, light, true, 1);
  if (o.hat) hatAus(p, o, H, hx, hc, light, true, 1);
  if (o.sari) palluFront(p, o, hp, H, hx, hc, light, true);
  if (pot) { potDraw(p, hx + 4 * u, crown + 0.05 * HH, 0.34 * HH); hand(far[2], skinFar); }
  p.rot = null;
  return { grip, hammerHead: mode === "hammer" ? [grip[0] + Math.cos(rad(hAng)) * 0.95 * HH, grip[1] + Math.sin(rad(hAng)) * 0.95 * HH] : null };
};

// ---------------- props / fx ----------------
/** clay pot shards on a 400 x 200 canvas */
export const fxShards = (p, seed = 1) => {
  const col = "#b4532f";
  const r = (k) => rnd(seed, k);
  for (let i = 0; i < 6; i++) {
    const x = 60 + i * 55 + r(i) * 20, y = 140 + r(i + 9) * 30, s = 22 + r(i + 3) * 20, a = r(i + 5) * 6;
    const pts = [[0, -s], [s * 0.9, -s * 0.2], [s * 0.4, s * 0.7], [-s * 0.7, s * 0.4]].map(([px, py]) => [x + px * Math.cos(a) - py * Math.sin(a), y + px * Math.sin(a) + py * Math.cos(a)]);
    p.poly(pts, i % 2 ? col : shade(col, 0.8), 6);
  }
  p.ell(200, 175, 150, 18, "rgba(80,140,200,0.55)", 0); // spilt water
};
export const fxPot = (p) => potDraw(p, 150, 280, 110);
export const fxHammerProp = (p) => hammerDraw(p, [60, 150], -8, 330, 3.2);
/** small debris chips flying from a hit, on a 400 x 400 canvas; t 0..1 */
export const fxChips = (p, t, seed = 1) => {
  for (let i = 0; i < 9; i++) {
    const a = rad(-170 + 160 * rnd(seed, i)), v = 120 + 160 * rnd(seed, i + 20), x = 200 + Math.cos(a) * v * t, y = 220 + Math.sin(a) * v * t + 300 * t * t, s = 9 + 9 * rnd(seed, i + 40);
    p.poly([[x - s, y], [x, y - s * 0.8], [x + s, y + s * 0.2], [x - s * 0.2, y + s]], i % 2 ? "#a58c72" : "#7d6957", 4);
  }
};
/** lantern glow dot for the clinic (soft) on 256 x 256 */
export const fxGlow = (p) => {
  const g = p.g, gr = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  gr.addColorStop(0, "rgba(255,240,190,1)"); gr.addColorStop(0.25, "rgba(255,200,110,0.8)"); gr.addColorStop(1, "rgba(255,160,60,0)");
  g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
};
/** flying bird (V stroke) on a 200 x 100 canvas, flap 0..1 */
export const fxBird = (p, flap) => {
  const y = 50 + 18 * Math.sin(flap * Math.PI * 2);
  p.stroke([[20, y], [70, 52], [100, 64], [130, 52], [180, y]], 9, "#2a2230");
};
/** smoke puff column (chulha) on a 300 x 600 canvas, t phase */
export const fxSmoke = (p, t) => {
  for (let i = 0; i < 5; i++) {
    const s = ((t + i / 5) % 1), y = 560 - s * 520, x = 150 + Math.sin(s * 5 + i) * 30 * s, r = 26 + 60 * s;
    p.ell(x, y, r, r * 0.85, `rgba(232,228,236,${(0.75 * (1 - s)).toFixed(3)})`, 0);
  }
};

// ===================== Emu War additions: Aussie headgear, emus, extra fx =====================
FACE.talk = { eye: ["lid", "lid"], brow: [2, -2], mouth: "O" };
FACE.talk2 = { eye: ["lid", "lid"], brow: [3, -1], mouth: "grin" };
FACE.proud = { eye: ["lid", "lid"], brow: [-2, -3], mouth: "smirk" };
FACE.tired = { eye: ["slit", "slit"], brow: [-4, 3], mouth: "wave" };

/** slouch hat (left brim pinned up + rising-sun badge), officer's peaked cap, farmer's akubra */
const hatAus = (p, o, H, cx, hc, light, side, facing) => {
  const a = H.a, HH = 2 * H.b, u = (2 * a) / 100, crown = hc - H.b, ow = 0.85 * 5 * u, kind = o.hat;
  if (kind === "slouch" || kind === "akubra") {
    const col = o.hatCol || (kind === "slouch" ? "#8b7752" : "#6b4a2e"), band = o.hatBand || (kind === "slouch" ? "#c9b27a" : "#33261c");
    const by = crown + 0.27 * HH, sx = side ? 0.12 * a : 0;
    const brimRx = side ? 1.35 * a : 1.48 * a, brimRy = side ? 0.055 * HH : 0.1 * HH;
    let brim = [];
    for (let i = 0; i <= 48; i++) { const t = (i / 48) * Math.PI * 2; brim.push([cx + sx + brimRx * Math.cos(t), by + brimRy * Math.sin(t)]); }
    const pin = kind === "slouch" && !side;
    if (pin) brim = brim.map(([x, y]) => (x > cx + 0.72 * a ? [cx + 0.72 * a + (x - cx - 0.72 * a) * 0.12, y] : [x, y]));
    p.shadedFill(brim, mul(col, [0.92, 0.92, 0.95]), mul(col, SH_FELT), light, brimRx, 0.3);
    p.poly(brim, null, ow);
    const w0 = 0.8 * a, w1 = 0.62 * a, ht = 0.5 * HH;
    const cr = [[cx + sx - w0, by], [cx + sx - w1 - 0.06 * a, by - 0.8 * ht], [cx + sx - 0.34 * a, by - ht], [cx + sx, by - 0.86 * ht], [cx + sx + 0.34 * a, by - ht], [cx + sx + w1 + 0.06 * a, by - 0.8 * ht], [cx + sx + w0, by]];
    p.shadedFill(cr, col, mul(col, SH_FELT), light, w0, 0.35);
    p.clip(cr, () => { p.band([[cx - 2 * a, by - 0.1 * HH], [cx + 2 * a, by - 0.1 * HH]], band, 0.16 * HH, 1 * u); p.stroke([[cx - 2 * a, by - 0.12 * HH], [cx + 2 * a, by - 0.12 * HH]], 1.4 * u, mul(band, [0.75, 0.75, 0.8])); });
    p.poly(cr, null, ow);
    p.stroke([[cx + sx, by - 0.86 * ht + 4 * u], [cx + sx - 2 * u, by - 0.55 * ht]], 1.6 * u, mul(col, [0.6, 0.6, 0.65]));
    if (kind === "slouch") {
      const fl = side ? [[cx - 0.35 * a, by + 2 * u], [cx + 0.45 * a, by + 2 * u], [cx + 0.42 * a, by - 0.42 * HH], [cx - 0.2 * a, by - 0.46 * HH]]
        : [[cx + 0.62 * a, by + 6 * u], [cx + 0.98 * a, by + 2 * u], [cx + 1.22 * a, by - 0.36 * HH], [cx + 1.02 * a, by - 0.5 * HH], [cx + 0.66 * a, by - 0.38 * HH]];
      p.gradFill(fl, mul(col, [1.06, 1.06, 1.04]), mul(col, SH_FELT), light);
      p.poly(fl, null, ow);
      const bx = side ? cx + 0.1 * a : cx + 0.95 * a, byy = by - 0.24 * HH;
      for (let i = 0; i < 7; i++) { const t = rad(-180 + i * 30); p.stroke([[bx, byy], [bx + Math.cos(t) * 13 * u, byy + Math.sin(t) * 13 * u]], 2.4 * u, "#e2b94a"); }
      p.ell(bx, byy, 7 * u, 6 * u, "#e2b94a", 1.6 * u, 180, 360);
    }
    return;
  }
  if (kind === "peaked") {
    const col = o.hatCol || "#9a845a", band = o.hatBand || "#8c2a26", by = crown + 0.3 * HH;
    if (!side) {
      const bandP = [[cx - 0.86 * a, by], [cx - 0.88 * a, by - 0.13 * HH], [cx + 0.88 * a, by - 0.13 * HH], [cx + 0.86 * a, by]];
      p.gradFill(bandP, band, mul(band, SH_CLOTH), light); p.poly(bandP, null, ow);
      const top = []; for (let i = 0; i <= 40; i++) { const t = Math.PI + (i / 40) * Math.PI; top.push([cx + 1.1 * a * Math.cos(t), by - 0.13 * HH + 0.2 * HH * Math.sin(t)]); }
      top.push([cx + 0.88 * a, by - 0.13 * HH], [cx - 0.88 * a, by - 0.13 * HH]);
      p.shadedFill(top, col, mul(col, SH_FELT), light, a, 0.35); p.poly(top, null, ow);
      p.ell(cx + 3 * u * facing, by, 0.82 * a, 0.11 * HH, "#2a211d", ow, 0, 180);
      p.ell(cx, by - 0.08 * HH, 8 * u, 7 * u, "#e2b94a", 2 * u);
    } else {
      const bandP = [[cx - 0.8 * a, by + 2 * u], [cx - 0.82 * a, by - 0.13 * HH], [cx + 0.78 * a, by - 0.13 * HH], [cx + 0.76 * a, by]];
      p.gradFill(bandP, band, mul(band, SH_CLOTH), light); p.poly(bandP, null, ow);
      const top = [[cx - 0.86 * a, by - 0.12 * HH], [cx - 0.9 * a, by - 0.28 * HH], [cx + 0.2 * a, by - 0.36 * HH], [cx + 1.0 * a, by - 0.26 * HH], [cx + 0.8 * a, by - 0.12 * HH]];
      p.shadedFill(top, col, mul(col, SH_FELT), light, a, 0.35); p.poly(top, null, ow);
      p.poly([[cx + 0.55 * a, by - 2 * u], [cx + 1.12 * a, by + 8 * u], [cx + 0.5 * a, by + 8 * u]], "#2a211d", ow);
      p.ell(cx + 0.55 * a, by - 0.07 * HH, 6 * u, 6 * u, "#e2b94a", 2 * u);
    }
  }
};

// ---------------- emus ----------------
const EMU = { body: "#74604c", bodyD: "#4e3f33", feath: "#3f3229", neck: "#8fa0b7", neckD: "#6d7d94", head: "#4a3d33", leg: "#868a7e", legF: "#64675e", beak: "#d9c79e", eyeW: "#fbf6ea" };
const ik2 = (a, b, l1, l2, bend) => {
  const dx = b[0] - a[0], dy = b[1] - a[1], d = Math.max(1, Math.min(l1 + l2 - 0.5, Math.hypot(dx, dy))), ang = Math.atan2(dy, dx);
  const t = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), aa = ang - bend * t;
  return [a[0] + Math.cos(aa) * l1, a[1] + Math.sin(aa) * l1];
};
/** shaggy feather body, clockwise on screen; rear (rearSign side) droops; ragged lower fringe */
const shagBody = (cx, cy, rx, ry, rot, rearSign = -1, n = 72) => {
  const pts = [];
  for (let i = 0; i < n; i++) {
    const t = (i / n) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t);
    let r = 1;
    if (s > 0.05) r += (i % 3 === 0 ? 0.09 : i % 3 === 1 ? 0.02 : 0.0) * Math.min(1, s * 1.6);
    let x = rx * c * r, y = ry * s * r * (s < 0 ? 0.88 : 1);
    if (c * rearSign > 0) { const k = c * rearSign; y += 0.3 * ry * k * Math.max(0, 0.35 + s); x *= 1 + 0.06 * k; }
    pts.push([cx + x * Math.cos(rot) - y * Math.sin(rot), cy + x * Math.sin(rot) + y * Math.cos(rot)]);
  }
  return pts;
};
const featherMarks = (p, cx, cy, rx, ry, seed) => {
  for (let i = 0; i < 26; i++) {
    const x = cx + (rnd(seed, i) - 0.5) * 1.6 * rx, y = cy + (rnd(seed, i + 40) - 0.35) * 1.3 * ry, l = 18 + 16 * rnd(seed, i + 80);
    p.stroke([[x, y], [x - l * 0.5, y + l * 0.5], [x - l * 0.75, y + l]], 3.2, i % 3 ? EMU.feath : mul(EMU.body, [1.18, 1.15, 1.1]));
  }
};
const emuEye = (p, x, y, r, expr, lid, look, headCol, side = 1) => {
  const shock = expr === "shock";
  const R = shock ? r * 1.25 : r;
  if (lid >= 1 || expr === "happy") { p.arc(x, y + (expr === "happy" ? 4 : 0), R * 0.9, R * 0.6, expr === "happy" ? 200 : 0, expr === "happy" ? 340 : 180, 3.6); return; }
  p.ell(x, y, R, R * 1.05, EMU.eyeW, 3.2);
  p.dot(x + look * R * 0.35, y + (shock ? 0 : 1.5), shock ? R * 0.22 : R * 0.42, INK);
  const lidK = expr === "smug" || expr === "chew" ? 0.5 : expr === "angry" ? 0.42 : expr === "tired" ? 0.62 : lid > 0 ? 0.6 : 0;
  if (lidK > 0) {
    const yl = y - R * 1.05 + 2 * R * 1.05 * lidK;
    p.clip(ellPts(x, y, R, R * 1.05), () => p.poly([[x - R - 2, y - R * 1.2], [x + R + 2, y - R * 1.2], [x + R + 2, yl], [x - R - 2, yl]], headCol, 0));
    p.stroke([[x - R * 0.95, yl], [x + R * 0.95, yl]], 3.4);
  }
  if (expr === "angry") p.stroke([[x - R * 1.1 * side, y - R * 1.5], [x + R * 0.9 * side, y - R * 0.95]], 6);
  if (expr === "smug") p.stroke([[x - R, y - R * 1.45], [x + R * 0.9, y - R * 1.6]], 4.6);
};
const helmetOn = (p, x, y, s, light, side = true) => {
  const col = "#6c7456";
  p.ell(x, y + 6 * s, 64 * s, 13 * s, mul(col, [0.85, 0.85, 0.88]), 4);
  const dome = ellPts(x, y + 4 * s, 42 * s, 36 * s, 180, 360);
  p.shadedFill(dome, col, mul(col, SH_FELT), light, 42 * s, 0.35); p.poly(dome, null, 4);
  p.stroke([[x - 30 * s, y + 8 * s], [x - 20 * s, y + 46 * s]], 2.4, "#4a3a2a");
  void side;
};
const capOn = (p, x, y, s, light, side = true) => {
  const col = "#9a845a", band = "#8c2a26";
  p.poly([[x - 36 * s, y + 6 * s], [x - 37 * s, y - 10 * s], [x + 34 * s, y - 10 * s], [x + 33 * s, y + 6 * s]], band, 3.6);
  const top = [[x - 40 * s, y - 9 * s], [x - 42 * s, y - 24 * s], [x + 6 * s, y - 31 * s], [x + 46 * s, y - 22 * s], [x + 36 * s, y - 9 * s]];
  p.shadedFill(top, col, mul(col, SH_FELT), light, 40 * s, 0.35); p.poly(top, null, 3.6);
  if (side) p.poly([[x + 22 * s, y + 4 * s], [x + 58 * s, y + 13 * s], [x + 20 * s, y + 12 * s]], "#2a211d", 3.6);
  else p.ell(x, y + 6 * s, 32 * s, 9 * s, "#2a211d", 3.6, 0, 180);
  p.dot(x + (side ? 18 : 0) * s, y - 2 * s, 5 * s, "#e2b94a");
};
const stalks = (p, x, y, t) => { for (let i = 0; i < 3; i++) { const a = rad(70 + i * 22 + 6 * Math.sin(t * 6 + i)); p.stroke([[x, y], [x + Math.cos(a) * 46, y + Math.sin(a) * 46]], 4, "#e8c45a"); p.ell(x + Math.cos(a) * 46, y + Math.sin(a) * 46, 5, 10, "#c9982f", 1.6, 0, 360, (a * 180) / Math.PI + 90); } };

/** side emu facing screen-right on the 600 x 1000 design (soles at 975).
 *  modes: stand, walk, run (phase 0..1), peck (k 0 up .. 1 beak at the ground), sit */
export const emuSideX = (p, opts) => {
  const { mode = "stand", phase = 0, k = 0, expr = "stare", blink = 0, look = 0.4, light = DEF_LIGHT, seed = 1, helmet = false, cap = false, chew = 0, wheat = false, neckUp = 0 } = opts;
  const lid = lidOf(blink), thick = thickAngle(light), ow = 10, sole = 975, ankY = sole - 10;
  const l1 = 175, l2 = 205;
  let feet, hipY, lean = 0;
  if (mode === "walk" || mode === "run") {
    const run = mode === "run", S = run ? 430 : 300, liftH = run ? 95 : 48;
    const st = (ph) => {
      const c = (((phase + ph) % 1) + 1) % 1;
      if (c < 0.5) { const s = c / 0.5; return { x: S / 2 - S * s, h: 0, stance: true, s }; }
      const s = (c - 0.5) / 0.5;
      return { x: -S / 2 + S * s - (S / Math.PI) * Math.sin(2 * Math.PI * s) * 0.6, h: liftH * Math.sin(Math.PI * s), stance: false, s };
    };
    const n = st(0), f = st(0.5), stance = n.stance ? n : f;
    feet = [{ x: 300 + f.x, h: f.h, near: false, sw: !f.stance, s: f.s }, { x: 300 + n.x, h: n.h, near: true, sw: !n.stance, s: n.s }];
    const L = (l1 + l2) * (run ? 0.84 : 0.9);
    hipY = ankY - Math.sqrt(Math.max(1, L * L - (stance.x * 0.6) ** 2)) + (run ? 18 * Math.sin(phase * Math.PI * 4) : 6 * Math.sin(phase * Math.PI * 4));
    lean = run ? -0.2 : -0.05;
  } else if (mode === "sit") {
    feet = []; hipY = sole - 120;
  } else {
    feet = [{ x: 270, h: 0, near: false }, { x: 325, h: 0, near: true }];
    hipY = ankY - (l1 + l2) * 0.9 + (mode === "peck" ? 30 * k : 0);
    lean = mode === "peck" ? 0.16 * k : 0;
  }
  const B = [285, hipY - 62], rx = 168, ry = 112;
  const hip = (near) => [B[0] + (near ? 30 : 12), hipY];
  // legs (far first, then near; body covers the tops)
  const legCol = (near) => (near ? EMU.leg : EMU.legF);
  const drawLeg = (ft) => {
    const h = hip(ft.near), an = [ft.x, ankY - ft.h], kn = ik2(h, an, l1, l2, -1);
    const th = lerp2(h, kn, 0.42);
    p.line([th, kn, an], legCol(ft.near), 15);
    p.ell(th[0] - 4, th[1] - 30, 32, 42, ft.near ? EMU.bodyD : mul(EMU.body, [0.75, 0.75, 0.8]), 0);
    const curl = ft.sw ? 0.9 * Math.sin(Math.PI * (ft.s || 0)) : 0;
    for (const [ang, len] of [[-8, 44], [10, 40], [-26, 34]]) {
      const a = rad(ang + 55 * curl);
      p.line([an, [an[0] + Math.cos(a) * len, an[1] + Math.sin(a) * len]], legCol(ft.near), 7);
    }
    p.line([an, [an[0] - 12, an[1] + 2]], legCol(ft.near), 7);
  };
  p.rot = null;
  feet.filter((f) => !f.near).forEach(drawLeg);
  // neck: base on the body front, head pose from mode
  let N0 = [B[0] + 110, B[1] - 40];
  let Hd, C;
  if (mode === "run") { Hd = [B[0] + 205, B[1] - 250 + 8 * Math.sin(phase * Math.PI * 4)]; C = [B[0] + 190, B[1] - 120]; }
  else if (mode === "sit") { Hd = [B[0] + 150, B[1] - 300]; C = [B[0] + 165, B[1] - 150]; }
  else {
    const up = [B[0] + 158, B[1] - 330 - 30 * neckUp], dn = [B[0] + 215, sole - 72 - B[1] + B[1]];
    const kk = mode === "peck" ? k : 0;
    Hd = [lerp2(up, dn, kk)[0], up[1] + (dn[1] - up[1]) * kk];
    C = [B[0] + 175 + 70 * kk, B[1] - 160 + 230 * kk];
    N0 = [B[0] + 110 + 40 * kk, B[1] - 40 + 40 * kk];
  }
  const neckPts = curve(N0, C, Hd, 14);
  p.line(neckPts, EMU.neck, 32);
  p.line(neckPts.slice(0, 7), EMU.body, 58);
  for (let i = 1; i < 6; i++) { const [x, y] = neckPts[i]; p.stroke([[x + 18, y - 6], [x + 30, y + 14]], 3, EMU.feath); }
  // body
  const rot = lean;
  const bp = shagBody(B[0], B[1], rx, ry, rot, -1);
  if (mode === "sit") { for (const s of [1, -1]) p.ell(B[0] + s * 70, sole - 18, 46, 16, EMU.legF, 5); }
  p.gradFill(bp, EMU.body, EMU.bodyD, light, 0.3);
  p.clip(bp, () => featherMarks(p, B[0], B[1], rx, ry, seed));
  p.inkRing(bp, ow, thick);
  feet.filter((f) => f.near).forEach(drawLeg);
  // head
  const hr = mode === "peck" ? rad(40 * k) : mode === "run" ? rad(8) : 0;
  p.rot = hr ? [hr, Hd[0], Hd[1]] : null;
  const hx = Hd[0], hy = Hd[1];
  for (let i = 0; i < 5; i++) p.stroke([[hx - 26 + i * 9, hy - 26], [hx - 32 + i * 9, hy - 46 - (i % 2) * 8]], 5, EMU.feath);
  const hp = ellPts(hx, hy, 42, 34, 0, 360, -6);
  p.shadedFill(hp, EMU.head, mul(EMU.head, [0.7, 0.7, 0.75]), light, 40);
  p.clip(hp, () => p.ell(hx + 14, hy + 8, 30, 22, EMU.neck, 0));
  p.poly(hp, null, 6);
  const open = expr === "shock" ? 1 : chew > 0 ? chew : 0;
  const bx = hx + 30, by = hy + 4;
  p.poly([[bx - 4, by - 13], [bx + 50, by + 6], [bx + 2, by + 9]], EMU.beak, 4.2);
  p.poly([[bx - 2, by + 6], [bx + 44, by + 12 + 16 * open], [bx - 2, by + 16 + 6 * open]], mul(EMU.beak, [0.86, 0.84, 0.8]), 4.2);
  p.dot(bx + 14, by - 2, 3, INK);
  if (wheat) stalks(p, bx + 30, by + 12 + 10 * open, chew);
  emuEye(p, hx + 10, hy - 6, 15, expr, lid, look, EMU.head);
  if (helmet) helmetOn(p, hx - 4, hy - 30, 1, light);
  if (cap) capOn(p, hx - 2, hy - 30, 0.95, light, true);
  p.rot = null;
};

/** front emu (facing the camera), for close-ups. modes: stand, run (phase) */
export const emuFrontX = (p, opts) => {
  const { mode = "stand", phase = 0, expr = "stare", blink = 0, look = 0, light = DEF_LIGHT, seed = 1, tilt = 0, sway = 0, helmet = false, cap = false, chew = 0, wheat = false, bob = 0 } = opts;
  const lid = lidOf(blink), thick = thickAngle(light), ow = 10, sole = 975;
  const run = mode === "run", lift = (s) => (run ? Math.max(0, Math.sin((phase + s) * Math.PI * 2)) * 110 : 0);
  const B = [300, 640 + bob + (run ? 14 * Math.sin(phase * Math.PI * 4) : 0)];
  p.rot = null;
  for (const s of [-1, 1]) {
    const hy = lift(s > 0 ? 0 : 0.5), top = [300 + s * 55, B[1] + 90], an = [300 + s * 62, sole - 14 - hy], kn = [300 + s * 82, (top[1] + an[1]) / 2 - hy * 0.1];
    p.line([top, kn], mul(EMU.body, [0.9, 0.9, 0.92]), 34);
    p.line([kn, an], s < 0 ? EMU.legF : EMU.leg, 16);
    for (const dx of [-16, 0, 16]) p.line([an, [an[0] + dx * 1.4, an[1] + 22]], s < 0 ? EMU.legF : EMU.leg, 8);
  }
  const hx = 300 + sway, hy = 285;
  const N0 = [300, B[1] - 90];
  const np = curve(N0, [300 + sway * 0.6, (N0[1] + hy) / 2], [hx, hy + 40], 12);
  p.line(np, EMU.neck, 40);
  const ty = N0[1] - 0.42 * (N0[1] - hy - 40), cone = [];
  for (let i = 0; i <= 16; i++) { const t = i / 16, w = 30 + 95 * t * t, y = ty + (N0[1] + 40 - ty) * t; cone.push([300 + sway * 0.6 * (1 - t) + w * (1 + (i % 2 ? 0.08 : 0)), y]); }
  for (let i = 16; i >= 0; i--) { const t = i / 16, w = 30 + 95 * t * t, y = ty + (N0[1] + 40 - ty) * t; cone.push([300 + sway * 0.6 * (1 - t) - w * (1 + (i % 2 ? 0.08 : 0)), y]); }
  p.gradFill(cone, EMU.body, EMU.bodyD, light, 0.3); p.poly(cone, null, 7);
  for (let i = 0; i < 8; i++) { const t = 0.2 + 0.1 * i, y = ty + (N0[1] - ty) * t, x = 300 + (i % 2 ? 1 : -1) * (10 + 50 * t * t); p.stroke([[x, y], [x - 6, y + 18]], 3, EMU.feath); }
  const bp = shagBody(B[0], B[1], 190, 136, 0, 0);
  p.gradFill(bp, EMU.body, EMU.bodyD, light, 0.3);
  p.clip(bp, () => featherMarks(p, B[0], B[1], 190, 136, seed + 3));
  p.inkRing(bp, ow, thick);
  p.rot = tilt ? [rad(tilt), hx, hy + 40] : null;
  for (let i = 0; i < 6; i++) p.stroke([[hx - 28 + i * 11, hy - 36], [hx - 32 + i * 12, hy - 60 - (i % 2) * 10]], 5.5, EMU.feath);
  const hp = ellPts(hx, hy, 58, 46);
  p.shadedFill(hp, EMU.head, mul(EMU.head, [0.7, 0.7, 0.75]), light, 56);
  p.clip(hp, () => { for (const s of [-1, 1]) p.ell(hx + s * 30, hy + 4, 25, 22, EMU.neck, 0); });
  p.poly(hp, null, 6.5);
  for (const s of [-1, 1]) emuEye(p, hx + s * 30, hy - 4, 15, expr, lid, look, EMU.neck, s);
  const open = expr === "shock" ? 1 : chew;
  if (open > 0.05) p.ell(hx, hy + 44, 18, 10 + 10 * open, "#5a1e28", 3.6);
  p.poly([[hx - 20, hy + 12], [hx + 20, hy + 12], [hx + 12, hy + 42], [hx, hy + 50 - 4 * open], [hx - 12, hy + 42]], EMU.beak, 4.2);
  p.stroke([[hx, hy + 16], [hx, hy + 44]], 2.4, mul(EMU.beak, [0.7, 0.68, 0.64]));
  for (const s of [-1, 1]) p.dot(hx + s * 7, hy + 22, 3, INK);
  if (wheat) stalks(p, hx + 8, hy + 46, chew);
  if (helmet) helmetOn(p, hx, hy - 42, 1.25, light, false);
  if (cap) capOn(p, hx, hy - 40, 1.2, light, false);
  p.rot = null;
};

/** jam: a popped spring + bolt on a 300 x 300 canvas */
export const fxSpring = (p, t) => {
  const y0 = 260 - 170 * Math.sin(Math.min(1, t * 1.6) * Math.PI * 0.5), s = [];
  for (let i = 0; i <= 60; i++) { const a = i * 0.55; s.push([150 + Math.cos(a) * 26, y0 + 110 - i * 1.8 + Math.sin(a) * 6]); }
  p.stroke(s, 12, INK); p.stroke(s, 6, "#c9ccd2");
  p.poly([[132, y0 - 10], [168, y0 - 10], [172, y0 + 6], [128, y0 + 6]], "#8a8f96", 5);
};
/** coloured puff (exhaust, smoke) on 300 x 300 */
export const fxPuffC = (p, t, col = "rgba(60,58,62,") => {
  for (let i = 0; i < 5; i++) {
    const a = rad(160 + i * 55), d = 30 + 80 * t, r = (30 + 18 * (i % 2)) * (0.6 + 0.6 * t);
    p.ell(150 + d * Math.cos(a), 160 + d * 0.5 * Math.sin(a) - 50 * t, r, r * 0.85, `${col}${(0.85 * (1 - t)).toFixed(3)})`, 0);
  }
};
/** question mark on 200 x 300 */
export const fxQ = (p) => { const pts = []; for (let i = 0; i <= 20; i++) { const a = rad(200 + i * 13); pts.push([100 + 46 * Math.cos(a), 95 + 46 * Math.sin(a)]); } pts.push([100, 175]); p.stroke(pts, 30, INK); p.stroke(pts, 16, "#fff3c4"); p.dot(100, 235, 19, INK); p.dot(100, 235, 11, "#fff3c4"); };
/** sweat drop on 120 x 180 */
export const fxSweat = (p) => p.poly([[60, 20], [95, 110], [60, 160], [25, 110]], "#a8dcff", 8);

// ---------------- 1720 London: periwigs, tricorns, papers ----------------
const wigBehind = (p, o, H, cx, hc, light, thick, ow) => {
  const a = H.a, b = H.b, pts = [];
  for (let i = 0; i < 72; i++) {
    const t = (i / 72) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t);
    const r = 1 + (s > -0.2 ? 0.07 * Math.abs(Math.sin(t * 9)) : 0.02);
    pts.push([cx + 1.34 * a * c * r, hc + 0.3 * b + 1.3 * b * s * r * (s > 0 ? 1.08 : 0.92)]);
  }
  p.shadedFill(pts, o.wig, mul(o.wig, [0.8, 0.8, 0.84]), light, a * 1.3, 0.3);
  p.inkRing(pts, ow * 0.85, thick);
  for (const sd of [-1, 1]) for (let k = 0; k < 4; k++) p.arc(cx + sd * 0.98 * a, hc + 0.45 * b + k * 0.36 * b, 0.16 * a, 0.12 * b, 200, 520, 2.0 * (a / 50), mul(o.wig, [0.72, 0.72, 0.76]));
};
const wigTop = (p, o, hp, H, cx, hc, light, ow) => {
  const a = H.a, HH = 2 * H.b, crown = hc - H.b, cut = crown + 0.3 * HH;
  const keep = (x, y) => y < cut, n = hp.length;
  const st = Math.max(0, hp.findIndex(([x, y], i) => keep(x, y) && !keep(hp[(i + n - 1) % n][0], hp[(i + n - 1) % n][1])));
  const arc = [...hp.slice(st), ...hp.slice(0, st)].filter(([x, y]) => keep(x, y)).map(([x, y]) => [cx + (x - cx) * 1.08, hc + (y - hc) * 1.08 - 4]);
  if (arc.length > 2) { p.shadedFill(arc, o.wig, mul(o.wig, [0.82, 0.82, 0.86]), light, a, 0.35); p.poly(arc, null, ow); }
  for (let k = -2; k <= 2; k++) p.ell(cx + k * 0.36 * a, cut - 0.02 * HH - Math.abs(k) * 0.025 * HH, 0.2 * a, 0.09 * HH, o.wig, ow * 0.55);
};
const _hatAus = hatAus;
const hatAus2 = (p, o, H, cx, hc, light, side, facing) => {
  if (o.hat !== "tricorn") return _hatAus(p, o, H, cx, hc, light, side, facing);
  const a = H.a, HH = 2 * H.b, crown = hc - H.b, by = crown + 0.26 * HH, ow = 0.85 * 5 * (2 * a / 100), col = o.hatCol || "#2b2522";
  const sh = [[cx - 1.3 * a, by - 0.1 * HH], [cx - 0.55 * a, by + 0.02 * HH], [cx, by + 0.1 * HH], [cx + 0.55 * a, by + 0.02 * HH], [cx + 1.3 * a, by - 0.1 * HH], [cx + 0.95 * a, by - 0.42 * HH], [cx + 0.3 * a, by - 0.36 * HH], [cx, by - 0.46 * HH], [cx - 0.3 * a, by - 0.36 * HH], [cx - 0.95 * a, by - 0.42 * HH]];
  p.shadedFill(sh, col, mul(col, [0.7, 0.7, 0.75]), light, 1.2 * a, 0.3); p.poly(sh, null, ow);
  p.stroke([sh[0], sh[1], sh[2], sh[3], sh[4]], 2.6 * (2 * a / 100), o.hatTrim || "#c9a24a");
};

/** a fluttering stock certificate on 300 x 220 */
export const fxPaper = (p, t, seed = 1) => {
  const k = Math.sin(t * Math.PI * 2) * 0.5, pts = [[40, 30 + 20 * k], [260, 30 - 20 * k], [255, 190 - 18 * k], [45, 190 + 18 * k]];
  p.poly(pts, "#f3ead2", 5);
  for (let i = 0; i < 5; i++) p.stroke([[70, 62 + i * 24 + 10 * k * (1 - i / 5)], [230, 62 + i * 24 - 10 * k * (1 - i / 5)]], 5, i === 0 ? "#8a2a22" : "#8a7a60");
  p.ell(205, 160, 18, 14, "#b23a2a", 3);
};
