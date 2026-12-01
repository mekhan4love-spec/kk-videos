// Engine: toon world + ink + grade + lens blur, canvas-drawn character cards. Exposes window.renderFrame(f).
import * as THREE from "three";
import * as T from "./toon.js";
import * as P from "./paint.js";
import { frameState, TOTAL } from "./story.js";
const groundAt = () => 0;

const W = 1080, H = 1920, PX = W / 1080;
const NOINK = 1;
const canvas = document.createElement("canvas");
canvas.width = W; canvas.height = H;
document.body.appendChild(canvas);
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: "high-performance" });
renderer.setPixelRatio(1);
renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.LinearSRGBColorSpace;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.1, 3000);
camera.layers.enableAll();
scene.fog = new THREE.Fog(0xb8d0ec, 80, 900);

// ---------- toon materials ----------
const grad = (() => { const d = new Uint8Array([0, 0, 255, 255]); const t = new THREE.DataTexture(d, 4, 1, THREE.RedFormat); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();
const ctex = (c, rep = true) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; return t; };
const toon = (opts) => new THREE.MeshToonMaterial({ gradientMap: grad, ...opts });
/** triplanar toon: world-space projected texture (scale = metres per tile) */
const triToon = (tex, scale, color = 0xffffff, extra = {}) => {
  const m = toon({ color, ...extra });
  m.customProgramCacheKey = () => "tri";
  m.onBeforeCompile = (sh) => {
    sh.uniforms.tTri = { value: tex };
    sh.uniforms.triS = { value: 1 / scale };
    sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vTP; varying vec3 vTN;")
      .replace("#include <worldpos_vertex>", "#include <worldpos_vertex>\n vec4 tp4 = vec4(transformed, 1.0); vec3 tn3 = objectNormal;\n #ifdef USE_INSTANCING\n tp4 = instanceMatrix * tp4; tn3 = mat3(instanceMatrix) * tn3;\n #endif\n vTP = (modelMatrix * tp4).xyz; vTN = normalize(mat3(modelMatrix) * tn3);");
    sh.fragmentShader = sh.fragmentShader.replace("#include <common>", "#include <common>\nuniform sampler2D tTri; uniform float triS; varying vec3 vTP; varying vec3 vTN;")
      .replace("#include <map_fragment>", `{
        vec3 bw = pow(abs(vTN), vec3(4.0)); bw /= (bw.x + bw.y + bw.z);
        vec3 tc = texture2D(tTri, vTP.zy * triS).rgb * bw.x + texture2D(tTri, vTP.xz * triS).rgb * bw.y + texture2D(tTri, vTP.xy * triS).rgb * bw.z;
        vec3 ta = textureLod(tTri, vec2(0.5), 12.0).rgb;
        tc = mix(tc, ta, smoothstep(70.0, 320.0, distance(vTP, cameraPosition)) * 0.85);
        diffuseColor.rgb *= tc; }`);
  };
  return m;
};

const TEX = {
  stubble: ctex(P.stubbleTex(32)), wheat: ctex(P.wheatTex(31)), road: ctex(P.dirtTex(2, 1024, "#b9643c")), soil: ctex(P.dirtTex(12, 1024, "#a9764a")),
  board: ctex(P.boardTex(33)), iron: ctex(P.ironTex(34)), ironV: ctex(P.ironTex(35, 256, "#b7bcbf")), wood: ctex(P.woodTex(7, 512, "#8a6a48")),
  bark: ctex(P.woodTex(17, 512, "#d8cfbd")), gum: ctex(P.leafTex(8, 512, "#7f9a5c")), gum2: ctex(P.leafTex(18, 512, "#94a86a")), hay: ctex(P.thatchTex(6)), bush: ctex(P.leafTex(28, 512, "#8f9a74")),
};
const MAT = {
  stubble: triToon(TEX.stubble, 16), wheat: triToon(TEX.wheat, 3), road: triToon(TEX.road, 8), soil: triToon(TEX.soil, 9),
  board: triToon(TEX.board, 3), iron: triToon(TEX.iron, 2.2, 0xd8c8c0), ironV: triToon(TEX.ironV, 2), wood: triToon(TEX.wood, 2),
  bark: triToon(TEX.bark, 2), gum: triToon(TEX.gum, 3), gum2: triToon(TEX.gum2, 3), hay: triToon(TEX.hay, 1.6), bush: triToon(TEX.bush, 2),
  post: toon({ color: 0x7a5a3c }), wire: toon({ color: 0x5a5a5a }), door: toon({ color: 0x6a3a28 }), win: toon({ color: 0x2c3440 }), brick: toon({ color: 0xa4553a }),
  mill: toon({ color: 0x9aa0a4 }), blade: toon({ color: 0xc9ccce }), water: toon({ color: 0x6f9db0 }), hill: toon({ color: 0x9c8fb0 }), hill2: toon({ color: 0xaa9db8 }),
  olive: toon({ color: 0x5e6a3c }), dark: toon({ color: 0x2b2a26 }), tyre: toon({ color: 0x24221f }), lamp: toon({ color: 0xf2e6b0 }),
  gun: toon({ color: 0x3c4148 }), gunD: toon({ color: 0x2c3036 }), brass: toon({ color: 0xe0b04a }),
};
const world = []; // meshes that get inked
const addW = (mesh, cast = true, recv = true) => { mesh.castShadow = cast; mesh.receiveShadow = recv; mesh.layers.set(0); scene.add(mesh); world.push(mesh); return mesh; };

const _m4 = new THREE.Matrix4(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(), _p = new THREE.Vector3();
// ---------- world ----------
// three sets: A orchard (x 0), B Exchange Alley, London 1720 (x 200), C Newton's study at night (x -200)
const rnd = P.rng(77);
const cvs = (w, h, fn) => { const c = document.createElement("canvas"); c.width = w; c.height = h; fn(c.getContext("2d"), w, h); return c; };
const cobbleTex = cvs(512, 512, (g, w, h) => { const r = P.rng(4); g.fillStyle = "#6f6a64"; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 32) for (let x = (y / 32) % 2 ? 0 : 24; x < w + 48; x += 48) { g.fillStyle = ["#9a948a", "#8d877e", "#a7a095", "#857f77"][(r() * 4) | 0]; g.beginPath(); g.ellipse(x, y + 16, 21, 13, 0, 0, Math.PI * 2); g.fill(); g.strokeStyle = "#4e4944"; g.lineWidth = 3; g.stroke(); } });
const tudorTex = cvs(512, 512, (g, w, h) => { g.fillStyle = "#efe3c8"; g.fillRect(0, 0, w, h); g.fillStyle = "#3a2618"; for (const x of [0, 168, 336, 504]) g.fillRect(x - 10, 0, 20, h); g.fillRect(0, 0, w, 20); g.fillRect(0, h / 2 - 10, w, 20); g.lineWidth = 16; g.strokeStyle = "#3a2618"; for (const [x0, y0, x1, y1] of [[10, 20, 160, 246], [326, 20, 176, 246], [346, 266, 496, 492], [10, 492, 160, 266]]) { g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); } });
const NT = { grass: ctex(P.grassTex(3, 1024, "#8fae58")), cob: ctex(cobbleTex), tudor: ctex(tudorTex, false), wood: ctex(P.woodTex(7, 512, "#7a5434")), plank: ctex(P.woodTex(17, 512, "#8a6440")), tile: ctex(P.tileTex(5)), plaster: ctex(P.flatTex(19, 256, "#d8ccb4")), stone: ctex(P.rockTex(11)), leaf: ctex(P.leafTex(8, 512, "#5f8f3c")), leaf2: ctex(P.leafTex(18, 512, "#76a44a")), bark: ctex(P.woodTex(27, 512, "#6a4a30")) };
const MN = {
  grass: triToon(NT.grass, 12), cob: triToon(NT.cob, 2.2), tudor: toon({ map: NT.tudor }), wood: triToon(NT.wood, 1.5), plank: triToon(NT.plank, 2), tile: toon({ map: NT.tile }),
  plaster: triToon(NT.plaster, 2.5), wallD: triToon(NT.plaster, 2.5, 0x9a8a78), stone: triToon(NT.stone, 5), leaf: triToon(NT.leaf, 2.5), leaf2: triToon(NT.leaf2, 2.5), bark: triToon(NT.bark, 1),
  apple: toon({ color: 0xd8332a }), stem: toon({ color: 0x4a3020 }), purse: toon({ color: 0x7a4a2a }), gold: toon({ color: 0xf2c230, emissive: 0x3a2a00 }), dark: toon({ color: 0x2a2420 }),
  hill: toon({ color: 0x7fa65a }), hill2: toon({ color: 0x9ab874 }), far: toon({ color: 0x9ea2bf }), roofD: toon({ color: 0x5a3a2e }), paper: toon({ color: 0xf1e8d0 }), book1: toon({ color: 0x7a2a22 }), book2: toon({ color: 0x2a4a6a }), book3: toon({ color: 0x4a5a2a }),
  wax: toon({ color: 0xf2ead8 }), black: toon({ color: 0x1e1c22 }),
};
const glowMat = (r, g, b) => new THREE.MeshBasicMaterial({ color: new THREE.Color(r, g, b) });
const grp = (g) => { g.traverse((o) => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; world.push(o); } }); scene.add(g); return g; };
const box = (w, h, d, mat, x, y, z, g) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); g.add(m); return m; };
const cyl = (r0, r1, h, mat, x, y, z, g, seg = 14) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), mat); m.position.set(x, y, z); g.add(m); return m; };
const prism = (w, h, d, mat) => { const s = new THREE.Shape([new THREE.Vector2(-w / 2, 0), new THREE.Vector2(w / 2, 0), new THREE.Vector2(0, h)]); const geo = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: false }); geo.translate(0, 0, -d / 2); return new THREE.Mesh(geo, mat); };
{ const g = new THREE.PlaneGeometry(1600, 1600); g.rotateX(-Math.PI / 2); addW(new THREE.Mesh(g, MN.grass), false, true); }

