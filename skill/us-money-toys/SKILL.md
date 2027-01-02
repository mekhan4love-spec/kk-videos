---
name: "us-money-toys"
description: "Make the daily Reel for @1minfinance007 (US audience, English, USD) in the 3D-toys-on-a-giant-bank-note style: one real American money rule or number that touches the viewer's own wallet, colour = yours, grey engraving = the bank's. Research, script, ElevenLabs voice, animate, check, publish to Buffer."
---
# US Money Toys: one American money rule -> one finished Reel (@1minfinance007)

Built 31 Dec 2026 from the method of `skill/ekminute-paisa` (never edit that folder) and made 100% American.
The scheduled task's own prompt always wins over this file. Read `lessons.md` here and `topics_log.md` (repo root) first. Never repeat a topic.

**The look (locked).** Little 3D toys on a giant invented green-grey "certificate" (never a copy of a real dollar bill, no portrait, no seal).
*What you own is in full colour. What the bank owns, what is unpaid, what is false, is grey-green engraving ink.* Things change from one to the other when the truth changes.
**Cast** (`engine/chars.py`, all with US clothes): Jake Parker (red tee, blue cap, jeans, `jake`), Mia Parker (yellow top, ponytail, `mia`), loan officer in a grey suit and tie (`officer`, always ink), neighbours Sam (green flannel, `sam`) and Rosa (purple hoodie, `rosa`). Add new people as new `STY` entries; vary skin tones, hair and body shapes. Hats: `cap`, `pony`, `bun`, `hair`, `bald`. Shirt options: `collar`, `hem=0`, `placket`.

## 0. Set up (2 min)
`bash skill/us-money-toys/tools/setup.sh /home/claude/us` copies and compiles the engine and the example film `whose`. All commands below run in /home/claude/us.
`bash still.sh whose st/a.jpg 0 9 15 25 40 52` then Read st/a.jpg. Read `examples/whose/film.py`, `score.py`, `spec.py`: that is the complete pattern. `kit.py` has the shared helpers, `usets.py` the American sets.

## What is American in the engine (do not bring the Indian parts back)
- `house.py`: doll's house 16 x 25 with the front cut away. Bathroom (tub + shower curtain, vanity + mirror, low toilet, small floor tiles), bedroom (high bed, headboard, two nightstands with lamps, dresser, carpet), kitchen (white shaker cabinets, quartz top, range + hood, dishwasher, double-door fridge, island + stools, coffee maker, sink under a window), living room (gray sectional, stone fireplace + mantel + TV, oak planks, rug, floor lamp), six-panel front door, white sash windows, US duplex outlets.
- `e.c` floors (material 20) per room: bath tile, kitchen porcelain, bedroom carpet, living-room oak planks. Ink colours are green / slate / olive (US engraving), not purple.
- Ownership order of floor tiles (`base._order`): bathroom 50 (toilet corner first), kitchen 72, bedroom 110, living room 168 = 400. `owned=23` leaves half the bathroom.
- `usets.py` health props (us03): `hoop()`, `ball()`, `gauge()` meter, `hospital()`, `exam_table()`, `confetti()`, `brace()`, `hat()`; doctor `drb` in chars.
- `usets.py`: `suburb()` (lap siding, shingle roof, porch with columns + railing, black shutters, attached garage, chimney), `yard()` (lawn, sidewalk, asphalt street with yellow centre line, driveway), `mailbox()`, `suv()`, `check()` (invented personal check), plus `sign()`/`decal()` from kit for lettering (SOLD sign, statements).
- Money: `ov.usd()` ($320,000; `inr` is an alias that now prints dollars), `chars.rupee()` now draws a dollar sign (alias `dollar`).
- `snd.py`: kick, snare, finger snaps, hats, e-piano chords (`marim`), clean guitar pluck (`pluck`), synth bass, tuba "wah wah". `groove()` is light funk-pop. No tabla, tumbi, shehnai.
- `hear.py` language 'en'. End card: "1 Minute Finance / @1minfinance007".

