---
name: "money-story-shorts"
description: "Autopilot for @1minfinance007: research a true money story, write the script, voice it with ElevenLabs, animate it as a 2.5D cartoon Reel (9:16, captions, music, SFX), host it on GitHub and schedule it on Instagram with Metricool. Use for any 1minfinance007 video, a manual run, or the daily scheduled runs."
---

# Money Story Shorts — topic → script → voice → animated Reel → posted

One run makes **one** finished Reel for Instagram **@1minfinance007** (economics and money stories, international
audience, prices in USD) and schedules it. Two scheduled runs a day (slot A posts 17:00, slot B 21:00, Asia/Riyadh — tuned for US/UK/India).

The look is locked: flat 2D bean-head cartoon characters (canvas "cards") inside a lit 3D toon world with black ink
outlines, painted textures, depth of field, bloom, grain and gliding curved cameras — the Newton / Emu War look.
**Not** neon paper-craft. 1080x1920, 30 fps, word-by-word captions in the safe zone, @1minfinance007 handle top-left.

This skill merges three: the cartoon-audio-short engine (world, cast, motion, audio), the 3d-animator look rules
(light, atmosphere, camera, hook) and the publishing pipeline (ElevenLabs, GitHub hosting, Metricool).

## Files
- `engine/` — the working Newton build (web/ three.js engine + cast, render.mjs, finish.sh, audio synths and mix).
- `tools/setup.sh` new project · `tools/voice_prep.py` voice → voice.wav + word frames + captions ·
  `tools/captions.py` burn captions · `tools/publish.sh` GitHub hosting → raw URL · `tools/chatterbox_fallback.py` free voice.
- `references/engine.md` — how to write worlds, cast, cameras, sound; every engine gotcha. **Read before Stage 5.**
- `references/look_rules.md` — the alive-and-3D rules. **Read before Stage 5.**
- `references/seo_posting.md` — Metricool payload, caption formula, hashtags, times. **Read before Stage 9.**
- `examples/newton` (the engine starter, 8 shots: orchard, London alley with a live price board, crash, candle-lit study),
  `examples/emu_war` (14 shots, herds, truck, instanced crops), `examples/mountain_man` (plan + script).
