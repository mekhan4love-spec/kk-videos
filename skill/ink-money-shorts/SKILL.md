---
name: "ink-money-shorts"
description: "Make a Reel for @1minfinance007 in the painterly-ink style (Hetty Green look): choose a true money story, write a suspense script, voice it, animate it, check it and hand it to Buffer. Use for every 1minfinance007 video, manual or scheduled. Replaces money-story-shorts."
---
# Ink Money Shorts — one true money story → one finished Reel

**Look (locked, kk chose it on 22 Dec 2026):** hand-inked characters with thick-thin black outlines, dry-brush purple shadow and orange rim light,
painted purple/orange/gold backgrounds made of visible brush dabs, camera moves that travel *through* things from scene to scene.
1080x1920, 24 fps, characters move on twos, word-by-word captions, `@1minfinance007` pill top-left. Not the older 2.5D cartoon, not neon.
Look at `example_hetty_green/film.mjs` (the full reference film, 24 scenes) before building, and read `chars.mjs`/`props.mjs` there for how custom faces and props are drawn.

## 0. Set up
Repo clone at /home/claude/kk-videos. `bash <skill>/tools/setup.sh ~/v/<id>` makes a project that already runs (`node story.mjs still a.jpg 1 5 20`).
Read `topics_log.md` (repo root) and `<skill>/lessons.md`. Next id = last `inkNN` + 1.