// ===== A: orchard =====
const canopy = new THREE.Group();
{
  const g = new THREE.Group();
  const tr = cyl(0.22, 0.34, 2.6, MN.bark, 0, 1.3, 0, g, 9); tr.rotation.z = 0.06;
  for (const [a, l] of [[0.7, 1.6], [-0.8, 1.5], [2.2, 1.4]]) { const b = cyl(0.07, 0.13, l, MN.bark, Math.cos(a) * 0.45, 2.7, Math.sin(a) * 0.45, g, 7); b.rotation.set(Math.sin(a) * 0.7, 0, -Math.cos(a) * 0.7); }
  for (let i = 0; i < 8; i++) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(1.1 + rnd() * 0.5, 1), i % 2 ? MN.leaf : MN.leaf2); const a = (i / 8) * 6.28; b.position.set(Math.cos(a) * 1.1, 3.4 + rnd() * 0.7, Math.sin(a) * 1.0); b.scale.y = 0.75; canopy.add(b); }
  const top = new THREE.Mesh(new THREE.IcosahedronGeometry(1.4, 1), MN.leaf2); top.position.set(0, 4.1, 0); top.scale.y = 0.7; canopy.add(top);
  const apples = new THREE.InstancedMesh(new THREE.SphereGeometry(0.085, 10, 8), MN.apple, 46);
  for (let i = 0; i < 46; i++) { const a = rnd() * 6.28, h = rnd(); _p.set(Math.cos(a) * (1.7 + 0.3 * rnd()), 2.8 + h * 1.7, Math.sin(a) * (1.5 + 0.3 * rnd())); _q.identity(); _s.set(1, 1, 1); _m4.compose(_p, _q, _s); apples.setMatrixAt(i, _m4); }
  canopy.add(apples);
  g.add(canopy); g.position.set(0, 0, -1.6); grp(g);
}
const apple = new THREE.Group();
{ const a = new THREE.Mesh(new THREE.SphereGeometry(0.1, 14, 10), MN.apple); a.scale.y = 0.9; apple.add(a); const st = cyl(0.008, 0.012, 0.07, MN.stem, 0, 0.1, 0, apple, 5); void st; const lf = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), MN.leaf); lf.scale.set(1, 0.25, 0.5); lf.position.set(0.04, 0.12, 0); apple.add(lf); grp(apple); }
const purse = new THREE.Group();
{ const b = new THREE.Mesh(new THREE.SphereGeometry(0.16, 14, 10), MN.purse); b.scale.set(1, 0.85, 0.8); b.position.y = 0.13; purse.add(b); const n = cyl(0.05, 0.08, 0.08, MN.purse, 0, 0.29, 0, purse, 10); void n; const t = new THREE.Mesh(new THREE.TorusGeometry(0.055, 0.012, 6, 14), MN.gold); t.rotation.x = Math.PI / 2; t.position.y = 0.28; purse.add(t); grp(purse); }
// rolling hills + a stone farmhouse + hedges
for (let i = 0; i < 9; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 18, 10), i % 2 ? MN.hill : MN.hill2); m.scale.set(30 + rnd() * 40, 6 + rnd() * 8, 20 + rnd() * 20); m.position.set(-90 + i * 24 + rnd() * 10, -2, -45 - rnd() * 30); addW(m, false, true); }
{
  const g = new THREE.Group();
  box(8, 4, 5, MN.stone, 0, 2, 0, g); const r = prism(8.8, 2.6, 5.6, MN.roofD); r.rotation.y = Math.PI / 2; r.scale.set(5.6 / 8.8, 1, 8.8 / 5.6); r.position.y = 4; g.add(r);
  box(1, 1.9, 0.1, MN.dark, 0, 0.95, 2.53, g); for (const x of [-2.6, 2.6]) box(0.9, 0.9, 0.1, glowMat(1.3, 1.0, 0.6), x, 2.3, 2.53, g);
  g.position.set(-11, 0, -22); g.rotation.y = 0.35; grp(g);
}
for (let i = 0; i < 18; i++) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(1.2 + rnd(), 1), rnd() < 0.5 ? MN.leaf : MN.leaf2); b.position.set(-40 + i * 4.6, 0.8, -16 - rnd() * 4); b.scale.y = 0.6; addW(b); }