- `data/topic_bank.md` — vetted starting points. `data/topics_log.md` — seed of the log (live copy lives in the hosting repo).
- `references/3d-animator/` — the original 3d-animator skill, if present (only in the user's private copy).

## Hard rules
- **Facts:** every claim in the script is checked against 2+ independent reputable sources found this run. Disputed or
  legendary details are said as "is said to", "legend says". Money figures: give USD, and say "in today's money" only with a source.
- **People:** historical figures may appear as cartoon characters. Living people are never drawn as characters or mocked; tell
  their story with generic cards. No real brand logos or mascots (invent the bank/company sign). Nothing graphic, no politics,
  no investment advice (stories and lessons only; never "buy X").
- **No repeats:** the topic key must not be in `topics_log.md`, and not the same era + theme as the last 3 videos.
- **Voice is never sped up or pitch-shifted.** Only silences are shortened (voice_prep.py). The picture is timed to the voice.
- **Captions inside the safe zone** (x 84–996, y 220–1480). Handle `@1minfinance007` at (84, 236).
- **Quality gate before posting:** finish.sh shows no freeze ≥ 0.4 s and no black frames, loudness −14 ±1 LUFS, frame count =
  voice length × 30, captions match the script. If the gate fails and can't be fixed in time, do **not** post — report it.
- **Hosting is always GitHub** (`mekhan4love-spec/kk-videos`, `videos/`, raw.githubusercontent.com link). Never use temp file hosts.
- Instagram AI label on (`isAiGenerated: true`).

## Autopilot run (scheduled or "make today's video")
Work straight through without questions. Keep a task list. Time budget for a ~60 s video: research 10 min, script 5,
voice 5, build 40–60, stills 10, render ~90 (3 s/frame on 2 CPUs), audio/captions/finish 10, publish 5 ≈ **3 h**.

### Stage 0 — Workspace
1. Hosting repo: if `/home/claude/kk-videos` is missing, call `add_repo` (owner `mekhan4love-spec`, repo `kk-videos`,
   access `push`), run the clone command it returns into `/home/claude/kk-videos`, then `register_repo_root`.
   `git pull` if it exists. The repo holds `skill/money-story-shorts/` (this skill) and `topics_log.md`.
2. Read `topics_log.md` (repo root). Slot: from the run prompt (A = 17:00, B = 21:00). Next id = last `finNN` + 1.
3. `bash <skill>/tools/setup.sh ~/shorts/<id>-<slug-later>` can wait until the topic is picked (Stage 3).

### Stage 1 — Find the best topic of the day
Search widely, then pick one. At least 6 searches across these, in parallel:
- **Great books** (find a specific, surprising anecdote inside them): Mackay *Extraordinary Popular Delusions* (1841),
  Chancellor *Devil Take the Hindmost*, Ferguson *The Ascent of Money*, Kindleberger *Manias, Panics and Crashes*,
  Lowenstein *When Genius Failed*, Housel *The Psychology of Money*, Bernstein *Against the Gods*, Lefèvre *Reminiscences of a
  Stock Operator*, Fergusson *When Money Dies*, Graeber *Debt*, Harford *The Undercover Economist* / *50 Things That Made the
  Modern Economy*, Ahamed *Lords of Finance*, Taleb *Fooled by Randomness*, Galbraith *The Great Crash 1929*.
- **Hidden sources:** Federal Reserve History essays, NBER working papers with odd titles, central-bank museum pages
  (Bank of England Museum, Banque de France, Deutsche Bundesbank Money Museum), Smithsonian Magazine, BBC Future /
  BBC Worklife, Atlas Obscura, Priceonomics, NPR Planet Money, *The Economist* obituaries, Library of Congress, Wikipedia
  "List of …" pages (hyperinflations, bubbles, frauds, bank runs, coins), Reddit r/AskHistorians answers with citations.
- **What's trending now:** one search for this week's money news (a crash, a record price, a new law) that a historical
  story can mirror ("Bitcoin record → Tulip mania"). Trending + timeless performs best.
- `data/topic_bank.md` as a fallback.
Score 3–6 candidates 0–5 on: **hook** (paradox in one line), **money lesson** a viewer can use, **visual set-pieces**
(2–3 big moments the engine can build: crowds, a crash, a chase, a reveal), **verifiability** (2+ solid sources),
**freshness** (not in the log, not overdone on Reels), **buildability** (sets from primitives + cards in < 1 h).
Pick the top total; ties → the one with the better twist. Record the 2+ source URLs.

### Stage 2 — Script
Narration only, no stage directions. Formula:
1. **Hook** (first sentence, ≤ 10 words, no setup): the paradox as fact. *"Isaac Newton discovered gravity. Then gravity discovered his wallet."*
2. **Setting** (1–2 lines): when, where, who, one concrete detail, with the main SEO keyword spoken.
3. **Escalation** (3–5 beats, each bigger): numbers in USD, a crowd, doubt, greed.
4. **Pivot** ("But…", "Then…"): the mechanism or the turn, with an everyday analogy.
5. **Twist / payoff** (last line, short, ironic) — ideally loops back to the hook so the Reel replays.
6. **Lesson** in ≤ 1 line inside the twist or right before it (never preachy).
Plain spoken English, contractions, 8–15-word sentences, numbers as digits only for years ("1720").
**Length:** the Adrian voice runs ≈ 2.9 words/s after tightening. Default **130–175 words (45–60 s)**. Go longer only when
the story truly needs it: up to ~290 words (100 s); never above 190 s. Every extra second costs ~1.5 min of render.
Write `script.txt` (one paragraph) and `work/facts.md` (each claim → source URL).

### Stage 3 — Voice (ElevenLabs first)
1. Project: `bash <skill>/tools/setup.sh ~/shorts/<id>-<slug>` (slug from the title, e.g. `fin02-tulip-mania`).
2. `creative_generate_speech` with voice_id **`eQ3CIG9xw3bKocVQVkg2`** ("Adrian – Cinematic History Storyteller"), model
   **`eleven_v4`**, the script text, **one** take (leave generations_count at its default). Don't poll; then call
   `creative_get_generations` once for the new generation and download its `full_res_url` with
   `curl -sL "<url>" -o el/take.mp3`. If the take misreads a word (checked in step 3), regenerate once only.
3. `python3 voice_prep.py el/take.mp3 script.txt .` → `voice.wav` (pauses ≤ 0.30 s, 0.50 s before the twist),
   `web/words.js`, `work/words.json`, `work/captions.json`. Compare the printed "whisper heard" line with the script:
   a missing/misread word = regenerate once.
4. **Fallback** (connector missing, error, or credits out): `tools/chatterbox_fallback.py` (setup in its header) →
   `el/take.wav` → step 3. Note it in the run report. Never use Spark-TTS (non-commercial licence).

### Stage 4 — Shot plan
`work/PLAN.md`: one row per shot with frames (from `web/words.js`), words, set, light, the one curved camera move,
characters/poses/faces, props that move, FX, SFX. 6–14 shots for 45–60 s (a new picture every 2–4 s).
Frame 0 already moves (the hook). Escalation = brighter/busier; crash = storm light, music stops, kick + roll;
reflection = night with a warm practical; twist = slow push into the hero prop on the last word.
Write `web/beats.js`: `import { at, S, TOTAL } from "./words.js"; export { TOTAL }; export const B = { s1: S[1], crash: at("crashed"), ... };`

### Stage 5 — Build (read references/engine.md and look_rules.md first)
- Start from the Newton starter in `web/` (it runs as-is). Replace the world between `// ---------- world ----------` and
  `// ---------- sky + clouds ----------` in `main.js`, `worldUpdate`, and the shots in `story.js`. Reuse sets from the
  examples when the era fits (London alley, study, orchard, wheat plains, town, exchange floor with a price board).
- Cast: outfits in `castdefs.js`; new garments/props/poses in `cast.js` in the same style; then `cat web/toonbase.js web/cast.js > web/toon.js`.
  Period-true clothes and sets (1600s Amsterdam ≠ 1920s Berlin). Money moments: coins, bills, price boards, ledgers, charts.
- Every location gets: a light idea, a practical light, moving atmosphere (dust/smoke/leaves/papers), idle motion on every card.

### Stage 6 — Look check
`node render.mjs stills/a "<mid-frame of each shot>,<key actions>"` → `python3 sheet.py stills/a stills/sheet_a.jpg` →
open the sheet with Read and fix (framing in the narrow frame, faces hidden, mirrored text, missing ink, empty sky gaps,
captions area y 1290–1480 kept clear of key action). Max 3 rounds. In an attended run, send the sheet to the user.

### Stage 7 — Render
Background with a retry loop, then wait with Monitor/until loops (no foreground sleep):
`for i in 1 2 3 4 5 6; do RESUME=1 node render.mjs frames_raw "0-$((TOTAL-1))" && break; done > render.log 2>&1`
Check `ls frames_raw | wc -l` = TOTAL and grep the log for `Shader Error`/`pageerror`.

### Stage 8 — Sound, captions, finish
- `cd audio`; adapt `audio.py` (keep the synths; rewrite the music and SFX cue tables; load beats with
  `from beats_load import load_beats; B, TOTAL, W = load_beats("../web")`). Music follows the money: climbs with the
  price, stops dead on the crash, sparse motif after. A sound for every visible action.
  `python3 audio.py ../voice.wav . && python3 mix.py ../voice.wav music.wav sfx.wav mix.wav` (music/SFX −6 dB under voice).
- `python3 captions.py frames_raw frames work/captions.json`
- `bash finish.sh "<Title>"` → `out/<Title>.mp4` at −14 LUFS + QA. Open `out/qa_sheet.jpg`. Apply the quality gate.

### Stage 9 — Publish (read references/seo_posting.md)
1. `bash <skill>/tools/publish.sh "out/<Title>.mp4" <id>-<seo-keywords> /home/claude/kk-videos` → `RAW_URL`.
2. Research hashtags (one quick search for what's active in finance/money Reels this week), write the caption, alt text,
   YouTube title + description.
3. Post time: the slot time (A 20:00 / B 03:00 Riyadh); if < 20 min away or past → now + 20 min. Check
   Buffer `list_posts` so no two Reels are within 3 h.
4. Schedule with **Buffer** (channelId 6b1e9ccace80d47a499c7135, Reel, isAiGenerated true) as in references/seo_posting.md. Metricool is no longer used (account limit).
5. Append the row to `topics_log.md` in the repo, commit as kk and push.

### Stage 10 — Report
`SendUserMessage` with: title, length, post time, topic sources, the full caption + hashtags + alt text, YouTube title +
description, the raw link, Buffer post id, and any fallback used. `SendUserFile` the final MP4 (status proactive).
If the run failed, say at which stage and what's left (the video stays in the repo/project for a manual post).

## Manual mode (the user is chatting)
Same stages, but: offer the top 3 topics with scores and let them pick; show the script before voicing; send the stills
sheet before the long render; ask before posting unless they said "post it".

## Costs and limits (tell the user when relevant)
- ElevenLabs eleven_v4 ≈ 1 credit per character: a 60 s script ≈ 900–1,000 credits; 2 videos/day ≈ 55–60k credits/month
  (Starter 30k is not enough; Creator 100k is). When credits run out, the Chatterbox fallback takes over.
- CPU render ≈ 3 s/frame: 45 s ≈ 70 min, 60 s ≈ 90 min, 100 s ≈ 2.5 h.
- GitHub file limit 100 MB; publish.sh keeps upload copies under 47 MB.
