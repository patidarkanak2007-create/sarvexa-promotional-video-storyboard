#!/bin/bash
# Renders both dark cinematic videos in 4K (slow) into ../output.
set -e; cd "$(dirname "$0")"; mkdir -p seg2 ../output
python3 mix2.py en; python3 mix2.py hi
python3 jobs.py | S=2 xargs -P4 -L1 node render2.js
for l in en:English hi:Hindi; do ffmpeg -v error -y -f concat -i ${l%%:*}2.lst -i ${l%%:*}_dk.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -t 100 ../output/Sarvexa-Cinematic-${l##*:}-4K.mp4; done
