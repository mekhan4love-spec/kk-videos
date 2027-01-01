# What we learned (US Money Toys, @1minfinance007 new style)

## Numbers to compare against (read with Buffer list_posts includeMetrics)
| date read | film | style | views | avg watch s / length | shares | saves | note |
|---|---|---|---|---|---|---|---|
| 2026-12-31 | ink04-ink07 (last old-style films) | ink history stories | 288-1,730 | 23.6-29.5 / 70 | 0-3 | 0-2 | normal day ~1,600 views, ~27 s watched, almost no shares |
| 2027-01-01 | us01 Whose House Is It? | toys on a note, mortgage | 445 (after ~3.5 h only) | 15.9 / 56 | 2 | 2 | first new-style film; too early to judge, reread on the next run |
| 2027-01-01 | us02 Still Paying for Christmas in 2034 | toys on a note, credit card minimum | (posts 1 Jan 18:00 Riyadh) | / 49 | | | |

## Production notes
- 2026-12-31 (us01): ElevenLabs share was 279 credits (4,637 left, 16.6 days to reset). The narrator alone fit (558 characters); the loan officer's and Jake's lines were spoken by the narrator and shown as speech bubbles.
- 2026-12-31: the whole film took about 30 minutes of drawing work after the engine was ready; rendering 56 s took about 35 minutes with 2 renderers.
- Freddie Mac publishes on Thursdays; on the morning of a Thursday (Riyadh) the newest figure is still last week's. Say the date of the figure on screen.
- 2027-01-01 (us02): **eleven_v4 now costs 1 credit per character** (557 chars = 557 credits, 27,701 -> 28,258). The `estimate_only` figure was right; the old 0.5 note was wrong. Trust the estimate: daily share = credits left / days to reset, and the script must be at most that many characters. us02 overspent its ~280 share.
- 2027-01-01 (us02): new props in `usets.py`: `xtree()` (lit Christmas tree, ink version too), `gift()`, `ccard()` (invented card, no brand), `lights()` (string lights on the eaves), `wreath()`. Example film `examples/card` (credit card minimum payment): coin split, a row of shrinking stacks, a line of 92 payments into the distance, two gift piles (colour vs ink), statement decals via `sign()`.
- 2027-01-01: Whisper on the full mix can drop a whole line (it skipped "The way out: the Minimum Payment Warning box"); cut that stretch with ffmpeg and run hear.py on it before worrying.
- 2027-01-01: render of 49 s took about 12 minutes with 2 renderers (simple sets render fast); the whole run from start to Buffer took about 40 minutes.
- Frame width at camera distance d and fov f is about 2*d*tan(f/2)*9/16 (d=34, fov 33: ~11 units). Plan rows of props to fit that.