// ===== B: Exchange Alley, London =====
const LX = 200;
{ const g = new THREE.PlaneGeometry(8, 120); g.rotateX(-Math.PI / 2); const m = addW(new THREE.Mesh(g, MN.cob), false, true); m.position.set(LX, 0.02, -30); }
const lanternGlass = glowMat(2.6, 1.8, 0.9);
const houseL = (x, z, side, w, h, k) => {
  const g = new THREE.Group();
  const lower = box(3.2, h * 0.5, w, MN.tudor, 0, h * 0.25, 0, g); void lower;
  box(3.6, h * 0.5, w + 0.1, MN.tudor, side * 0.2, h * 0.75, 0, g);
  const r = prism(w + 0.6, 2.4, 4.4, k % 2 ? MN.tile : MN.roofD); r.rotation.y = Math.PI / 2; r.position.set(side * 0.2, h, 0); g.add(r);
  box(0.1, 1.9, 1.0, MN.dark, -side * 1.61, 0.95, 0, g);
  for (const dz of [-w * 0.28, w * 0.28]) box(0.08, 0.8, 0.7, glowMat(1.25, 0.95, 0.55), -side * 1.62, h * 0.72, dz, g);
  if (k % 2 === 0) { const sg = box(0.06, 0.7, 1.0, MN.wood, -side * 2.3, h * 0.45, w * 0.3, g); void sg; const disc = cyl(0.22, 0.22, 0.08, MN.gold, -side * 2.33, h * 0.45, w * 0.3, g, 18); disc.rotation.z = Math.PI / 2; box(0.05, 0.05, 0.9, MN.dark, -side * 2.1, h * 0.45 + 0.42, w * 0.3, g); }
  g.position.set(x, 0, z); return grp(g);
};
for (let i = 0; i < 9; i++) for (const side of [-1, 1]) { const w = 4.2 + rnd() * 1.2, h = 6 + rnd() * 2.4; houseL(LX + side * 5.4, 6 - i * 5.2, side, w, h, i + (side > 0 ? 1 : 0)); }
const lanterns = [];
for (let i = 0; i < 6; i++) for (const side of [-1, 1]) {
  const g = new THREE.Group(); box(0.05, 0.05, 0.6, MN.dark, 0, 0.45, side * -0.3, g); const fr = box(0.26, 0.36, 0.26, MN.black, 0, 0.1, -side * 0.55, g); void fr;
  const gl = box(0.2, 0.28, 0.2, lanternGlass, 0, 0.1, -side * 0.55, g); gl.castShadow = false;
  g.position.set(LX + side * 3.5, 3.0, 3 - i * 7.5); g.rotation.y = Math.PI / 2; grp(g); lanterns.push([LX + side * 3.5 - side * 0.0, 3.1, 3 - i * 7.5]);
}
// St Paul's dome far away at the end of the alley
{ const g = new THREE.Group(); cyl(9, 10, 10, MN.plaster, 0, 5, 0, g, 24); cyl(10.5, 10.5, 2, MN.wallD, 0, 11, 0, g, 24); const d = new THREE.Mesh(new THREE.SphereGeometry(9, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), MN.plaster); d.position.y = 12; g.add(d); cyl(1.2, 1.5, 4, MN.plaster, 0, 22.5, 0, g, 12); const b = new THREE.Mesh(new THREE.SphereGeometry(0.9, 10, 8), MN.gold); b.position.y = 25.2; g.add(b); box(30, 8, 10, MN.plaster, 0, 4, 8, g); g.position.set(LX, 0, -150); grp(g); }
// the price board on a timber frame across the alley, and the broker's counter under it
const boardCv = cvs(1024, 640, () => {});
const boardTex = ctex(boardCv, false);
const boardMat = toon({ map: boardTex, emissive: 0xffffff, emissiveMap: boardTex, emissiveIntensity: 0.28 });
{
  const g = new THREE.Group();
  for (const s of [-1, 1]) box(0.22, 5.2, 0.22, MN.wood, s * 2.25, 2.6, 0, g);
  box(4.8, 0.24, 0.3, MN.wood, 0, 5.1, 0, g);
  const b = new THREE.Mesh(new THREE.PlaneGeometry(4.1, 2.56), boardMat); b.position.set(0, 3.55, 0.13); g.add(b);
  box(4.3, 2.76, 0.12, MN.wood, 0, 3.55, 0.02, g);
  box(3.6, 1.05, 0.8, MN.wood, 0, 0.52, 1.0, g); box(3.8, 0.08, 0.95, MN.plank, 0, 1.08, 1.0, g);
  g.position.set(LX, 0, -9); grp(g);
}
let boardKey = "";
const drawBoard = (B) => {
  const key = JSON.stringify(B); if (key === boardKey) return; boardKey = key;
  const g = boardCv.getContext("2d"), w = 1024, h = 640;
  g.fillStyle = "#1f2b26"; g.fillRect(0, 0, w, h);
  g.globalAlpha = 0.12; for (let i = 0; i < 40; i++) { g.fillStyle = "#cfe0d8"; g.fillRect((i * 97) % w, (i * 53) % h, 120, 6); } g.globalAlpha = 1;
  g.fillStyle = "#f2efe4"; g.font = "bold 64px Georgia, serif"; g.textAlign = "center"; g.fillText("SOUTH SEA COMPANY", w / 2, 92);
  g.fillRect(140, 112, w - 280, 5);
  const col = B.crash ? "#ff6a5a" : B.up ? "#9cf07a" : "#f2efe4";
  g.fillStyle = col; g.font = "bold 210px Georgia, serif"; g.fillText("£" + B.price, w / 2 - 40, 340);
  // arrow
  g.save(); g.translate(w - 150, 270); g.rotate(B.crash ? Math.PI * 0.75 : -Math.PI * 0.25); g.fillStyle = col;
  g.beginPath(); g.moveTo(-60, 14); g.lineTo(30, 14); g.lineTo(30, 44); g.lineTo(80, 0); g.lineTo(30, -44); g.lineTo(30, -14); g.lineTo(-60, -14); g.closePath(); g.fill(); g.restore();
  // chalk chart
  const pts = B.chart || [];
  g.strokeStyle = col; g.lineWidth = 9; g.lineJoin = "round"; g.beginPath();
  pts.forEach((v, i) => { const x = 120 + (i / Math.max(1, pts.length - 1)) * 780, y = 600 - v * 200; i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.stroke();
  g.fillStyle = "#f2efe4"; g.font = "bold 34px Georgia, serif"; g.textAlign = "left"; g.fillText("1720", 120, 398);
  boardTex.needsUpdate = true;
};

// ===== C: Newton's study at night =====
const SX = -200;
{
  const g = new THREE.Group();
  const fl = new THREE.Mesh(new THREE.BoxGeometry(7, 0.1, 6), MN.plank); fl.position.set(0, 0.03, 0); g.add(fl);
  // back wall (z = -3) with a window opening at x -1.6..-0.2, y 1.2..2.8
  box(7, 1.2, 0.2, MN.wallD, 0, 0.6, -3, g); box(7, 1.2, 0.2, MN.wallD, 0, 3.4, -3, g);
  box(1.9, 1.6, 0.2, MN.wallD, -2.55, 2.0, -3, g); box(3.7, 1.6, 0.2, MN.wallD, 1.65, 2.0, -3, g);
  for (const dx of [-0.43, 0.0, 0.43]) box(0.05, 1.6, 0.06, MN.wood, -0.9 + dx, 2.0, -3.02, g);
  for (const dy of [-0.4, 0.0, 0.4]) box(1.4, 0.05, 0.06, MN.wood, -0.9, 2.0 + dy, -3.02, g);
  box(1.6, 0.08, 0.3, MN.wood, -0.9, 1.18, -2.9, g);
  box(0.2, 4, 6, MN.wallD, 3.5, 2, 0, g); box(0.2, 4, 6, MN.wallD, -3.5, 2, 0, g);
  box(7.2, 0.2, 6.2, MN.wallD, 0, 4.05, 0, g);
  // desk + books + quill stand
  box(1.8, 0.08, 0.9, MN.wood, 0.2, 0.78, -1.4, g); for (const [x, z] of [[-0.6, -1.75], [1.0, -1.75], [-0.6, -1.05], [1.0, -1.05]]) box(0.07, 0.76, 0.07, MN.wood, x, 0.38, z, g);
  [[MN.book1, 0.06], [MN.book2, 0.13], [MN.book3, 0.2]].forEach(([m, y], i) => { const b = box(0.42, 0.065, 0.3, m, 0.85 + i * 0.02, 0.82 + y - 0.06, -1.55, g); b.rotation.y = 0.2 * i; });
  const sheet = box(0.34, 0.005, 0.24, MN.paper, -0.05, 0.825, -1.3, g); sheet.rotation.y = -0.2;
  const shelf = box(1.6, 0.06, 0.32, MN.wood, 1.9, 2.4, -2.82, g); void shelf;
  for (let i = 0; i < 9; i++) box(0.1, 0.32 + rnd() * 0.12, 0.24, [MN.book1, MN.book2, MN.book3][i % 3], 1.3 + i * 0.13, 2.6, -2.82, g);
  // moon disc outside the window
  const moon = new THREE.Mesh(new THREE.CircleGeometry(0.5, 24), glowMat(1.6, 1.6, 1.8)); moon.position.set(-1.3, 3.3, -9); g.add(moon);
  g.position.set(SX, 0, 0); grp(g);
}
const candle = new THREE.Group();
{ cyl(0.05, 0.05, 0.22, MN.wax, 0, 0.11, 0, candle, 10); cyl(0.09, 0.11, 0.03, MN.gold, 0, 0.015, 0, candle, 14); const fl = new THREE.Mesh(new THREE.ConeGeometry(0.025, 0.08, 8), glowMat(4, 2.6, 1.0)); fl.position.y = 0.27; fl.castShadow = false; candle.add(fl); candle.userData.flame = fl; candle.position.set(SX - 0.35, 0.82, -1.45); grp(candle); }
const candleLight = new THREE.PointLight(0xffb36b, 0, 7, 2); candleLight.position.set(SX - 0.35, 1.15, -1.45); scene.add(candleLight);
const lanternLight = new THREE.PointLight(0xffb060, 0, 16, 2); lanternLight.position.set(LX, 3, -4); scene.add(lanternLight);
// moon beam through the window (soft additive slab) + dust motes
const beamTex = cvs(64, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "rgba(255,255,255,0.9)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
const beam = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 3.6), new THREE.MeshBasicMaterial({ map: ctex(beamTex, false), color: new THREE.Color(0.55, 0.65, 0.95), transparent: true, opacity: 0.16, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false }));
beam.layers.set(NOINK); scene.add(beam); beam.visible = false;
const DUST = 320, dustPos = new Float32Array(DUST * 3), dustGeo = new THREE.BufferGeometry(); dustGeo.setAttribute("position", new THREE.BufferAttribute(dustPos, 3));
const dustMat = new THREE.PointsMaterial({ color: new THREE.Color(1.6, 1.3, 0.9), size: 0.018, transparent: true, opacity: 0.7, blending: THREE.AdditiveBlending, depthWrite: false, fog: false });
const dust = new THREE.Points(dustGeo, dustMat); dust.layers.set(NOINK); dust.frustumCulled = false; scene.add(dust);
const hsh = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
// coins (instanced) + papers are fx cards
const COIN_N = 120;
const coins = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.065, 0.065, 0.014, 18), MN.gold, COIN_N);
coins.castShadow = true; coins.receiveShadow = true; coins.frustumCulled = false; scene.add(coins); world.push(coins);
const worldUpdate = (S, f) => {
  const W = S.world;
  const put = (o, s) => { o.visible = !!s; if (s) { o.position.set(...s.pos); o.rotation.set(...(s.rot || [0, 0, 0])); const k = s.scale || [1, 1, 1]; o.scale.set(...k); } };
  put(apple, W.apple); put(purse, W.purse);
  canopy.rotation.set(0.015 * Math.sin(f * 0.07), 0, 0.02 * Math.sin(f * 0.05));
  const C = W.coins || [];
  for (let i = 0; i < COIN_N; i++) { const c = C[i]; if (c) { _p.set(c[0], c[1], c[2]); _q.setFromEuler(new THREE.Euler(c[3] || 0, c[5] || 0, c[4] || 0)); _s.set(1, 1, 1); } else { _p.set(0, -50, 0); _q.identity(); _s.set(0.001, 0.001, 0.001); } _m4.compose(_p, _q, _s); coins.setMatrixAt(i, _m4); }
  coins.instanceMatrix.needsUpdate = true;
  if (W.board) drawBoard(W.board);
  const fl = W.candle || 0, flick = 1 + 0.12 * Math.sin(f * 1.7) + 0.08 * Math.sin(f * 3.1 + 1);
  candleLight.intensity = fl * 3.2 * flick; candle.userData.flame.scale.set(1, flick, 1);
  lanternLight.intensity = W.lantern || 0; lanternGlass.color.setRGB(2.6 * (W.lanternGlow ?? 1), 1.8 * (W.lanternGlow ?? 1), 0.9 * (W.lanternGlow ?? 1));
  beam.visible = !!W.beam; if (W.beam) { beam.position.set(...W.beam.pos); beam.rotation.set(...W.beam.rot); beam.scale.set(1, 1, 1); beam.material.opacity = W.beam.o; }
  const D = W.dust; dust.visible = !!D;
  if (D) for (let i = 0; i < DUST; i++) { const s = 0.6 + hsh(i + 7), a = hsh(i + 3) * 6.28, dir = hsh(i + 5) < 0.33 ? -1 : 1, t = f / 30; dustPos[i * 3] = D.c[0] + (hsh(i + 1) - 0.5) * D.s[0] + 0.05 * Math.sin(t * s + a); dustPos[i * 3 + 1] = D.c[1] + (hsh(i + 2) - 0.5) * D.s[1] + (((dir * t * 0.03 * (0.5 + hsh(i + 4))) % 0.5) + 0.5) % 0.5 - 0.25; dustPos[i * 3 + 2] = D.c[2] + (hsh(i + 9) - 0.5) * D.s[2] + 0.05 * Math.cos(t * s * 0.8 + a); }
  if (D) { dustGeo.attributes.position.needsUpdate = true; dustMat.color.setRGB(...(D.col || [1.6, 1.3, 0.9])); dustMat.size = D.size || 0.018; }
};
const setWheat = () => {}; const fan = new THREE.Group(); const truck = new THREE.Group(); truck.userData.body = new THREE.Group(); const wheels = []; const guns = []; const casings = { count: 0 }; const CASE_N = 0;

