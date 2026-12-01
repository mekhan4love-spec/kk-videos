// Engine: toon world + ink + grade + lens blur, canvas-drawn character cards. Exposes window.renderFrame(f).
import * as THREE from "three";
import * as T from "./toon.js";
import * as P from "./paint.js";
import { frameState, TOTAL, FIELD, ROAD, FENCES, TREES, HOUSE, TANK, MILL, DAM, BALES, PILE } from "./story.js";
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

// ---------- world ----------
// ground: stubble paddocks everywhere, red dirt road, wheat field as rows of rounded ridges (instanced)
{
  const g = new THREE.PlaneGeometry(3000, 3000, 1, 1); g.rotateX(-Math.PI / 2);
  addW(new THREE.Mesh(g, MAT.stubble), false, true);
}
const rnd = P.rng(77);
// wheat rows: instanced half-buried cylinders along x
const WHEAT = [];
{
  for (let z = FIELD.z0; z <= FIELD.z1; z += FIELD.row) for (let x = FIELD.x0; x < FIELD.x1; x += FIELD.seg) WHEAT.push([x + FIELD.seg / 2, z + (rnd() - 0.5) * 0.12, 0.92 + rnd() * 0.16]);
}
const wheatGeo = new THREE.CylinderGeometry(1, 1, 1, 12, 1, false); wheatGeo.rotateZ(Math.PI / 2);
const wheat = new THREE.InstancedMesh(wheatGeo, MAT.wheat, WHEAT.length);
wheat.castShadow = true; wheat.receiveShadow = true; scene.add(wheat); world.push(wheat);
const stubGeo = new THREE.PlaneGeometry(FIELD.x1 - FIELD.x0 + 2, FIELD.z1 - FIELD.z0 + 2); stubGeo.rotateX(-Math.PI / 2);
{ const m = addW(new THREE.Mesh(stubGeo, MAT.soil), false, true); m.position.set((FIELD.x0 + FIELD.x1) / 2, 0.02, (FIELD.z0 + FIELD.z1) / 2); }
const _m4 = new THREE.Matrix4(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(), _p = new THREE.Vector3();
let wheatKey = null;
const setWheat = (eaten) => {
  const key = JSON.stringify(eaten || []);
  if (key === wheatKey) return; wheatKey = key;
  WHEAT.forEach(([x, z, h], i) => {
    let k = 1;
    for (const [cx, cz, r] of eaten || []) { const d = Math.hypot(x - cx, (z - cz) * 1.2); if (d < r + 1) k = Math.min(k, 0.16 + 0.84 * Math.max(0, (d - r) / 1)); }
    _p.set(x, 0, z); _s.set(FIELD.seg * 1.03, 0.82 * h * k, 0.46); _q.identity();
    _m4.compose(_p, _q, _s); wheat.setMatrixAt(i, _m4);
  });
  wheat.instanceMatrix.needsUpdate = true;
};
setWheat([]);
wheat.computeBoundingSphere();
// fences: posts + two wires
const fence = (pts, step = 3.2) => {
  const geoP = new THREE.CylinderGeometry(0.07, 0.09, 1.3, 6);
  for (let i = 0; i < pts.length - 1; i++) {
    const a = pts[i], b = pts[i + 1], L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(1, Math.round(L / step));
    for (let j = 0; j <= n; j++) { const t = j / n, m = new THREE.Mesh(geoP, MAT.post); m.position.set(a[0] + (b[0] - a[0]) * t, 0.65, a[1] + (b[1] - a[1]) * t); m.rotation.z = (rnd() - 0.5) * 0.08; addW(m); }
    for (const y of [0.62, 1.05]) {
      const w = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, L, 4), MAT.wire);
      w.position.set((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2); w.rotation.z = Math.PI / 2; w.rotation.y = -Math.atan2(b[1] - a[1], b[0] - a[0]);
      addW(w, false, false);
    }
  }
};
for (const f of FENCES) fence(f);
// road ribbon
const ribbon = (pts, w, mat, lift = 0.04) => {
  const curve = new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(p[0], 0, p[1])));
  const L = curve.getLength(), n = Math.max(8, Math.round(L / 2)), pos = [], idx = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n, p = curve.getPointAt(t), d = curve.getTangentAt(t), nx = -d.z, nz = d.x;
    for (const s of [-1, 1]) pos.push(p.x + nx * s * w / 2, lift, p.z + nz * s * w / 2);
    if (i < n) { const a = i * 2; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  return addW(new THREE.Mesh(g, mat), false, true);
};
ribbon(ROAD, 6.5, MAT.road);
const grp = (g) => { g.traverse((o) => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; world.push(o); } }); scene.add(g); return g; };
const box = (w, h, d, mat, x, y, z, g) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); g.add(m); return m; };
const cyl = (r0, r1, h, mat, x, y, z, g, seg = 12) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), mat); m.position.set(x, y, z); g.add(m); return m; };
// gum trees: pale leaning trunks, olive blob canopies
const gum = (x, z, s = 1) => {
  const g = new THREE.Group(), h = 6 * s, lean = (rnd() - 0.5) * 0.3;
  const t = new THREE.Mesh(new THREE.CylinderGeometry(0.18 * s, 0.34 * s, h, 7), MAT.bark); t.position.y = h / 2; t.rotation.z = lean; g.add(t);
  const top = new THREE.Vector3(-Math.sin(lean) * h, Math.cos(lean) * h, 0);
  for (let i = 0; i < 3; i++) { const b2 = new THREE.Mesh(new THREE.CylinderGeometry(0.08 * s, 0.14 * s, 2.6 * s, 6), MAT.bark); const a = i * 2.1 + rnd(); b2.position.copy(top).add(new THREE.Vector3(Math.cos(a) * 0.7 * s, -0.2 * s, Math.sin(a) * 0.7 * s)); b2.rotation.set(Math.sin(a) * 0.6, 0, -Math.cos(a) * 0.6); g.add(b2); }
  for (let i = 0; i < 6; i++) {
    const b = new THREE.Mesh(new THREE.IcosahedronGeometry(s * (1.2 + rnd() * 0.8), 1), rnd() < 0.5 ? MAT.gum : MAT.gum2);
    b.position.copy(top).add(new THREE.Vector3((rnd() - 0.5) * 3.6 * s, (rnd() - 0.2) * 1.6 * s, (rnd() - 0.5) * 3.6 * s)); b.scale.y = 0.62; g.add(b);
  }
  g.position.set(x, 0, z); g.rotation.y = rnd() * 6;
  return grp(g);
};
for (const t of TREES) gum(t[0], t[1], t[2]);
for (let i = 0; i < 90; i++) { const a = rnd() * Math.PI * 2, r = 260 + rnd() * 260; gum(Math.cos(a) * r, Math.sin(a) * r - 40, 1.2 + rnd() * 0.8); }
// low saltbush scrub in the paddocks
for (let i = 0; i < 160; i++) {
  const x = -300 + rnd() * 620, z = -160 + rnd() * 260;
  if (x > FIELD.x0 - 4 && x < FIELD.x1 + 4 && z > FIELD.z0 - 4 && z < FIELD.z1 + 4) continue;
  if (Math.abs(z - 24) < 6 || Math.hypot(x - DAM[0], z - DAM[1]) < DAM[2] + 5 || (x > 110 && x < 320 && z > -50 && z < 10) || (x > -60 && x < -20 && z > 18 && z < 40)) continue;
  const b = new THREE.Mesh(new THREE.IcosahedronGeometry(0.5 + rnd() * 0.6, 1), MAT.bush); b.position.set(x, 0.2, z); b.scale.y = 0.6; addW(b);
}
// farmhouse: weatherboard, corrugated iron roof, veranda; water tank; windmill
{
  const g = new THREE.Group();
  box(10, 3.2, 7, MAT.board, 0, 1.6, 0, g);
  const roof = new THREE.Mesh(new THREE.CylinderGeometry(0.01, 6.2, 2.6, 4, 1), MAT.iron); roof.rotation.y = Math.PI / 4; roof.scale.set(1.25, 1, 0.9); roof.position.y = 4.5; g.add(roof);
  box(10.4, 0.15, 2.6, MAT.iron, 0, 2.95, -4.7, g).rotation.x = -0.18;
  for (const x of [-4.8, -1.6, 1.6, 4.8]) cyl(0.08, 0.08, 2.9, MAT.post, x, 1.45, -5.8, g, 6);
  box(1.1, 2.1, 0.1, MAT.door, 1.2, 1.05, -3.52, g);
  for (const x of [-3, 3.6]) box(1.2, 1.0, 0.1, MAT.win, x, 1.8, -3.52, g);
  box(0.8, 1.6, 0.8, MAT.brick, 3.2, 5.0, 1.5, g);
  g.position.set(HOUSE[0], 0, HOUSE[1]); g.rotation.y = HOUSE[2]; grp(g);
}
{
  const g = new THREE.Group();
  cyl(1.6, 1.6, 2.6, MAT.ironV, 0, 3.6, 0, g, 18); cyl(0.05, 1.7, 0.5, MAT.ironV, 0, 5.15, 0, g, 18);
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) cyl(0.1, 0.1, 2.3, MAT.post, x * 1.1, 1.15, z * 1.1, g, 6);
  box(2.6, 0.15, 2.6, MAT.post, 0, 2.3, 0, g);
  g.position.set(TANK[0], 0, TANK[1]); grp(g);
}
const fan = new THREE.Group();
{
  const g = new THREE.Group(), H = 11;
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const l = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.08, H + 0.4, 5), MAT.mill); l.position.set(x * 0.75, H / 2, z * 0.75); l.rotation.set(-z * 0.065, 0, x * 0.065); g.add(l); }
  for (let y = 2; y < H; y += 2.5) for (const r of [0, 1]) { const w = 1.5 * (1 - y / (H * 2.2)); const b = box(w * 1.0, 0.06, 0.06, MAT.mill, 0, y, 0, g); b.rotation.y = r * Math.PI / 2; b.position.set(r ? 0 : 0, y, r ? 0 : 0); }
  for (let i = 0; i < 16; i++) { const arm = new THREE.Group(), b = new THREE.Mesh(new THREE.BoxGeometry(0.42, 2.2, 0.04), MAT.blade); b.position.set(0, 1.55, 0); b.rotation.y = 0.5; arm.add(b); arm.rotation.z = (i / 16) * Math.PI * 2; fan.add(arm); }
  cyl(0.28, 0.28, 0.4, MAT.mill, 0, 0, 0, fan).rotation.x = Math.PI / 2;
  fan.position.set(0, H + 0.3, 0.6); g.add(fan);
  const vane = box(0.05, 1.0, 2.2, MAT.blade, 0, H + 0.3, -1.6, g); void vane;
  g.position.set(MILL[0], 0, MILL[1]); g.rotation.y = MILL[2]; grp(g);
}
// dam: muddy water disc with a dirt rim
{
  const rim = new THREE.Mesh(new THREE.CylinderGeometry(DAM[2] + 3, DAM[2] + 5, 0.5, 40), MAT.soil); rim.position.set(DAM[0], 0.0, DAM[1]); addW(rim, false, true);
  const w = new THREE.Mesh(new THREE.CircleGeometry(DAM[2], 40), MAT.water); w.rotation.x = -Math.PI / 2; w.position.set(DAM[0], 0.27, DAM[1]); addW(w, false, true);
}
// round hay bales (axis along x) for the ambush
for (const [x, z] of BALES) { const b = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 0.85, 1.35, 16), MAT.hay); b.rotation.z = Math.PI / 2; b.position.set(x, 0.85, z); addW(b); }
// distant hills (low, blue-violet)
for (let i = 0; i < 18; i++) {
  const a = (i / 18) * Math.PI * 2 + rnd() * 0.3, r = 900 + rnd() * 300;
  const m = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10), i % 2 ? MAT.hill : MAT.hill2);
  m.scale.set(160 + rnd() * 180, 26 + rnd() * 34, 90 + rnd() * 80); m.position.set(Math.cos(a) * r, -6, Math.sin(a) * r);
  addW(m, false, false);
}
// army truck (1930s flatbed): faces +x; wheels spin
const truck = new THREE.Group(), wheels = [];
{
  const body = new THREE.Group(); truck.add(body); truck.userData.body = body;
  box(5.2, 0.25, 1.6, MAT.dark, 0, 0.75, 0, body);
  box(1.6, 0.9, 1.5, MAT.olive, 1.9, 1.35, 0, body);
  box(1.2, 1.45, 1.75, MAT.olive, 0.6, 1.62, 0, body);
  box(0.06, 0.55, 1.5, MAT.win, 1.22, 1.95, 0, body);
  box(1.25, 0.08, 1.85, MAT.olive, 0.6, 2.38, 0, body);
  box(2.9, 0.12, 2.0, MAT.wood, -1.45, 1.0, 0, body);
  for (const s of [-1, 1]) { box(2.9, 0.42, 0.08, MAT.wood, -1.45, 1.27, s * 0.98, body); }
  box(0.08, 0.42, 2.0, MAT.wood, -2.88, 1.27, 0, body);
  for (const s of [-1, 1]) { const fd = cyl(0.55, 0.55, 0.42, MAT.olive, 1.9, 0.82, s * 0.86, body, 16); fd.rotation.x = Math.PI / 2; fd.scale.set(1, 1, 1); }
  for (const s of [-1, 1]) cyl(0.16, 0.16, 0.12, MAT.lamp, 2.72, 1.55, s * 0.55, body, 12).rotation.z = Math.PI / 2;
  box(0.12, 0.7, 1.2, MAT.dark, 2.72, 1.2, 0, body);
  for (const [x, s] of [[1.9, -1], [1.9, 1], [-1.9, -1], [-1.9, 1]]) {
    const w = new THREE.Group(); w.position.set(x, 0.55, s * 0.92); truck.add(w);
    const tyre = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 0.32, 16), MAT.tyre); tyre.rotation.x = Math.PI / 2; w.add(tyre);
    const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.26, 0.34, 8), MAT.olive); hub.rotation.x = Math.PI / 2; w.add(hub);
    for (let k = 0; k < 4; k++) { const sp = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.8, 0.35), MAT.olive); sp.rotation.z = (k * Math.PI) / 4; w.add(sp); }
    wheels.push(w);
  }
  grp(truck); truck.visible = false;
}
// Lewis gun on a tripod: barrel along +x, drum magazine on top
const makeGun = () => {
  const g = new THREE.Group(), head = new THREE.Group(); g.add(head); g.userData.head = head;
  head.position.y = 0.95;
  const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.085, 0.085, 0.95, 12), MAT.gun); sh.rotation.z = Math.PI / 2; sh.position.x = 0.35; head.add(sh);
  const bar = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.4, 8), MAT.gun); bar.rotation.z = Math.PI / 2; bar.position.x = 0.98; head.add(bar);
  const rec = box(0.5, 0.15, 0.13, MAT.gun, -0.25, 0, 0, head); void rec;
  const drum = cyl(0.2, 0.2, 0.07, MAT.gunD, -0.12, 0.13, 0, head, 20); void drum;
  cyl(0.05, 0.05, 0.08, MAT.gun, -0.12, 0.18, 0, head, 8);
  const st = box(0.42, 0.14, 0.08, MAT.wood, -0.66, -0.05, 0, head); st.rotation.z = 0.12;
  box(0.08, 0.16, 0.06, MAT.wood, -0.3, -0.13, 0, head);
  for (let i = 0; i < 3; i++) { const a = (i / 3) * Math.PI * 2 + 0.5, l = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.03, 1.05, 6), MAT.gun); l.position.set(Math.cos(a) * 0.3, 0.48, Math.sin(a) * 0.3); l.rotation.set(Math.sin(a) * 0.32, 0, -Math.cos(a) * 0.32); g.add(l); }
  grp(g); g.visible = false;
  return g;
};
const guns = [makeGun(), makeGun()];
// spent .303 casings pile (instanced brass)
const CASE_N = 2600;
const casings = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.045, 0.045, 0.16, 7), MAT.brass, CASE_N);
{
  const r2 = P.rng(9);
  for (let i = 0; i < CASE_N; i++) {
    const t = Math.sqrt(r2()), a = r2() * Math.PI * 2, rr = 2.0 * t, h = 0.75 * (1 - t) ** 1.4 + 0.04;
    _p.set(PILE[0] + Math.cos(a) * rr * 1.2, h * (0.4 + 0.6 * r2()), PILE[1] + Math.sin(a) * rr * 0.9);
    _q.setFromEuler(new THREE.Euler(r2() * 3, r2() * 3, r2() * 3)); _s.set(1, 1, 1);
    _m4.compose(_p, _q, _s); casings.setMatrixAt(i, _m4);
  }
  casings.castShadow = true; casings.receiveShadow = true; casings.computeBoundingSphere(); scene.add(casings); world.push(casings); casings.count = 0;
}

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
  glow: (p) => T.fxGlow(p), spring: (p, s) => T.fxSpring(p, s.t), puffc: (p, s) => T.fxPuffC(p, s.t, s.col), q: (p) => T.fxQ(p), sweat: (p) => T.fxSweat(p), stars: (p, s) => T.fxStars(p, s.t),
};
const FXSIZE = { burst: [500, 500], puff: [300, 300], chips: [400, 400], bird: [200, 100], smoke: [300, 600], glow: [256, 256], spring: [300, 300], puffc: [300, 300], q: [200, 300], sweat: [120, 180], stars: [420, 210] };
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
    lift: { value: new THREE.Vector3(0.02, 0.025, 0.05) }, gain: { value: new THREE.Vector3(1, 1, 1) }, vign: { value: 0.18 }, flash: { value: 0 }, inkK: { value: 1 }, dbg: { value: 0 },
  },
  vertexShader: FSV,
  fragmentShader: `uniform sampler2D tColor; uniform sampler2D tND; uniform vec2 texel; uniform float px; uniform vec3 inkCol; uniform vec3 fogCol;
  uniform float sat; uniform float expo; uniform vec3 lift; uniform vec3 gain; uniform float vign; uniform float flash; uniform float inkK; uniform float dbg; varying vec2 vUv;
  vec3 shoulder(vec3 x){ return mix(x, 0.78 + 0.3 * (1.0 - exp(-(x - 0.78) / 0.3)), step(0.78, x)); }
  void main(){
    vec3 c = texture2D(tColor, vUv).rgb * expo;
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
  inkMat.uniforms.flash.value = S.flash || 0; inkMat.uniforms.inkK.value = S.inkK ?? 1; inkMat.uniforms.vign.value = S.vign ?? 0.18;
  fsQuad.material = inkMat; renderer.setRenderTarget(rtPost); renderer.render(fsScene, fsCam);
  // pass 4: lens blur -> screen
  dofMat.uniforms.focus.value = S.dof.focus; dofMat.uniforms.cInf.value = window.NODOF ? 0 : S.dof.cInf * PX;
  fsQuad.material = dofMat; renderer.setRenderTarget(null); renderer.render(fsScene, fsCam);
  return canvas.toDataURL("image/jpeg", 0.95);
};
window.TOTAL = TOTAL;
window.dbgND = () => { const out = []; const buf = new Float32Array(4); for (const [x, y] of [[540, 1700], [540, 1200], [540, 900], [540, 700], [300, 300], [800, 1500]]) { renderer.readRenderTargetPixels(rtND, x, y, 1, 1, buf); out.push([x, y, ...Array.from(buf).map((v) => +v.toFixed(3))]); } return JSON.stringify(out); };
window.ready = true;
