#!/bin/bash
# 9:16 creator-style ad, 2160x3840. Needs the same files as buildsell.sh.
set -e; cd "$(dirname "$0")"; mkdir -p work/segr ../output; P=tts/env/bin/python
[ -f tts/sell/h1.wav ] || (cd tts && env/bin/python saysell.py); [ -f tts/sell/r1.wav ] || (cd tts && env/bin/python sayreel.py)
$P planreel.py; $P mixsell.py reel; N=$($P -c "import json;print(round(json.load(open('work/planreel.json'))['dur']*30))"); node certgold.js; $P certgold.py plate; rm -rf work/cg/reel; for f in 0 30 60 90; do echo reel $f $((f+30)); done | xargs -P4 -L1 $P certgold.py; rm -rf work/rb work/segr/*
seq 0 32 $((N-1)) | xargs -P4 -I{} sh -c "e=\$(({}+32)); [ \$e -gt $N ] && e=$N; $P reelbg.py {} \$e"; echo BG OK
seq 0 54 $((N-1)) | xargs -P4 -I{} sh -c "e=\$(({}+54)); [ \$e -gt $N ] && e=$N; node renderreel.js {} \$e work/segr/\$(printf %05d {}).mp4"
for f in work/segr/*.mp4; do echo "file '$PWD/$f'"; done > work/listr.txt; O=../output/VLSI-Chip-Reel
ffmpeg -v error -y -f concat -safe 0 -i work/listr.txt -i work/mixr.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -b:v 36M -maxrate 60M -bufsize 90M -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart $O-4K.mp4
ffmpeg -v error -y -i $O-4K.mp4 -vf scale=1080:-2:flags=lanczos -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart $O-1080p.mp4; echo BUILD OK