// ---------- sky + clouds ----------
const skyMat = new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: { top: { value: new THREE.Color() }, mid: { value: new THREE.Color() }, hor: { value: new THREE.Color() }, sunDir: { value: new THREE.Vector3() }, sunCol: { value: new THREE.Color() }, sunSize: { value: 0 } },
  vertexShader: "varying vec3 vD; void main(){ vD = normalize(position); vec4 p = projectionMatrix * modelViewMatrix * vec4(position,1.0); gl_Position = p.xyww; }",
  fragmentShader: `uniform vec3 top; uniform vec3 mid; uniform vec3 hor; uniform vec3 sunDir; uniform vec3 sunCol; uniform float sunSize; varying vec3 vD;
  void main(){ float h = clamp(vD.y, 0.0, 1.0); vec3 c = mix(mix(hor, mid, smoothstep(0.0, 0.22, h)), top, smoothstep(0.18, 0.85, h));
    float s = max(dot(normalize(vD), sunDir), 0.0); c += sunCol * (pow(s, 12.0) * 0.35 + smoothstep(1.0 - sunSize, 1.0 - sunSize * 0.7, s) * 2.0);
    gl_FragColor = vec4(c, 1.0); }`,
});
const sky = new THREE.Mesh(new THREE.SphereGeometry(2000, 32, 16), skyMat);
sky.layers.set(NOINK); sky.renderOrder = -1; sky.frustumCulled = false; scene.add(sky);
const clouds = [];
for (let i = 0; i < 10; i++) {
  const t = ctex(P.cloudCanvas(i + 3), false);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 0.5), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, fog: false }));
  const a = (i / 10) * Math.PI * 2 + 0.3, r = 850 + (i % 3) * 120;
  m.userData.base = [Math.cos(a) * r, 130 + (i % 4) * 45, Math.sin(a) * r - 100]; m.scale.setScalar(260 + (i % 3) * 90);
  m.layers.set(NOINK); scene.add(m); clouds.push(m);
}

