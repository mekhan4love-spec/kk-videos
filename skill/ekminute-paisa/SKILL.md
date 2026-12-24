---
name: "ekminute-paisa"
description: "Make a finished Reel for the Instagram page @ekminute.paisa (Ek Minute Paisa): research a trending Indian money topic, write a Hindi curiosity script, voice it, animate it in the page's ink-versus-colour 3D toy style, check it, put it on GitHub with links and captions."
---
# Ek Minute Paisa: one Indian money rule -> one finished Reel

**What the page is.** Hindi narration, **English subtitles only**, Indian viewers, rupees. One real rule or number that touches the viewer's own home loan, gold, salary, insurance, bank account. kk liked the narrator's voice, the opening hook and the animation of the first film; keep those three.
**The look (locked).** Little 3D toys on a giant bank note. *What you own is in full colour. What the bank owns, what is unpaid, what is false, is grey engraving ink on paper.* Things change from one to the other when the truth changes. That is the page's own idea: use it in every film.
**Cast.** Raju (blue kurta, the viewer), Bank Babu (always ink), the rupee-coin mascot (guide), Maa, wife, kid, dadi, old Raju (`rajuo`). New films may add people and must add new props.

## 0. Set up (2 min)
Repo at /home/claude/kk-videos. `bash skill/ekminute-paisa/tools/setup.sh /home/claude/paisa` compiles the renderer and copies the engine and three example films. All commands below run in /home/claude/paisa.
Read `topics_log.md` and `lessons.md` in this skill folder. Never repeat a topic.
Look at the examples first: `bash still.sh gold st/a.jpg 1 9 20 30 40 60` then open st/a.jpg with Read. Read all of `examples/khisak/film.py` + `score.py` + `spec.py`: that is the complete pattern. `engine/kit.py` holds every helper.

## 1. Topic (web, at most 20 calls)
Find what Indians are worried about with money **this week**: RBI, repo rate, EMI, gold, UPI, insurance, EPF, tax dates, credit cards, rent, school fees, new rules with a start date. Check YouTube search results for recent Shorts with far more views than usual; a topic everybody covers with tiny views is dead.
Score 0-5: Hook x2 (one sentence stops the thumb) - Touches my own money x2 - Hidden rule or number people do not know - Something to do today - Freshness - Can be shown with objects. Nothing under 3 on the first two.
Facts: official source (RBI, IRDAI, SEBI, EPFO, tax department) or two good newspapers for every claim. Write `facts.md` with links. Do every sum in Python. If the rule has conditions, put them in the film or on the end card. No advice to buy or sell anything, no politics, no real bank's name or logo, no real person.

## 2. Script (Hindi, 55-80 s, 150-200 words)
1. **Hook, 0-3 s:** something unfair happens to a person like the viewer, with a number. ("Maa ke kangan girvi rakhe. Ek bhi kist miss nahi hui. Phir bhi...")
2. **Open loop, by 12 s:** promise one exact thing at the end ("is kahani ke aakhir mein ek rule hai jisme bank tumhe roz 5,000 dega"). A small chip stays on screen until it is paid.
3. A small second question every 8-10 s. Join lines with *par* or *isliye*, never *aur phir*.
4. The sum, slowly, one number at a time, each number shown as real coins.
5. **Pay the promise in full**, with one line to copy, a date or a number to save.
6. Last line: who to send it to and why.
2 to 4 short character lines make it funny or warm (Raju asks, Babu gets caught). Write numbers as spoken words. Write five hooks, keep the best.

## 3. Voice (ElevenLabs, eleven_v4, generations_count 1, about 800-1,000 credits a film)
Narrator Raunak `oHxj8sUpVpscBK7Mmroq`, Raju `X0Kc6dUd5Kws5uwEyOnL`, Babu `iLpGCYkFnnGoa4bBSlqm`, Maa `wSMP2ehaozb5I36yi8vg`. Call `account_get_usage` first: the other page @1minfinance007 uses the same credits every day, so **if fewer than 3,000 would be left, make no voice, stop and say so**.
One take per voice, Devanagari text, a pause between lines, light tags like [curious] [shocked]. Download the mp3s to `<film>/vo/`, make 48 kHz mono wav. `python3 hear.py <film>/vo/n.wav` prints every word with its time (input must be 48 kHz): compare with the script; a wrong word means one new take of that voice.

