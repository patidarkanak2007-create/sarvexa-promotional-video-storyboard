#!/bin/bash
# Renders the 1080p60 film to ../output/Pixoatic-Film-1080p60.mp4
set -e; cd "$(dirname "$0")"; ./setup.sh; mkdir -p seg ../output; python3 mix.py
seq 0 11 | FPS=60 xargs -P4 -I{} bash -c 'a=$(echo "{}*6.8"|bc); b=$(echo "x=({}+1)*6.8; if(x>81.4)81.4 else x"|bc); node render.js $a $b seg/$(printf %02d {}).mp4'
for i in $(seq -w 0 11); do echo "file '$i.mp4'"; done > seg/list
ffmpeg -v error -y -f concat -i seg/list -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart ../output/Pixoatic-Film-1080p60.mp4