// ---------- lights ----------
const hemi = new THREE.HemisphereLight(0xffffff, 0xffffff, 1);
scene.add(hemi);
const sun = new THREE.DirectionalLight(0xffffff, 1);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.04;
scene.add(sun); scene.add(sun.target);

// ---------- cards ----------
const SC = 0.00225; // metres per design unit
const cards = new Map();
const drawFn = {
  front: (p, a) => T.bodyFrontX(p, a.outfit, a.opts),
  side: (p, a) => T.bodySideX(p, a.outfit, a.opts),
  emuS: (p, a) => T.emuSideX(p, a.opts),
  emuF: (p, a) => T.emuFrontX(p, a.opts),
};
const blobTex = (() => { const c = document.createElement("canvas"); c.width = c.height = 128; T.fxBlob(new T.Pen(c.getContext("2d")), "#7d7f96"); return ctex(c, false); })();
const multiply = (map) => new THREE.MeshBasicMaterial({ map, transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.ZeroFactor, blendDst: THREE.SrcColorFactor, fog: false, polygonOffset: true, polygonOffsetFactor: -2 });
const ndCardMat = (map, pullU) => new THREE.ShaderMaterial({
  uniforms: { map: { value: map }, uPull: pullU }, side: THREE.DoubleSide,
  vertexShader: "uniform float uPull; varying vec2 vUv; varying float vZ; void main(){ vUv = uv; vec4 mv = modelViewMatrix * vec4(position,1.0); float d = length(mv.xyz); mv.xyz *= max(0.15, (d - uPull) / d); vZ = -mv.z; gl_Position = projectionMatrix * mv; }",
  fragmentShader: "uniform sampler2D map; varying vec2 vUv; varying float vZ; void main(){ if (texture2D(map, vUv).a < 0.5) discard; gl_FragColor = vec4(0.0, 0.0, 0.0, vZ); }",
});
const getCard = (id, DW, DH) => {
  let c = cards.get(id);
  if (c && c.DW === DW && c.DH === DH) return c;
  if (c) { scene.remove(c.mesh); scene.remove(c.blob); }
  const sc = DW > 600 ? 1.6 : 2;
  const cv = document.createElement("canvas"); cv.width = Math.round(DW * sc); cv.height = Math.round(DH * sc);
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  const geo = new THREE.PlaneGeometry(DW * SC, DH * SC); geo.translate(0, (DH * SC) / 2 - 25 * SC, 0);
  const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: 0.5, side: THREE.DoubleSide });
  const pullU = { value: 0.3 };
  mat.customProgramCacheKey = () => "cardpull";
  mat.onBeforeCompile = (sh) => { sh.uniforms.uPull = pullU; sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nuniform float uPull;").replace("#include <project_vertex>", "#include <project_vertex>\n{ float d = length(mvPosition.xyz); mvPosition.xyz *= max(0.15, (d - uPull) / d); gl_Position = projectionMatrix * mvPosition; }"); };
  const mesh = new THREE.Mesh(geo, mat);
  mesh.rotation.order = "YXZ"; mesh.castShadow = true; mesh.layers.set(NOINK);
  mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: tex, alphaTest: 0.5, side: THREE.DoubleSide });
  mesh.userData.nd = ndCardMat(tex, pullU);
  const bg = new THREE.PlaneGeometry(1.1, 0.55); bg.rotateX(-Math.PI / 2);
  const blob = new THREE.Mesh(bg, multiply(blobTex)); blob.layers.set(NOINK);
  scene.add(mesh); scene.add(blob);
  c = { id, DW, DH, sc, cv, g: cv.getContext("2d"), tex, mesh, blob, key: "", pullU };
  cards.set(id, c);
  return c;
};
const fxCards = new Map();
const fxDraw = {
  burst: (p, s) => T.fxBurst(p, s.t, s.col || "#fff3b0"), puff: (p, s) => T.fxPuff(p, s.t), chips: (p, s) => T.fxChips(p, s.t, s.seed || 1),
  shards: (p, s) => T.fxShards(p, s.seed || 1), pot: (p) => T.fxPot(p), bird: (p, s) => T.fxBird(p, s.t), smoke: (p, s) => T.fxSmoke(p, s.t),
  glow: (p) => T.fxGlow(p), paper: (p, s) => T.fxPaper(p, s.t, s.seed || 1), spring: (p, s) => T.fxSpring(p, s.t), puffc: (p, s) => T.fxPuffC(p, s.t, s.col), q: (p) => T.fxQ(p), sweat: (p) => T.fxSweat(p), stars: (p, s) => T.fxStars(p, s.t),
};
const FXSIZE = { burst: [500, 500], puff: [300, 300], chips: [400, 400], bird: [200, 100], smoke: [300, 600], glow: [256, 256], paper: [300, 220], spring: [300, 300], puffc: [300, 300], q: [200, 300], sweat: [120, 180], stars: [420, 210] };
// herd: many emu billboards sharing a small set of pre-drawn frames
const HF = [];
{
  const add = (key, opts) => {
    const sc = 0.5, cv = document.createElement("canvas"); cv.width = 600 * sc; cv.height = 1000 * sc;
    const g = cv.getContext("2d"); g.setTransform(sc, 0, 0, sc, 0, 0); T.emuSideX(new T.Pen(g), { light: -2.2, seed: HF.length + 1, ...opts });
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
    const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: 0.5, side: THREE.DoubleSide });
    const dep = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: tex, alphaTest: 0.5, side: THREE.DoubleSide });
    HF.push({ key, mat, dep, nd: ndCardMat(tex, { value: 0 }) });
  };
  for (let i = 0; i < 8; i++) add("walk" + i, { mode: "walk", phase: i / 8, expr: "stare" });
  for (let i = 0; i < 8; i++) add("run" + i, { mode: "run", phase: i / 8, expr: "stare" });
  for (let i = 0; i < 4; i++) add("peck" + i, { mode: "peck", k: [0, 0.4, 0.8, 1][i], expr: "smug" });
  add("stand", { mode: "stand", expr: "stare" }); add("sit", { mode: "sit", expr: "smug" });
}
const HFI = Object.fromEntries(HF.map((h, i) => [h.key, i]));
const herdGeo = new THREE.PlaneGeometry(600 * SC, 1000 * SC); herdGeo.translate(0, (1000 * SC) / 2 - 25 * SC, 0);
const herd = [];
const herdMesh = (i) => {
  if (herd[i]) return herd[i];
  const m = new THREE.Mesh(herdGeo, HF[0].mat); m.castShadow = true; m.layers.set(NOINK); m.rotation.order = "YXZ";
  const bg = new THREE.PlaneGeometry(1.1, 0.55); bg.rotateX(-Math.PI / 2);
  const blob = new THREE.Mesh(bg, multiply(blobTex)); blob.layers.set(NOINK); m.userData.blob = blob;
  scene.add(m); scene.add(blob); herd[i] = m; return m;
};
const getFx = (id, kind) => {
  let c = fxCards.get(id);
  if (c && c.kind === kind) return c;
  const [w, h] = FXSIZE[kind];
  const cv = document.createElement("canvas"); cv.width = w; cv.height = h;
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(1, h / w), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: kind !== "glow", blending: kind === "glow" ? THREE.AdditiveBlending : THREE.NormalBlending }));
  mesh.layers.set(NOINK); scene.add(mesh);
  c = { id, kind, cv, g: cv.getContext("2d"), tex, mesh, key: "" };
  fxCards.set(id, c);
  return c;
};

