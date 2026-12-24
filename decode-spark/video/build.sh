#!/bin/bash
# Renders the 48.5 s ad into ../output (4 parallel parts, then joined with the sound).
set -e; cd "$(dirname "$0")"; mkdir -p seg ../output; ${PY:-python3} mix.py
printf '%s\n' "0 12.5 seg/0.mp4" "12.5 24 seg/1.mp4" "24 36 seg/2.mp4" "36 48.5 seg/3.mp4" | xargs -P4 -L1 node render.js
printf "file 'seg/%s.mp4'\n" 0 1 2 3 > list.txt
ffmpeg -v error -y -f concat -i list.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -t 48.5 ../output/DecodeSpark-Ad-v2-9x16.mp4
