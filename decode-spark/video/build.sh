#!/bin/bash
# build.sh        -> 1080 x 1920 (reels)      build.sh 4k -> 3840 x 2160 (YouTube, landscape)      build.sh reel4k -> 2160 x 3840 (needs clips.sh 4k)
# Eight parts, four at a time, then joined with the sound.
set -e; cd "$(dirname "$0")"; mkdir -p seg ../output; [ -s mix.wav ] && [ mix.wav -nt sync.js ] || ${PY:-python3} mix.py
M=$1; D=$(node -e "eval(require('fs').readFileSync('sync.js','utf8')+';console.log(SYNC.T.at(-1))')")
node -e "for(let i=0;i<8;i++){const q=x=>Math.round($D*30*x/8)/30;console.log(q(i),q(i+1),'seg/${M:-v}'+i+'.mp4'+('$M'?' $M':''))}" | xargs -P4 -L1 node render.js
for i in 0 1 2 3 4 5 6 7; do echo "file 'seg/${M:-v}$i.mp4'"; done > list${M}.txt
ffmpeg -v error -y -f concat -i list${M}.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -t $D ../output/DecodeSpark-Ad-v5-$(case "$M" in 4k) echo 16x9-4K;; reel4k) echo 9x16-4K;; *) echo 9x16;; esac).mp4