// ---------- post ----------
const rtColor = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
const rtND = new THREE.WebGLRenderTarget(W, H, { type: THREE.FloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
const rtPost = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType });
const ndWorld = new THREE.ShaderMaterial({
  side: THREE.DoubleSide,
  vertexShader: "varying vec3 vN; varying float vZ; void main(){ vec4 p4 = vec4(position,1.0); vec3 n3 = normal;\n#ifdef USE_INSTANCING\n p4 = instanceMatrix * p4; n3 = mat3(instanceMatrix) * n3;\n#endif\n vN = normalize(normalMatrix * n3); vec4 mv = modelViewMatrix * p4; vZ = -mv.z; gl_Position = projectionMatrix * mv; }",
  fragmentShader: "varying vec3 vN; varying float vZ; void main(){ vec3 n = normalize(vN) * (gl_FrontFacing ? 1.0 : -1.0); gl_FragColor = vec4(n, vZ); }",
});
const FSV = "varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }";
const fsScene = new THREE.Scene(), fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
const fsQuad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); fsQuad.frustumCulled = false; fsScene.add(fsQuad);
const inkMat = new THREE.ShaderMaterial({
  uniforms: {
    tColor: { value: rtColor.texture }, tND: { value: rtND.texture }, texel: { value: new THREE.Vector2(1 / W, 1 / H) }, px: { value: PX },
    inkCol: { value: new THREE.Color(0x0b0a0c) }, fogCol: { value: new THREE.Color() }, sat: { value: 1.08 }, expo: { value: 1 },
    lift: { value: new THREE.Vector3(0.02, 0.025, 0.05) }, gain: { value: new THREE.Vector3(1, 1, 1) }, vign: { value: 0.18 }, flash: { value: 0 }, inkK: { value: 1 }, dbg: { value: 0 }, grainSeed: { value: 0 },
  },
  vertexShader: FSV,
  fragmentShader: `uniform sampler2D tColor; uniform sampler2D tND; uniform vec2 texel; uniform float px; uniform vec3 inkCol; uniform vec3 fogCol;
  uniform float sat; uniform float grainSeed; uniform float expo; uniform vec3 lift; uniform vec3 gain; uniform float vign; uniform float flash; uniform float inkK; uniform float dbg; varying vec2 vUv;
  vec3 shoulder(vec3 x){ return mix(x, 0.78 + 0.3 * (1.0 - exp(-(x - 0.78) / 0.3)), step(0.78, x)); }
  void main(){
    vec3 c = texture2D(tColor, vUv).rgb * expo;
    // lens fringe (tiny, toward the edges)
    vec2 dc = (vUv - 0.5) * 0.0016 * length(vUv - 0.5) * 2.0;
    c.r = texture2D(tColor, vUv + dc).r * expo; c.b = texture2D(tColor, vUv - dc).b * expo;
    // bloom: only values above ~0.95 (flames, lanterns, sun disc) spill into a soft halo
    vec3 bl = vec3(0.0);
    for (int i = 0; i < 24; i++) { float fi = float(i) + 0.5, r = sqrt(fi / 24.0) * 34.0 * px, a = fi * 2.39996;
      vec3 s = texture2D(tColor, vUv + vec2(cos(a), sin(a)) * r * texel).rgb * expo; bl += max(s - 0.95, 0.0) * (1.0 - fi / 26.0); }
    c += bl * 0.11;
    vec4 nd = texture2D(tND, vUv); float zc = nd.a > 0.0 ? nd.a : 1e5; vec3 nc = nd.xyz;
    float ink = 0.0;
    if (dot(nc, nc) > 0.25 && zc < 4000.0) {
      float w = mix(5.0, 3.2, smoothstep(1.8, 4.5, log(zc))) * px;
      float bD = 99.0, bC = 99.0;
      for (int d = 0; d < 4; d++) {
        vec2 st = d == 0 ? vec2(1.0, 0.0) : d == 1 ? vec2(0.0, 1.0) : d == 2 ? vec2(0.7071, 0.7071) : vec2(0.7071, -0.7071);
        for (int s = 1; s <= 6; s++) {
          float fs = float(s);
          float fl = fs * (d > 1 ? 1.4142 : 1.0);
          if (fl > w + 1.0) break;
          vec2 o = st * texel * fs;
          vec4 a = texture2D(tND, vUv + o), b = texture2D(tND, vUv - o);
          if (a.a <= 0.0) a.a = 1e5; if (b.a <= 0.0) b.a = 1e5;
          float k = 2.0 - zc / a.a - zc / b.a;
          if (k > 0.02) bD = min(bD, fl);
          if (dot(a.xyz, a.xyz) > 0.25 && abs(a.a - zc) < zc * 0.03 && dot(a.xyz, nc) < 0.7) bC = min(bC, fl);
          if (dot(b.xyz, b.xyz) > 0.25 && abs(b.a - zc) < zc * 0.03 && dot(b.xyz, nc) < 0.7) bC = min(bC, fl);
        }
      }
      float iD = 1.0 - smoothstep(w - 0.6, w + 0.4, bD);
      float iC = (1.0 - smoothstep(w * 0.7 - 0.6, w * 0.7 + 0.4, bC)) * 0.85;
      ink = max(iD, iC) * (1.0 - smoothstep(170.0, 560.0, zc)) * inkK;
    }
    vec3 ic = mix(inkCol, fogCol * 0.55, 0.3 * smoothstep(60.0, 400.0, zc));
    c = mix(c, ic, ink);
    float l = dot(c, vec3(0.2126, 0.7152, 0.0722));
    c = mix(vec3(l), c, sat);
    c = c * gain + lift * (1.0 - clamp(c, 0.0, 1.0));
    c = shoulder(c);
    vec2 q = (vUv - 0.5) * vec2(0.75, 1.0);
    c *= 1.0 - vign * smoothstep(0.25, 0.75, length(q));
    c = mix(c, vec3(1.0), flash);
    float gr = fract(sin(dot(vUv * vec2(1080.0, 1920.0) + grainSeed, vec2(12.9898, 78.233))) * 43758.5453) - 0.5;
    c += gr * 0.035 * (1.0 - 0.6 * clamp(dot(c, vec3(0.33)), 0.0, 1.0));
    if (dbg > 0.5) c = vec3(ink, zc / 60.0, dot(nc, nc));
    gl_FragColor = vec4(c, 1.0);
  }`,
});
const dofMat = new THREE.ShaderMaterial({
  uniforms: { tColor: { value: rtPost.texture }, tND: { value: rtND.texture }, texel: { value: new THREE.Vector2(1 / W, 1 / H) }, focus: { value: 10 }, cInf: { value: 0 }, cMax: { value: 18 } },
  vertexShader: FSV,
  fragmentShader: `uniform sampler2D tColor; uniform sampler2D tND; uniform vec2 texel; uniform float focus; uniform float cInf; uniform float cMax; varying vec2 vUv;
  float coc(float z){ z = z > 0.0 ? z : 1e5; return min(cMax, cInf * abs(1.0 - focus / max(z, 0.05))); }
  vec3 enc(vec3 c){ c = clamp(c, 0.0, 1.0); return mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(0.0031308, c)); }
  void main(){
    vec3 c0 = texture2D(tColor, vUv).rgb;
    float cc = coc(texture2D(tND, vUv).a);
    if (cInf < 0.3 || cc < 0.6) { gl_FragColor = vec4(enc(c0), 1.0); return; }
    vec3 acc = c0; float ws = 1.0;
    for (int i = 0; i < 48; i++) {
      float fi = float(i) + 0.5, r = sqrt(fi / 48.0) * cc, a = fi * 2.39996;
      vec2 uv = vUv + vec2(cos(a), sin(a)) * r * texel;
      float cq = coc(texture2D(tND, uv).a);
      float w = clamp(cq - r + 1.0, 0.0, 1.0);
      acc += texture2D(tColor, uv).rgb * w; ws += w;
    }
    gl_FragColor = vec4(enc(acc / ws), 1.0);
  }`,
});

