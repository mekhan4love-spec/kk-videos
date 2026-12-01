# Engine reference (cartoon world + cards + ink + grade)

Everything here is proven on four builds: The Soldier Who Never Left, The Man Who Moved a Mountain,
The War Australia Lost to Birds (Emu War) and Newton and the South Sea Bubble (the engine starter).
Read it before writing a world, a cast or a camera. File names are relative to the project folder.

## 0. What changed with the Newton build (current engine)
- `web/main.js` imports `frameState` from `story.js` (one function returns cam, light, actors, fx, world, flash, vign, dof, shadow).
- Grade (3d-animator rules): chromatic fringe at the edges, 24-tap bloom that only catches values above 0.95
  (`max(c-0.95) * 0.11`), fine film grain from a `grainSeed` uniform (seeded by frame, so renders stay pure functions of f).
- Atmosphere objects: a moon/light beam plane, 320 dust `Points` drifting as a function of f (additive, brighter in the beam),
  a candle `PointLight` with flicker from f, street lanterns, a glowing price board (`CanvasTexture` drawn by `drawBoard(B)` each frame:
  price, up/crash arrow, a live chart line, a counter). Screens/boards set colour > 1 so they bloom.
- Instanced coins (r 0.065) for money bursts; `coinScatter()` helper in story.js.
- Unused emu-war hooks stay as stubs (`setWheat, fan, truck, wheels, guns, casings, CASE_N`) so main.js runs; keep or delete.
- Cast additions: wigs (`wigBehind`, `wigTop`), tricorn (`hatAus2`), vest, coat trim, buttons, cravat, stockings; fx `paper` (300x220),
  `spring`, `puffc`, `q` (question mark), `sweat`, `stars`; `NEWTON` and `TRADER(v)` outfits in castdefs.js.
- `web/words.js` is written by `voice_prep.py`; `web/beats.js` is yours: named beats from words, e.g.
  `import { at, TOTAL } from "./words.js"; export { TOTAL }; export const B = { crash: at("crashed"), s2: at("In") };`

## 1. Shot plan (`work/PLAN.md` before code)
Make one row per shot: frames, words, setting, light, camera move, characters/poses/expressions, effects and SFX cue.
- Frame 0 is already the hook image.
- Usually one shot per phrase. Merge tiny phrases into the next shot.
- Illustrate every sentence literally. Props carry the jokes.
- Vary shot sizes: hook MCU → wide reveal → two-shot → insert close-up on the key object → reaction close-up → environment move for the payoff.
- Use light for beats: day for normal, golden for decline or drama, night-blue for explanation. A time jump gets a 6-frame white flash.
- The twist line gets a sting (music stops, low hit, push-in with roll). The last shot's physical payoff lands on the final word.
- Distances, routes and "before vs after" numbers: use an aerial map view (camera high, pitched ~75° down, the whole route inside the frame width) with a dashed route ribbon that reveals along its length. Red for the long or old way, green for the new way, and repeat the same map angle for the callback.
- Sad beats are never played for laughs: on a fall or an accident, follow the dropped prop (pot, hat, letter) and keep the person out of frame within ~6 frames.
- Keep characters, dress and setting true to the story's place and period (e.g. rural India: dhoti, kurta or vest, gamchha pagri, sari with a head pallu, bare feet, mud houses with khapra tile roofs, palms), and add the outfit fields to the cast file instead of forcing an existing set.

## 2. World (`web/main.js`)
Keep the engine sections: toon materials, ink contract, `add`/`tbox`, sky, lights, cards, render targets/post, `applyLight`, `drawActors`, `swapForNd`, `renderFrame`. Replace the example world between `// ---------- world ----------` and `// ---------- cards ----------`, plus the story parts of `worldState()`.
- Build from primitives with painted canvas textures (`paint.js`: planks, beams, rotten wood, stone, moss/ivy, grass, dirt, plaster, roof tiles, marble, banners, carved text). Write new painters in the same flat-with-dark-seams style.
- Use `tbox` for constant texel density, a 2-step toon gradient, and fog = horizon colour.
- Background: hills (half-buried spheres), mountains (cones + snow caps), cypress/pine trees, distant houses, painted cloud billboards.
- Set pieces (collapses, falls, doors) are pivoted groups driven by 0..1 progress from `worldAt(f)`, with eased and staggered parts.
- Curved diegetic text uses planar UVs. Check it isn't mirrored.

