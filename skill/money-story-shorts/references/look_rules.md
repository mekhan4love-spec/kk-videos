# Look rules: making the cartoon world feel alive and 3D (merged from the 3d-animator lessons)

These are the rules that turned the flat cartoon kit into the Newton look. Apply all of them on every video.

## Hook and pacing
- Something moves in frame 0. No title card, no still opening. A pop-in (grow in ~0.25 s, squash on landing, spring settle) or a falling object works.
- The first spoken words state the paradox. The picture shows it at the same time.
- Every 2–3 s something new happens on screen (a cut, a reveal, a prop action, a light change). Nothing holds still for 4+ frames.
- Cut on motion, not on stillness. Hold 0.3–0.5 s only at the very end of a camera move.

## Camera
- One curved move per shot (a dolly with a little orbit, a crane-down, a push-in with a 2–4° roll). Never "right then forward".
- Keep one lens family per video: vfov 38–50. Move the camera instead of zooming.
- End shots and the final line on a slow push into the hero object.
- Kicks (7-frame flip-shake) on impacts, 3–5° roll on drama, whip (easeOut, 8–10 f) between places.
- Depth of field on mediums and close-ups, focus on the eyes or the hero prop; wides stay sharp.

## Light (does most of the cinematic work)
- Every location gets a light idea: golden late sun, overcast storm for the crash, night-blue with a warm practical for reflection.
- Practicals you can see: candles, lanterns, glowing screens/boards (colour > 1 so they bloom). Switch them on during the film with a flicker and a sound.
- Light shapes: a window frame or slats between the sun/moon and the set paint stripes; a visible beam plane with dust in it.
- Dust/particles: 200–400 deterministic points drifting 12–40 mm/s (slower looks frozen on a phone), about a third sinking, additive, brighter inside the beam.
- Grade once at the end: slight chromatic fringe at the edges, bloom only above ~0.95, vignette, fine grain. Never crank saturation to fake richness.

## Motion
- Nothing moves linearly unless it's a machine: easeInOut for travel, back-out for pops, spring for landings and wobbles.
- Anticipation → action → overshoot → settle. Squash on landing.
- Things react: a crash knocks papers off a desk, a price spike makes the crowd jump, the candle flickers when the door opens.
- Secondary motion everywhere: cloth, leaves, flags, smoke, dust, coins rolling, idle breathing on every character, blinks.
- Stagger groups by 2–4 frames; never all at once.
- An action starts on its word or 0–3 frames before it. Late feels broken.

## Sound
- Every visible action has a sound (whoosh on camera whips, coin clinks, paper flutter, crowd murmur, thunder on crashes, ting on reveals).
- The music tells the money story: it climbs while the price climbs and stops dead on the crash, then a sparse, lonely motif.
- Effects must live in 1–8 kHz to survive phone speakers; avoid sub-bass-only whooshes.
- Music and SFX sit at -6 dB of the voice (mix.py), and the whole mix ends at -14 LUFS with a -1 dBFS limiter (finish.sh).
- Never speed up or pitch-shift the voice to fit the picture; move the picture.

## Rendering hygiene
- Every frame is a pure function of the frame number: no caches that remember the last frame, no Math.random (use the hash H(i, k)).
- Read the render log: a shader error still renders, just without the effect.
- Re-render only the shot you fixed; never move the audio.
- Check the encoded MP4 (frame count, duration, QA sheet), not the browser.

## Mistakes already made (don't repeat)
- A busy opening where many parts fly in: reads as noise. One simple pop or fall.
- Turning the master up to fix a quiet effect. Fix the effect.
- Captions under the IG buttons. Keep text inside y 220–1480.
- Showing a famous logo, brand mascot or real living person's face. Invent the brand, keep the people historical or generic.