## 4. Timeline: `<film>/spec.py`
`SRC` (voice files), `WHO` (n narrator, h Raju, b Babu, m Maa), `RATE=1.17` (narrator speed), `SEQ=[(voice, from, to, gap before)...]` in seconds of the voice file, `NOTE` (words printed on the giant note; z from -17 to 41), `COVER`. `FILM=<film> python3 tl.py` prints the result. Everything else asks for time with `T(voice, second in the voice file)`, so nothing is timed by hand.

## 5. Film: `<film>/film.py`
`S` = scene starts, `CAPS` = English subtitles (`|` new line, `*gold*`), `scene(t,res,ss)`, `overlay(im,t,lang)`, `frame`. One new picture idea every 2-4 s; 12-18 scenes. Every sum is shown with real objects counted from the real number, never with a picture that is only "about right".
Useful: `P(m,'raju',x,z,yaw,t,...)`, `C_()` mascot, `sit`, `walk`, `rcoin`, `stackc`, `cottage`, `balance`, `locker`, `counter`, `box3`, `chainl`, `phone`, `ring/pair/flat/wear` bangles, `babubank`, `sign`+`decal` lettering on objects, `bigd()` renders. On top: `hud1/hud2` number panel, `bubble` bank message, `stamp`, `pill`, `chip`, `endcard`. `m.own=REAL` colour, `INK` engraving.
Camera: at 30 degrees the picture is about 0.3 x distance wide. Keep people and objects between y 430 and 1290 px; captions sit at 1400, number panel at 350, nothing at the right edge or below 1500.
Learned the hard way:
- `sign(key,...)` is cached by key: if the words change, the key must change.
- Things made with `drop()` hang in the air before their time: draw them only when `t` has come.
- A message people should copy stays complete on screen for at least 2.5 s.
- Frame 0 already shows the hook and its subtitle.
- The end card scene must go on with the camera of the scene before it (use one start time for both).
- No arrow or "about equal" signs in the font. Check hands and arms do not go through walls.
Look with `bash still.sh <film> st/x.jpg t1 t2 ...` (middle and both ends of every scene), open each sheet with Read, fix, repeat. With the sound off, would a stranger understand it? If a scene is a person standing next to a sign, invent a better one.

## 6. Sound: `<film>/score.py`
All made in code from `snd.py`: `groove`, `pad`, `pluck`, `marim`, `tuba`, `heart`, `dha`, and effects `thud`, `coinc`, `tilec`, `whoosh`, `ding`, `stampf`, `boing`, `slide`, `scrape`-like noises. New melody and mood for every film; music turns with the story, near silence just before the biggest number; one sound for every visible action. `bash sound.sh <film>`: voice must be at least 9 dB above music and effects in every scene.

## 7. Render and check
`bash keep.sh <film> 550` again and again until all pieces are done (about 45-70 min; the machine may restart, that is fine). Meanwhile write the post text. Then `bash finish.sh <film> <Name>` (5 min): every line PASS, open every sheet, look at six full-size frames, run `python3 hear.py <film>/au/hear.wav` and compare with the script. Never deliver a film that fails. You cannot hear: say so.
The file is mastered once, straight from the rendered pieces, at the best quality that stays under GitHub's 100 MB. **Do not make a smaller copy of a finished video**; kk does not want that.

## 8. Deliver (kk posts it himself; never post, schedule or send it anywhere)
`bash publish.sh <film> <Name>` puts video and cover in `videos/ekminute/` of the public repo and prints two checked links (kk gives them to his website). Then `SendUserFile` with the mp4 and cover, one English-subtitle version only.
Message in **Hinglish (Hindi in English letters)**, short: what the film is, video link, cover link, title, Instagram caption in a copy box, keywords, YouTube title/description/tags, sources, what he should check.
Caption: main keyword in line 1, 4-8 short lines, one question, **no mention of AI**, at most 5 hashtags (2 broad + 3 exact) checked online that day. If he asks about Instagram's AI label, answer honestly.
Add a row to `topics_log.md`, save `spec.py`, `film.py`, `score.py` and post text in `films/<film>/` of this skill, commit, push.
