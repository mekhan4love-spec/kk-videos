#!/bin/bash
# publish.sh <film> <Name> [repo]   puts <Name>.mp4 and <Name>_Cover.jpg in videos/ekminute/, checks both links byte for byte
set -e; W="$(cd "$(dirname "$0")" && pwd)"; R="${3:-/home/claude/kk-videos}"; V="$W/$1/$2.mp4"; C="$W/$1/cover.jpg"; [ "$(stat -c %s "$V")" -lt 99000000 ] || { echo "too big for GitHub"; exit 2; }
cd "$R"; mkdir -p videos/ekminute; cp "$V" "videos/ekminute/$2.mp4"; cp "$C" "videos/ekminute/$2_Cover.jpg"
git add --sparse "videos/ekminute/$2.mp4" "videos/ekminute/$2_Cover.jpg"; git -c user.name=kk -c user.email=kamrankhan21970@gmail.com commit -q -m "Add Ek Minute Paisa reel $2"
for i in 1 2 3; do git push -q origin main && break; sleep 5; git fetch -q origin main && git rebase -q origin/main; done
U="https://raw.githubusercontent.com/mekhan4love-spec/kk-videos/main/videos/ekminute"; sleep 8
for f in "$2.mp4" "$2_Cover.jpg"; do a=$(curl -s "$U/$f" | sha256sum); [ "$a" = "$(sha256sum < "videos/ekminute/$f")" ] && echo "PASS $U/$f" || echo "FAIL $U/$f"; done