## 3. Cast (`web/cast.js` + `web/castdefs.js` → `web/toon.js`)
- `bodyFrontX(p, outfit, opts)` (and `bodySideX` for profiles) draws on a 600x1000 design canvas with soles at y=975. The card is 2.25 m tall, so 1 unit = 0.00225 m.
- Outfits are plain objects in `castdefs.js` (fields such as top, kurta, short, dhoti, shorts, sari, border, pagri, hair, beard, beardSize, moustache, skin, barefoot, build). Add new ones there, and new garments, headgear and props to `cast.js` in the same style.
- Arm poses: hang, spear, point, up, wave, hip, belly, temple (+swirl), lift, reach (+lift), cheek, shield, cross, thumb.
- Expressions: the toon.ts FACE set plus snore, stubborn, squint. Extend FACE for more.
- Rebuild after edits with `cat web/toonbase.js web/cast.js > web/toon.js`. Render a character test sheet before using new designs.
- Billboards turn on yaw only, get a contact blob and an alpha-tested shadow, and are never inked by the world pass.
- **Card depth pull**: a yaw billboard next to a wall slices into it and the swing or prop disappears inside the rock. Move each card's vertices toward the camera in view space (`mv.xyz *= (d - pull) / d`, which keeps its screen size) in both the colour material and the normal/depth card material: pull ≈ 0.9 m for action cards against walls, 0.3 m otherwise. Pull FX hit points toward the camera by the same amount.
- **Side-view cards need a side camera**: keep |dot(facing, camera right)| ≥ ~0.4, or a profile walking "into" the screen reads wrong. In corridors or cuts, shoot diagonally (~40° off the corridor axis), with the hammer, tool or gaze pointing at screen-right where the target is.
- Wide action poses (a two-handed swing) need a wider card (1000x1150 design units, body centred, soles at DH-25) so the prop never leaves the canvas.
- Build card keys from `q()`-rounded values (so the canvas redraws only on visible change).
- A detached part (e.g. a lifted helmet) is its own card, aligned with `headCenter(seed)`: y = DECK + (partY − hc) × 0.00225.

## 4. Motion: smooth and alive (`web/motion.js`)
- **Cameras**: `camFromKeys(keys, f, {kicks})`. Use smootherstep glides (18-45 f), `easeOut` for reveals and whips, and `path` via-points (Catmull-Rom) for curved moves. Every hold creeps and nothing is static for 4+ frames. Use 3-5° rolls on drama and 7-frame flip-shakes on impacts.
- **Continuity**: prefer continuous moves (pull back from a close-up into the wide, rack focus, crane through the deck, push into an object). Hard cut only on place or time jumps, with a flash.
- **Characters never freeze**: apply `idle(f, seed)` to every card, `blinkAt` blinks, and head bobs on stressed words.
- **Actions**: anticipation → `back` overshoot → `spring` settle. A stamp is a 2-frame dip + dust puff + kick. Laughs are an alternating tilt + bob.
- **Secondary motion**: banner cloth waves, leaves/dust/drips/Zzz effect cards, flowing water. Something always moves.
- **Walks**: `walk()` gives distance + step phase. Feet planted, bob 3-7 %.
- **Lens**: DOF on close-ups and mediums (cInf 8-14 px), focus on the eyes. Wides are sharp. Racks take ~14 f.

## 5. Look check (before the full render)
Render stills at each shot's middle plus the transitions and key actions: `node render.mjs stills/a "5,40,..."` then `python3 sheet.py stills/a stills/sheet_a.jpg`. Look at the sheet and fix these traps:
- **Narrow vertical frame**: horizontal half-width = d·tan(hfov/2), with hfov = 2·atan(tan(vfov/2)·0.5625). At 4 m and fov 40 that is ±0.8 m, so stage characters in depth.
- Railings or posts across faces (camera inside the rail or ~2.5 m up). The camera path through houses, roofs or bushes. Foreground props under ~2 m away. The hero hidden behind a pillar.
- Mirrored text. A detached-part card offset the wrong way.
- Extrude material groups: 0 = caps, 1 = sides+top.
- Missing ink: debug the edge-only output (`window.INKDBG`) and read back the normal/depth target with `readRenderTargetPixels`. Ink width ~5 px near → ~3.2 px far at 1080 (2.5 px is too thin and DOF washes it out). The sky counts as far depth, not a card.
- Camera inside or behind terrain: clamp the camera above `groundAt(x, z) + 1.2`, and check that the line of sight to the hero clears the near slope (a low camera outside a cut or notch is blocked by its lip).
- Groups of 3-4 characters don't fit side by side in a vertical frame: stagger them in depth (front ~5 m, back ~10 m), each within the frame's half-width at its distance, and keep the gag gesture on a fully visible character.
- Repeating ground tiles in wides: fade texture detail to its mip average beyond ~70-320 m. A two-stop blue→peach sky turns purple, so use a three-stop sky (top / mid / horizon).
- Before trusting a framing, project key points through the camera with three.js in Node (`Vector3.project`) to check that everything is inside 0..1.
Send the sheet to the user with a one-line shot summary, then start the full render.

