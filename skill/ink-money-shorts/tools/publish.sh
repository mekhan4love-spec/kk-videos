#!/bin/bash
# publish.sh <final.mp4> <slug> [repo] — puts the video in the public hosting repo, waits for the raw link, prints RAW_URL=
set -e; SRC="$(realpath "${1:?mp4}")"; SLUG="${2:?slug}"; REPO="${3:-/home/claude/kk-videos}"; cd "$REPO"; mkdir -p videos
[ "$(stat -c %s "$SRC")" -lt 95000000 ] || { echo "over 95 MB, re-encode first"; exit 2; }
cp "$SRC" "videos/$SLUG.mp4"; BR=$(git rev-parse --abbrev-ref HEAD); git pull -q --rebase --autostash origin "$BR" || true
git add --sparse "videos/$SLUG.mp4" topics_log.md; git -c user.name=kk -c user.email=kamrankhan21970@gmail.com commit -q -m "Add $SLUG"
for i in 1 2 3 4; do git push -q origin "$BR" && break; sleep 5; git pull -q --rebase origin "$BR"; done
URL="https://raw.githubusercontent.com/mekhan4love-spec/kk-videos/$BR/videos/$SLUG.mp4"
for i in $(seq 1 24); do code=$(curl -s -o /dev/null -w "%{http_code}" -I "$URL" || echo 000); [ "$code" = 200 ] && break; sleep 5; done; echo "raw check: HTTP $code"; echo "RAW_URL=$URL"