// ---------- per-frame ----------
const v3 = (a) => new THREE.Vector3(a[0], a[1], a[2]);
const col = (c) => new THREE.Color(c);
const applyLight = (L, S) => {
  const d = new THREE.Vector3(Math.cos(L.el * Math.PI / 180) * Math.cos(L.az * Math.PI / 180), Math.sin(L.el * Math.PI / 180), Math.cos(L.el * Math.PI / 180) * Math.sin(L.az * Math.PI / 180)).normalize();
  sun.color.setRGB(L.sun[0], L.sun[1], L.sun[2]); sun.intensity = Math.PI;
  hemi.color.setRGB(L.amb[0], L.amb[1], L.amb[2]); hemi.groundColor.setRGB(L.gnd[0], L.gnd[1], L.gnd[2]); hemi.intensity = Math.PI;
  const c = v3(S.shadow.c), r = S.shadow.r;
  sun.position.copy(c).addScaledVector(d, 200); sun.target.position.copy(c);
  const sc = sun.shadow.camera; sc.left = -r; sc.right = r; sc.top = r; sc.bottom = -r; sc.near = 1; sc.far = 420; sc.updateProjectionMatrix();
  skyMat.uniforms.top.value.copy(col(L.top)).convertSRGBToLinear(); skyMat.uniforms.hor.value.copy(col(L.hor)).convertSRGBToLinear(); skyMat.uniforms.mid.value.copy(col(L.mid)).convertSRGBToLinear();
  skyMat.uniforms.sunDir.value.copy(d); skyMat.uniforms.sunCol.value.setRGB(L.sun[0] * 0.6, L.sun[1] * 0.5, L.sun[2] * 0.4); skyMat.uniforms.sunSize.value = L.disc || 0;
  scene.fog.color.copy(col(L.hor)).convertSRGBToLinear(); scene.fog.near = L.fog[0]; scene.fog.far = L.fog[1];
  inkMat.uniforms.fogCol.value.copy(scene.fog.color);
  inkMat.uniforms.sat.value = L.sat; inkMat.uniforms.expo.value = L.expo ?? 1;
  inkMat.uniforms.lift.value.set(L.lift[0], L.lift[1], L.lift[2]); inkMat.uniforms.gain.value.set(L.gain[0], L.gain[1], L.gain[2]);
  return d;
};

const camRightOf = () => { const r = new THREE.Vector3(); camera.matrixWorld.extractBasis(r, new THREE.Vector3(), new THREE.Vector3()); return r; };

