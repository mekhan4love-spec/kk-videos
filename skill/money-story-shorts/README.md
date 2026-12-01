# money-story-shorts

Autopilot skill for Instagram @1minfinance007: true money story → script → ElevenLabs voice → 2.5D cartoon Reel
(9:16, captions, music, SFX) → GitHub hosting → Metricool post. See SKILL.md.

Install as a skill: put this folder (with SKILL.md directly inside) into your skills folder, or upload the zip in
Claude's Settings → Capabilities → Skills. Scheduled runs don't need the install: they clone
`mekhan4love-spec/kk-videos` and read `skill/money-story-shorts/SKILL.md` from there.

Needs: Node 22+, Python 3 + numpy + Pillow, ffmpeg, Playwright Chromium (setup.sh installs what's missing);
connectors: ElevenLabs, Metricool; GitHub access to mekhan4love-spec/kk-videos.

Third-party: `engine/web/toonbase.js` and the audio synths come from github.com/mromidev/claude-animated-shorts (MIT,
see THIRD_PARTY_LICENSE_claude-animated-shorts.txt); three.js (MIT); Poppins font (SIL OFL); the fallback narrator
reference is a Kokoro (Apache-2.0) render.
