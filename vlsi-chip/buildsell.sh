#!/bin/bash
# Sales cut (54 s, 4K). Same needs as buildfast.sh.
set -e; cd "$(dirname "$0")"; export PLAN=work/plansell.json FB=fs FAST=1; mkdir -p work/segs work/fs ../output; P=tts/env/bin/python
[ -f tts/sell/h1.wav ] || (cd tts && env/bin/python saysell.py)
$P plansell.py; $P mixsell.py; N=$($P -c "import json;print(round(json.load(open('$PLAN'))['dur']*30))"); node certgold.js; $P certgold.py plate; rm -rf work/cg/wide; for f in 0 30 60 90; do echo wide $f $((f+30)); done | xargs -P4 -L1 $P certgold.py; rm -f work/fs/* work/segs/*
seq 0 32 $((N-1)) | xargs -P4 -I{} sh -c "e=\$(({}+32)); [ \$e -gt $N ] && e=$N; $P fastbg.py {} \$e"; echo BG OK
seq 0 54 $((N-1)) | xargs -P4 -I{} sh -c "e=\$(({}+54)); [ \$e -gt $N ] && e=$N; node render.js {} \$e work/segs/\$(printf %05d {}).mp4"
for f in work/segs/*.mp4; do echo "file '$PWD/$f'"; done > work/lists.txt; O=../output/VLSI-Chip-Sales
ffmpeg -v error -y -f concat -safe 0 -i work/lists.txt -i work/mixs.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -b:v 38M -maxrate 60M -bufsize 90M -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart $O-4K.mp4
ffmpeg -v error -y -i $O-4K.mp4 -vf scale=1920:-2:flags=lanczos -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart $O-1080p.mp4; echo BUILD OK