window.renderFrame = (f) => {
  const S = frameState(f);
  setWheat(S.world.eaten);
  worldUpdate(S, f);
  // camera
  camera.position.set(...S.cam.pos); camera.up.set(0, 1, 0); camera.lookAt(...S.cam.look);
  camera.fov = S.cam.fov; camera.updateProjectionMatrix();
  if (S.cam.roll) camera.rotateZ((S.cam.roll * Math.PI) / 180);
  camera.updateMatrixWorld();
  const camR = camRightOf();
  applyLight(S.light, S);
  // set pieces
  fan.rotation.z = -f * 0.11;
  const tw = S.world.truck;
  truck.visible = !!tw;
  if (tw) {
    truck.position.set(tw.pos[0], 0, tw.pos[1]); truck.rotation.set(0, -tw.yaw, 0);
    const bd = truck.userData.body; bd.position.y = tw.bounce || 0; bd.rotation.set(tw.roll || 0, 0, tw.pitch || 0);
    for (const w of wheels) w.rotation.z = -(tw.wheel || 0);
    truck.updateMatrixWorld(true);
  }
  guns.forEach((g, i) => {
    const s = S.world.guns && S.world.guns[i];
    g.visible = !!s;
    if (!s) return;
    if (s.mount === "truck" && tw) { const bd = truck.userData.body; bd.updateMatrixWorld(true); g.position.set(...s.pos).applyMatrix4(bd.matrixWorld); g.rotation.set(0, -tw.yaw - (s.yaw || 0), 0); }
    else { g.position.set(...s.pos); g.rotation.set(0, -(s.yaw || 0), 0); }
    g.userData.head.rotation.set(s.roll || 0, 0, s.pitch || 0);
    g.children.forEach((c, k) => { if (k > 0) c.visible = s.legs !== false; });
  });
  casings.count = Math.round((S.world.casings || 0) * CASE_N);
  // herd
  const H = S.herd || [];
  H.forEach((e, i) => {
    const m = herdMesh(i), fr = HF[HFI[e.fr] ?? 0];
    m.material = fr.mat; m.customDepthMaterial = fr.dep; m.userData.nd = fr.nd;
    m.visible = true; m.position.set(e.x, e.y || 0, e.z);
    const sc = e.s || 1;
    const mir = e.dx * camR.x + e.dz * camR.z < 0 ? -1 : 1;
    m.scale.set(sc * mir, sc, sc);
    const yaw = Math.atan2(camera.position.x - e.x, camera.position.z - e.z);
    const dh = Math.hypot(camera.position.x - e.x, camera.position.z - e.z), pitch = -Math.atan2(camera.position.y - (e.y || 0) - 0.9, dh) * (S.herdTilt ?? 0);
    m.rotation.set(pitch, yaw, 0);
    m.material.color && fr.mat.color.setRGB(...S.light.card);
    const bl = m.userData.blob; bl.visible = !e.y; bl.position.set(e.x, 0.03, e.z); bl.scale.setScalar(sc * 1.1); bl.rotation.y = yaw;
  });
  for (let i = H.length; i < herd.length; i++) { herd[i].visible = false; herd[i].userData.blob.visible = false; }
  // cards
  const seen = new Set();
  for (const a of S.actors) {
    const DW = a.wide ? 1000 : 600, DH = a.wide ? 1150 : 1000;
    const c = getCard(a.id, DW, DH); seen.add(a.id);
    const key = a.kind + JSON.stringify(a.opts) + (a.outfitKey || "");
    if (key !== c.key) {
      c.key = key;
      c.g.setTransform(1, 0, 0, 1, 0, 0); c.g.clearRect(0, 0, c.cv.width, c.cv.height);
      c.g.setTransform(c.sc, 0, 0, c.sc, 0, 0); c.g.translate((DW - 600) / 2, DH - 1000);
      drawFn[a.kind](new T.Pen(c.g), a);
      c.tex.needsUpdate = true;
    }
    const y = a.y ?? 0;
    c.mesh.position.set(a.pos[0], y + (a.lift || 0), a.pos[1]);
    const s = a.scale || 1;
    let mirror = 1;
    if ((a.kind === "side" || a.kind === "emuS") && a.dir) mirror = a.dir[0] * camR.x + a.dir[1] * camR.z < 0 ? -1 : 1;
    c.mesh.scale.set(s * mirror, s, s);
    c.mesh.rotation.set(0, Math.atan2(camera.position.x - a.pos[0], camera.position.z - a.pos[1]), ((a.roll || 0) * Math.PI) / 180);
    c.mesh.material.color.setRGB(...S.light.card);
    c.pullU.value = a.pull ?? 0.3;
    c.mesh.visible = a.visible !== false;
    c.blob.visible = a.visible !== false && a.blob !== false && !a.lift && !a.y;
    c.blob.position.set(a.pos[0], 0.03, a.pos[1]);
    c.blob.scale.setScalar(s);
    c.blob.rotation.y = c.mesh.rotation.y;
  }
  for (const [id, c] of cards) if (!seen.has(id)) { c.mesh.visible = false; c.blob.visible = false; }
  // fx
  const seenFx = new Set();
  for (const e of (window.NOFX ? [] : S.fx)) {
    const c = getFx(e.id, e.kind); seenFx.add(e.id);
    const key = JSON.stringify([e.t, e.seed, e.col]);
    if (key !== c.key) {
      c.key = key; c.g.setTransform(1, 0, 0, 1, 0, 0); c.g.clearRect(0, 0, c.cv.width, c.cv.height);
      fxDraw[e.kind](new T.Pen(c.g), e); c.tex.needsUpdate = true;
    }
    c.mesh.position.set(...e.pos);
    if (e.flat) { c.mesh.rotation.set(-Math.PI / 2, 0, e.rot || 0); }
    else if (e.yaw !== undefined) { c.mesh.rotation.set(0, e.yaw, 0); }
    else { c.mesh.quaternion.copy(camera.quaternion); if (e.rot) c.mesh.rotateZ(e.rot); }
    c.mesh.scale.set(e.size * (e.mirror ? -1 : 1), e.size, e.size);
    c.mesh.material.opacity = e.alpha ?? 1;
    c.mesh.material.color.setRGB(...(e.kind === "glow" ? [1, 1, 1] : S.light.card));
    c.mesh.visible = true;
  }
  for (const [id, c] of fxCards) if (!seenFx.has(id)) c.mesh.visible = false;
  // clouds drift
  for (const [i, m] of clouds.entries()) { const b = m.userData.base; m.position.set(b[0] + f * 0.25 * (1 + (i % 3) * 0.3), b[1], b[2]); m.quaternion.copy(camera.quaternion); m.material.color.setRGB(...S.light.cloud); }
  sky.position.copy(camera.position);
  if (window.HIDE) scene.traverse((o) => { if (o.isMesh && window.HIDE(o)) o.visible = false; });

  // pass 1: colour
  renderer.shadowMap.enabled = true; renderer.shadowMap.needsUpdate = true;
  renderer.setRenderTarget(rtColor); renderer.setClearColor(0x000000, 1); renderer.clear();
  renderer.render(scene, camera);
  // pass 2: normal + depth (world inked, cards = depth only, everything else hidden)
  const hidden = [], swapped = [];
  scene.traverse((o) => {
    if (!o.isMesh || !o.visible) return;
    if (o.userData.nd) { swapped.push([o, o.material]); o.material = o.userData.nd; }
    else if (world.includes(o)) { swapped.push([o, o.material]); o.material = ndWorld; }
    else { hidden.push(o); o.visible = false; }
  });
  const fog = scene.fog; scene.fog = null; renderer.shadowMap.enabled = false;
  renderer.setRenderTarget(rtND); renderer.setClearColor(0x000000, 0); renderer.clear();
  renderer.render(scene, camera);
  scene.fog = fog;
  for (const [o, m] of swapped) o.material = m;
  for (const o of hidden) o.visible = true;
  // pass 3: ink + grade
  inkMat.uniforms.dbg.value = window.INKDBG ? 1 : 0;
  inkMat.uniforms.flash.value = S.flash || 0; inkMat.uniforms.grainSeed.value = (f * 7.13) % 97.0; inkMat.uniforms.inkK.value = S.inkK ?? 1; inkMat.uniforms.vign.value = S.vign ?? 0.18;
  fsQuad.material = inkMat; renderer.setRenderTarget(rtPost); renderer.render(fsScene, fsCam);
  // pass 4: lens blur -> screen
  dofMat.uniforms.focus.value = S.dof.focus; dofMat.uniforms.cInf.value = window.NODOF ? 0 : S.dof.cInf * PX;
  fsQuad.material = dofMat; renderer.setRenderTarget(null); renderer.render(fsScene, fsCam);
  return canvas.toDataURL("image/jpeg", 0.95);
};
window.TOTAL = TOTAL;
window.dbgND = () => { const out = []; const buf = new Float32Array(4); for (const [x, y] of [[540, 1700], [540, 1200], [540, 900], [540, 700], [300, 300], [800, 1500]]) { renderer.readRenderTargetPixels(rtND, x, y, 1, 1, buf); out.push([x, y, ...Array.from(buf).map((v) => +v.toFixed(3))]); } return JSON.stringify(out); };
window.ready = true;
