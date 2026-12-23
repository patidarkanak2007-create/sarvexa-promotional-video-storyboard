#!/bin/bash
# Renders the 1080p60 film to ../output/Pixoatic-Film-1080p60.mp4
set -e; cd "$(dirname "$0")"; ./setup.sh; mkdir -p seg ../output; python3 bands.py; python3 mix.py
L=$(python3 -c "import json;print(json.load(open('time.json'))['B'][-1])")
seq 0 11 | FPS=60 L=$L xargs -P4 -I{} bash -c 'a=$(echo "{}*6.3"|bc); b=$(echo "x=({}+1)*6.3; if(x>$L)$L else x"|bc); node render.js $a $b seg/$(printf %02d {}).mp4'
for i in $(seq -w 0 11); do echo "file '$i.mp4'"; done > seg/list
ffmpeg -v error -y -f concat -i seg/list -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart ../output/Pixoatic-Film-1080p60.mp4
