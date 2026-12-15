# SEO + posting for @1minfinance007 (Instagram Reels via BUFFER, GitHub-hosted video)

## Posting = Buffer (since 2026-12-15; Metricool hit its account limit, its posts fail)
- Organization 6b03e37d12564df4efd09834, Instagram channel `1minfinance007` = channelId **6b1e9ccace80d47a499c7135**, timezone Asia/Riyadh.
- `upload_asset` with url = RAW_URL (wait for status ready via `list_assets`).
- `list_posts` for the channel first: never two Reels within 3 h; free plan allows max 10 scheduled posts.
- `create_post`: schedulingType "automatic", mode "customScheduled", dueAt "YYYY-MM-DDTHH:MM:00+03:00" (slot time, or now + 20 min if too close/passed),
  assets [{video:{id, metadata:{thumbnailOffset: 1500}}}], metadata.instagram {type:"reel", shouldShareToFeed:true, isAiGenerated:true}, text = caption.
- No alt-text field for video in Buffer: still write alt text for the report. Confirm with `get_post` (status scheduled/sent, not error). Log the Buffer post id.
- The Metricool section below is kept for reference only; do not use it unless the user says so.

## Hosting (always GitHub)
- `bash tools/publish.sh out/<Title>.mp4 <slug>` copies an upload version into the public repo
  `mekhan4love-spec/kk-videos` under `videos/`, commits as kk, pushes, waits for the raw link and prints `RAW_URL=...`.
- Slug = SEO file name: lowercase keywords, hyphens, numbered: `fin07-tulip-mania-first-stock-bubble`.
- Never upload to temp file hosts (blocked, and they leak).

## Metricool
- Brand: `1minfinance007`, blogId **8455836**, timezone **Asia/Riyadh**. Check `getBrandSettings` once per run for the networks connected.
- Post times for a global English audience (Riyadh time): **slot A 17:00** (= 2 pm UK, 7:30 pm India, 9 am US East) and
  **slot B 21:00** (= 1 pm US East, 10 am US West, 6 pm UK). After 2+ weeks, check Instagram Insights → top countries and shift toward
  the biggest country's evening if one dominates.
  If that time is less than 20 minutes away or past, post at now + 20 minutes (rounded up to 5 min).
- Before scheduling, `getScheduledPosts` for today and tomorrow: never two Reels within 3 hours, never the same topic twice.
  If the slot is already taken (or another Reel is within 3 h of it), post at the first free time that is 3 h after the
  existing Reel and at least 20 minutes from now (e.g. 17:00 taken → 20:00).
- `createScheduledPost` info (Instagram Reel):
```json
{"autoPublish": true, "draft": false, "descendants": [], "firstCommentText": "", "hasNotReadNotes": false,
 "media": ["<RAW_URL>"], "videoCoverMilliseconds": 1500, "mediaAltText": ["<one-sentence alt text with the main keyword>"],
 "providers": [{"network": "instagram"}],
 "publicationDate": {"dateTime": "YYYY-MM-DDTHH:MM:00", "timezone": "Asia/Riyadh"},
 "shortener": false, "smartLinkData": {"ids": []}, "text": "<caption>",
 "instagramData": {"type": "REEL", "showReelOnFeed": true, "isAiGenerated": true}}
```
- The tool also takes a top-level `date` (ISO with offset, Riyadh = `+03:00`, e.g. `2026-12-03T21:00:00+03:00`) and `blogId` "8455836".
- Today (Dec 2026) the brand has only Instagram connected (`networksData.instagramData`). If `getBrandSettings` ever shows
  YouTube, schedule a second post with `providers: [{"network": "youtube"}]` and
  `"youtubeData": {"title": "<≤70 chars, ends with #shorts>", "type": "short", "privacy": "public", "madeForKids": false, "isAiGeneratedContent": true, "category": "EDUCATION"}`,
  text = the YouTube description.
- Review mode (when the user turns it on): use `createScheduledPostForReview` instead, so the Reel waits for approval in Metricool.
- Pick a `videoCoverMilliseconds` where the hook image is strongest (usually 1000–2500 ms, never a flash frame).

## Caption formula (Instagram search + Google indexing)
1. Line 1 (≤ 125 chars, shows before "more"): the main keyword phrase + the hook.
   e.g. `Isaac Newton lost a fortune in the South Sea Bubble stock market crash of 1720.`
2. Blank line, 2–4 short lines of the story's lesson with 1–2 secondary keywords
   (stock market crash, investing mistakes, financial history, money lesson, FOMO, bubble).
3. A question that invites comments: `Would you have sold? 👇`
4. `Follow @1minfinance007 for 1-minute money stories.`
5. 3–5 hashtags, researched each run: 1 broad (#finance or #investing), 1–2 niche (#financialhistory #stockmarketcrash),
   1 topic tag (#southseabubble), optionally #moneylessons. No banned/spammy tags, no 30-tag walls.
- Alt text: one plain sentence describing the video with the main keyword.
- On screen and in the voice: say the main keyword (Instagram reads both).
- YouTube (when connected): title `<Curiosity title> #shorts` (≤ 70 chars), description = caption lines 1–3 + 3 hashtags.

## Ready-to-post text the user expects in every run report
- IG caption (full), hashtags, alt text, the chosen post time, and the YouTube title + description (even if YouTube is not connected, so they can upload by hand).