## 1. Topic (web, at most 20 calls)
What Americans feel in their own wallet this week. Score 0-5: Hook x2, Touches my own money x2, hidden rule/number, something to do today, freshness, can be shown with objects. Nothing under 3 on the first two.
US sources only (Freddie Mac, Fed, CFPB, FTC, IRS, FDIC, BLS, Census, NAR, ED, or two good US papers). `facts.md` with links. Every sum in Python (`sums.py`), assumptions on the end card. Say on screen when a rule differs by state. No advice to buy/sell, no party politics, no real private person, no real company names or logos.

## 2. Script (English, 45-65 s)
Hard dollar number + unfair moment already moving in frame 0 (with its caption); open loop by 12 s, kept on screen by `chip()` until paid; a new small question every 8-10 s; the sum shown slowly with real objects (coins with "1 COIN = $X"); the promise paid in full with one thing to do today; last line says exactly who to send it to. Hook must be literally true. Write five hooks, keep the best.
Character lines may be spoken by the narrator while the character's speech bubble (`bubble()`) shows the words: this saved the whole budget on us01.

## 3. Voice (ElevenLabs eleven_v4, one take, generations_count 1)
Narrator Adrian `eQ3CIG9xw3bKocVQVkg2`, loan officer Callum `N2lVS1w4EtoT3dr4eOWO`, Jake Toni `1SqpcpYtkf66sVj4eNEv`. Cost 1 credit per character (confirmed 1 Jan 2027: 557 chars = 557 credits; the estimate_only figure is the real charge). If the share is below the narrator's character count, use `skill/money-story-shorts/tools/chatterbox_fallback.py` (see lessons: setuptools<81, merge one-word sentences). `account_get_usage` first; daily share = credits left / days to reset. Count characters in Python before generating; `estimate_only` is free.
Download from `content_url` (elevenlabsusercontent.com works; storage.googleapis.com is blocked), `ffmpeg -ac 1 -ar 48000 vo/n.wav`, `python3 hear.py whose/vo/n.wav` and compare every word.

## 4-5. Timeline and film
`spec.py`: SRC, WHO, RATE (1.0 suits Adrian in English), SEQ (cut the take into lines with gaps for jokes), NOTE (words on the certificate), COVER. `film.py`: S scene starts from `T()`, CAPS, scene(), overlay(), frame().
Camera rules learned on us01: the frame is narrow (9:16). Two people + props on the note need the camera about 35-45 units away at fov 32-38; inside the house use ~(8,40,60)->(8,0,12) fov 35 for the whole house, ~(12,17,31)->(12,1,10.5) kitchen, ~(4.5,13,38)->(4.3,1,20) bedroom, ~(12.7,15,39)->(13.2,1,20) bathroom. Keep people inside x of the target +-4.5 at those distances. A camera target with a HIGHER y moves objects LOWER in the frame.
`lie()` in the example lays a person on a bed; `sector()` makes a pie slice; `sit()` sits someone on the toilet (seat y ~1.0).
Every decal must be passed with `D=D` in the final `bigd()` call (forgot it once: the SOLD sign was blank).
Pills/labels on a cream object get lost: put them above the object.

## 6. Sound
`bash sound.sh whose`: voice must be 9 dB above music and effects in every scene. The mixer lifts quiet music (gain up to 3.2x), so halving a groove level gains only ~2-3 dB; cut sparse scenes (pauses, short last scene) harder.

## 7. Render, check, publish
`timeout 590 bash keep.sh whose 540` again and again (2 renderers, ~38 pieces of 45 frames, ~30-40 min for 56 s). `bash finish.sh whose <Name>`: every line PASS, open the sheets, look at full frames (`FILM=whose python3 fr.py st/f 12.5 30`), `python3 hear.py whose/au/hear.wav`.
Then publish with `skill/ink-money-shorts/tools/publish.sh <mp4> usNN-main-keywords` and schedule in Buffer as the task prompt says. Save the film's `film.py`, `score.py`, `spec.py`, `facts.md` into `examples/<film>/` here.

## "Is everything American?" check (do it on the stills every film)
House/rooms/objects, windows, outlets, cars (right-hand traffic, left-hand drive), mail, signs, clothes, names, words (monthly payment, principal, escrow, closing costs; never EMI, tenure, lakh, crore, RBI, FD, UPI, uncle), dates month/day, miles/sq ft/°F, music. Fix anything an American would call "not from here".
