#!/bin/bash
# High-energy 4K cut (76 s). Same needs as build.sh, plus aud/m126.mp3. SKIPBG=1 keeps existing work/fb frames.
set -e; cd "$(dirname "$0")"; mkdir -p work/seg work/fb ../output; P=tts/env/bin/python
$P plan.py; $P mixfast.py; N=$($P -c "import json;print(round(json.load(open('work/plan.json'))['dur']*30))")
[ -d work/tiles/12 ] || seq 0 12 | xargs -P4 -I{} $P footage.py tiles {}
[ -n "$SKIPBG" ] || seq 0 32 $((N-1)) | xargs -P4 -I{} sh -c "e=\$(({}+32)); [ \$e -gt $N ] && e=$N; $P fastbg.py {} \$e"
rm -f work/seg/*; seq 0 72 $((N-1)) | FAST=1 xargs -P4 -I{} sh -c "e=\$(({}+72)); [ \$e -gt $N ] && e=$N; node render.js {} \$e work/seg/\$(printf %05d {}).mp4"
for f in work/seg/*.mp4; do echo "file '$PWD/$f'"; done > work/list.txt; O=../output/VLSI-Chip-Energy
ffmpeg -v error -y -f concat -safe 0 -i work/list.txt -i work/mixf.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -b:v 38M -maxrate 60M -bufsize 90M -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart $O-4K.mp4
ffmpeg -v error -y -i $O-4K.mp4 -vf scale=1920:-2:flags=lanczos -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart $O-1080p.mp4; echo BUILD OK