## 6. Sound (`audio.py` → stems → `mix.py`)
Rewrite the cue table for the story; the synths stay. `audio.py` writes only stems (`music.wav`, `sfx.wav`).
- Music: a short march-like loop (kick/snare, plucked bass, brass pad). It stops at the twist line, then a low drone continues.
- SFX on events (in frames/30): whooshes on big moves, thunk on stamps, rumble+crash on collapses, scrape on metal, ting on reveals, sting on the twist, creaks, snap, splash, snore, leaves, water ambience.
- Run both inside the project's `audio/` folder: `python3 audio.py ../voice.mp3 .`, then `python3 mix.py ../voice.mp3 music.wav sfx.wav mix.wav` (`finish.sh` reads `audio/mix.wav`). It sets music to exactly 50 % of the voice's gated RMS (−6 dB) and SFX to 50 % with peaks capped at 0.7× the voice peak. It prints the measured levels: confirm music shows −6.0 dB vs voice and SFX is at or below that.
- Lock picture timing before making sound. Any timing change means re-running audio.py and mix.py.
- Continuous beds (wind, ambience) dominate the SFX stem's gated loudness. Keep them low so the hits carry; after the peak cap, SFX landing at −6 to −8 dB vs voice is right. Big hits (crashes, breakthroughs) are layered: steel tink + rock crack + low thump + debris rattle.

## 7. Render + finish
- Run `node render.mjs frames "0-<N-1>"` with Bash `run_in_background`, inside a retry loop (`for i in 1 2 3 4 5 6; do RESUME=1 node render.mjs ... && break; done`), because the environment can restart mid-render. Stay in the turn until it finishes with foreground waits of ≤10 minutes that print the frame count and any errors. `RESUME=1` continues after an interruption. Don't run heavy Python at the same time on small machines. After fixing one shot, delete or overwrite only that frame range and re-render it.
- Story edits made while the render runs only reach frames rendered after a restart, so re-render the edited shot's range afterwards.
- Run `bash finish.sh "Title"`. It applies one linear gain to about −14 LUFS plus a −1 dBFS peak limiter, encodes H.264 CRF 17 + AAC (`-preset veryfast`), runs freeze/black and loudness QA, and writes `out/qa_sheet.jpg`. Look at the sheet. Frozen spans ≥0.4 s or black frames need a fix: the usual cause is a camera that settles after an event (a prop lands, the shot holds), so add a creeping push to the end of that shot and re-render only its frames. Cap white flashes at ~0.9 so no frame is pure white.
- Deliver the MP4 with SendUserFile and a few lines on what each shot shows. Offer captions, tweaks, or the next idea from the list.