## 1. Learn from the last videos (5 min)
Buffer `list_posts` (channel 6b1e9ccace80d47a499c7135, includeMetrics true, last 14 days). For Reels at least 48 h old note views, average watch seconds ÷ length, shares.
Update `lessons.md`: one line per video + what the winners share. Baseline Dec 2026: ~1,500 views, ~27 s watched, 1–2 shares. Goal: 35 s+ watched, 10+ shares.
Known so far: **one person against a system** held 37–42 s (sheriff vs con man, Pepsi jet, McDonald's scam). **"How this product was invented" held 15–18 s — avoid it.** Most shared ever: "dating is expensive" (31), because it is about the viewer's own life.

## 2. Choose the story
Collect ~10 ideas from at least three places: (a) money stories that got far more views than their channel's normal on YouTube; (b) this week's news matched to an old true story;
(c) books, archives, court records, old newspapers, Smithsonian, NPR Planet Money, Atlas Obscura; (d) more of what lessons.md says is winning.
Score each 0–5: **Hook ×2** (one sentence stops the scroll) · **Share ×2** (who gets it, and why) · Person (one character who badly wants something) · Suspense (must know the ending) · Twist · Freshness · Picture (strong scenes).
Reject anything below 3 on Hook or Share, anything in topics_log.md, and anything with fewer than two good independent sources. US audience, USD. Funny, cheeky, a bit provoking is good; never mean to ordinary people.
Fields kk's viewers care about: love, salary, rent, bosses, family, being cheated, beating the house. Write `facts.md`: every claim → source links.
Living people: never drawn or mocked; use an invented stand-in or tell it through objects. No brand logos or mascots. No politics, nothing graphic, no investment advice. Unsure details are "they say". Money in today's dollars only with a source.

## 3. Script (130–175 words, 55–70 s)
Build it on **Open loop + But/Therefore + Delayed reveal**, ending on a **Plant & Payoff**:
1. **Hook, first 3 s:** the strangest true fact, spoken over a picture that is already moving. No "Did you know", no date first.
2. **Plant:** a small object or line that looks like colour (Hetty's nickel).
3. Scenes join with *but* or *so*, never *and then*. A new small question every 8–10 s. Use a ticking clock or let the viewer see the trap before the character when it fits.
4. **Turn** at ~55–65%: one beat of near-silence just before the biggest number or fact.
5. **Payoff:** the plant returns and changes meaning. Last line short; hold back a name or key fact until here. The last picture matches the first so the Reel loops.
Write five hooks, keep the best. Read it line by line and cut every line a bored viewer would leave on. 8–14-word sentences, words a 12-year-old knows, numbers written as spoken.
One or two short character lines (invented dialogue) make it alive; then the caption must say those parts are dramatized. Never invent a fact.

## 4. Voice (ElevenLabs, model eleven_v4, generations_count 1)
Check `account_get_usage` first. One video costs ~500–700 credits; if fewer than 700 remain use the narrator only, if fewer than 450 use `../money-story-shorts/tools/chatterbox_fallback.py`.
Narrator **Adrian** `eQ3CIG9xw3bKocVQVkg2`; characters e.g. Percival `b1A9OAVD1Yu0SjoFdv4A` (pompous man), Morganna `7NsaqHdLuKNFvEfjpUno` (old woman), or another from creative_list_voices.
One take per voice, that voice's lines in order, a blank line between lines, a few emotion tags like [quietly] [amused]. Download to `el/`.
Write `script.json` (format at the top of voice.py), run `python3 voice.py`. It must report 0–1 doubtful lines; read every printed line. Really wrong words → regenerate that voice once.
Set `gap` by hand: 0.2 flowing, 0.4 beat, 0.8 before a joke lands, 1.2–1.7 for the silence before the big reveal. Wrong caption times → `"caption_times":{"id":[...]}`.

## 5. Scene plan, then build `story.mjs`
Write `plan.md` first: per line → place (real city and era, a landmark or detail that proves it), who, what moves, camera, how it travels into the next scene. **18–26 pictures per minute; something new every 2–3 s. Every story gets its own world, cast, palette accents and props: never reuse another film's sets.** Clothes, faces and skin must fit place and era.
Transitions: into a window, a pupil, a coin, a pocket, through a door, behind a passing object, page flip. Hard cuts only on hits.
`core.mjs` gives: `sequence([[name,start,fn]])`, `M.<line>[0|1]` line times, `talk(tw(t))` mouth, `paint()`/`wall()` painted backgrounds (build once at load), `cam()`, `blurred()` depth of field, `bgimg`, `tint` (light and mood), `shafts`, `glow`, `word()` big numbers, `pop`, `shake`, `flash`, `speed` lines, `papersRain`, `snow`, `rain`, `box`, `disc`, `texo`.
`cast.mjs`: `person(g,{skin,face,hair,hat,must,beard,glasses,old,fem,wear,coat,…,talk,look,brow,eye,mouth,scream,sweat,tilt})`, `figure()` whole body with walk and arm poses, `handHold`, `palm`, `coinX`, `cash`. Give the lead extra hand-drawn touches (jewellery, scar, apron) so they are unmistakable.
`ink.mjs`: `blob` (outlined shape), `ink` (brush line), `dry` (dry-brush texture), `hatch`, `finger`, `mir`. Every prop = blob + dry shadow (purple) + dry rim (orange) + a few ink lines.
Rules learned the hard way:
- `T(g,…)` is the text function. Characters read `tw(t)`, cameras read `t`. Only seeded `hash/noise`, never Math.random.
- Faces fill the frame for emotion; keep them free of coins, papers and captions. Captions sit at y 1390–1480; nothing important there. All key content x 84–996, y 220–1480; big words at y 420–560 and not under the handle.
- Hands come from a body: draw the sleeve to the shoulder or off the frame edge. Pictures that zoom must cover the whole frame at the end.
- Nothing stands still: slow push, breathing tilt, dust, light. Counters show the right label at every value.
- Paint costs load time only; per-frame `dry` with big n is slow. Aim ≤ 130 ms/frame.
Check with `node story.mjs safe s.jpg t1 t2 …` at the middle and at both ends of every scene, **open each sheet with Read**, fix, repeat until every picture is clear without sound. Would someone recognise the place and era? If a scene is generic, rebuild it.

## 6. Sound
`music.py` (`from musiclib import *`) and `sfx.py` (`from sfxlib import *`); see the Hetty files for a complete score. Music follows the story: dread, comedy, build, hit, silence, swell, warm end; change it at every turn. A sound for every visible action, placed on the exact time.
Keep loud hits off spoken words. `python3 music.py && python3 sfx.py && python3 mix.py`.

## 7. Render and quality gate
`bash render.sh <slug>` (~3 min) → every line must say PASS (one masked-word line that is only spelling is fine). Open `qc/sheet.jpg` and 6 full-size frames. Then judge honestly: first frame strong? every scene readable? hands, eyes, text right? story clear with sound off? Fix and render again; never post a film that fails.
Cover: `node story.mjs cover out/cover.jpg`, face + 3–6 big words, all inside y 240–1680.

## 8. Publish
`bash <skill>/tools/publish.sh out/<slug>.mp4 <slug>` → RAW_URL. Slug = `inkNN-main-keywords`.
Buffer org 6b03e37d12564df4efd09834, channel 6b1e9ccace80d47a499c7135: `upload_asset` url → wait for ready (`list_assets`) → `create_post` schedulingType automatic, mode customScheduled, dueAt 18:00 +03:00, assets [{video:{id,metadata:{thumbnailOffset}}}] (ms of the strongest hook frame), metadata.instagram {type:"reel",shouldShareToFeed:true,isAiGenerated:true}. `saveToDraft:false`: kk wants Reels scheduled directly (22 Dec 2026), so the quality gate is the only check before a Reel is public. Confirm with `get_post`.
Caption: line 1 = main keyword + hook (≤125 chars); 2–3 short lines; one question; "Based on a true story. <what is dramatized>."; `Follow @1minfinance007 for 1-minute money stories.`; **max 5 hashtags**, researched that day.
Add the row to `topics_log.md` (id, date, slot 18:00, title, topic key, length, sources, RAW_URL, Buffer id), save `script.json`, `story.mjs`, `music.py`, `sfx.py` in `<skill>/films/<id>/`, commit and push.

## Honest limits
You cannot hear: rely on hear.py, levels and timing, and say so. If a step fails, say where; do not post something broken.
