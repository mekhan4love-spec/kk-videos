#!/bin/bash
# publish.sh <final.mp4> <seo-file-name-slug> [repo_dir]
# Makes an upload copy (H.264 high, CRF 21, <= 45 MB), commits it to the public hosting repo
# (default /home/claude/kk-videos, videos/ folder), pushes, waits until the raw URL serves the file,
# and prints the raw.githubusercontent.com URL that Metricool needs.
set -e
SRC="${1:?mp4}"; SLUG="${2:?slug e.g. fin07-tulip-mania-bubble}"; REPO="${3:-/home/claude/kk-videos}"
[ -d "$REPO/.git" ] || { echo "hosting repo not cloned at $REPO"; exit 2; }
DST="$REPO/videos/$SLUG.mp4"; mkdir -p "$REPO/videos"
CRF=21
while :; do
  ffmpeg -y -v error -i "$SRC" -c:v libx264 -preset veryfast -profile:v high -level 4.1 -crf $CRF -pix_fmt yuv420p \
    -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$DST"
  SZ=$(stat -c %s "$DST"); [ "$SZ" -le 47000000 ] || [ $CRF -ge 29 ] && break; CRF=$((CRF+2))
done
echo "upload copy: $DST ($((SZ/1000000)) MB, crf $CRF)"
cd "$REPO"
BR=$(git rev-parse --abbrev-ref HEAD)
git pull -q --rebase origin "$BR" || true
git add "videos/$SLUG.mp4" topics_log.md 2>/dev/null || git add "videos/$SLUG.mp4"
git -c user.name=kk -c user.email=kamrankhan21970@gmail.com commit -q -m "Add $SLUG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
for i in 1 2 3 4; do git -c push.negotiate=true push -q origin "$BR" && break; sleep 5; git pull -q --rebase origin "$BR"; done
URL="https://raw.githubusercontent.com/$(git remote get-url origin | sed -E 's#.*github.com[:/]##; s#\.git$##')/$BR/videos/$SLUG.mp4"
for i in $(seq 1 24); do
  code=$(curl -s -o /dev/null -w "%{http_code}" -I "$URL" || echo 000)
  [ "$code" = "200" ] && break; sleep 5
done
echo "raw check: HTTP $code"
echo "RAW_URL=$URL"