## Second worked example: Emu War (`examples/emu_war/`)
Copy its `web/main.js`, `web/story.js`, `web/castdefs.js` and `audio/audio.py` over a fresh project to see a full non-Mountain-Man build. What it adds:
- **Animals as cards:** `emuSideX` (stand / walk / run / peck / sit, legs bend backwards, shaggy body) and `emuFrontX` (front close-ups, run cycle, helmet or cap) in `cast.js`. New animals follow the same pattern: own design function on the 600x1000 canvas, soles at 975, `kind: "emuS"` / `"emuF"` style keys in `drawFn`.
- **Herds:** many animals share ~20 pre-drawn frames (walk/run phases, peck, stand, sit). `story.js` returns `herd: [{x, z, dx, dz, fr, s}]`; `herdTilt` 0..1 leans them toward a high aerial camera so they don't look paper-thin.
- **Headgear and poses:** `hat: "slouch" | "peaked" | "akubra"`, long `pants` + `puttee` + `boots`, arm poses `salute`, `flag` (with `wave`), `binoc`, `carry`, `lift`, `wipe`; faces `talk`, `talk2`, `proud`, `tired`.
- **Props in 3D:** instanced wheat rows that shrink where eaten (`eaten: [[x, z, r]]`), a truck with spinning wheels and bounce, tripod machine guns that can ride on the truck, an instanced pile of spent casings, a dam, hay bales, gum trees, a windmill.
- **Sound:** march snare + tuba + fife that keeps getting deflated (sad trombone, tuba slide), gunshot, ricochet, spring boing, engine and backfire, emu booms, pecking and munching.

## Lessons from the Emu War build
- An `InstancedMesh` whose count starts at 0 gets an empty bounding sphere and is culled forever: call `computeBoundingSphere()` while the full count is set (or turn `frustumCulled` off for small ones). Never leave a big instanced field unculled: it doubles render time.
- Instanced meshes need the instancing-aware triplanar and normal/depth shaders (now in the kit's `main.js`).
- Rows or segments of a crop must overlap (scale ≥ 1.0 × spacing) or they read as separate loaves.
- Painted clouds can show sky through gaps between blobs in close shots: the kit's `cloudCanvas` now fills them.
- Cards placed behind cover (soldiers behind bales) need their `y` raised so the eyes clear the cover from the camera height; check with stills.
- Render speed on CPU: ~2–5 s per frame (heavy wheat + depth of field ≈ 5 s, simple shots ≈ 2 s). A 44 s short took ~55 min. Tell the user before starting.

## Engine gotchas (kept in the kit; keep them if rebuilding)
- `#include <fog_vertex>` / `<fog_fragment>` go on their own lines.
- The final pass writes `linearToOutputTexel(...)` (render targets are linear HalfFloat).
- The normal+depth pass swaps materials per mesh: world → normal/depth, cards → alpha-tested mask (rgb 0, a = depth), blobs/clouds/sky hidden, water → flat normal. Fog and shadows are off during it.
- Ink goes on the near side of depth jumps only. Creases come from the normal dot. Card neighbours are skipped. Ink fades at ~140-520 m.
- DOF: 48 taps with a per-sample CoC test (no foreground bleed).
- The sun comes from az/el per light preset. The shadow camera is centred on each shot's action.
- The normal/depth target is FloatType RGBA, cleared to alpha 0, and every shader reads alpha ≤ 0 as far (1e5): clear values above 1 are not reliable.
- Near-side depth ink uses the second difference of 1/z along 4 directions (exactly 0 on any plane, so no false lines on grazing ground), with diagonal steps counted at √2 distance.
- Card pull is applied in both the colour pass and the normal/depth card pass, so DOF and ink agree with what is drawn.
- MeshToonMaterial ignores `flatShading`; use non-indexed polyhedra (Dodecahedron/Icosahedron detail 0) for faceted rocks.
- Triplanar toon: inject world position and normal at `worldpos_vertex`, replace `map_fragment`, and give the material its own `customProgramCacheKey`.

## Architecture (reference for editing the kit)
- `web/index.html` loads `main.js` (ES module) over a local HTTP server.
- `main.js`: renderer, toon materials, world, cards (1200x2000 CanvasTexture planes, origin at soles), passes colour (RT samples 4) → normal/depth → ink+grade (saturation, gain/lift, vignette, flash) → DOF to screen. It exposes `window.renderFrame(f)` and `window.ready`.
- `story.js` exports SHOTS, `shotAt`, `camAt`, `dofAt`, LIGHTS/`lightFor`, `worldAt`, `actorsAt(f, T)`, `fxAt(f, T)`. All are pure functions of the frame.
- `render.mjs`: Playwright → `renderFrame(f)` → `toDataURL('image/jpeg', .95)` → `frames/f0000.jpg`.
- `mix.py`: gated-RMS level lock (music and SFX at 50 % of the voice). `finish.sh`: linear loudness gain, limiter, encode, QA.
- Characters: the Pen API from mromidev/claude-animated-shorts `templates/bridge/toon.ts`, extended in the same module scope by the cast file.