#!/bin/bash
# Full 4K render. Needs work/v (Pexels clips, setup.sh), web/logo.png (logo.py), work/3d (chip3d.js), work/ct (cert.js) and tts/hf_alpha (say.py).
set -e; cd "$(dirname "$0")"; mkdir -p work/seg ../output; P=tts/env/bin/python
$P mix.py
[ -d work/tiles/12 ] || seq 0 12 | xargs -P4 -I{} $P footage.py tiles {}
(seq 0 50 1399; seq 1600 50 2864) | xargs -P4 -I{} sh -c "$P footage.py {} \$(({}+50))"; echo footage done
rm -f work/seg/*; seq 0 101 3179 | xargs -P4 -I{} sh -c 'e=$(({}+101)); [ $e -gt 3180 ] && e=3180; node render.js {} $e work/seg/$(printf %05d {}).mp4'
for f in work/seg/*.mp4; do echo "file '$PWD/$f'"; done > work/list.txt
O=../output/VLSI-Chip
ffmpeg -v error -y -f concat -safe 0 -i work/list.txt -i work/mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -b:v 26M -maxrate 40M -bufsize 60M -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart $O-4K.mp4
ffmpeg -v error -y -i $O-4K.mp4 -vf scale=1920:-2:flags=lanczos -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart $O-1080p.mp4; echo BUILD OK
