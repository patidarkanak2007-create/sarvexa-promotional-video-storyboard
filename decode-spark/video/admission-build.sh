#!/bin/bash
# Admission ad, 2160 x 3840. First run clips.sh, clips.sh 4k and spark-clips.sh. Six parts, four at a time.
set -e; cd "$(dirname "$0")"; mkdir -p seg ../output; ${PY:-python3} admission-mix.py; export PAGE=admission.html
D=$(node -e "eval(require('fs').readFileSync('admission-sync.js','utf8')+';console.log(SPK.T.at(-1))')")
node -e "for(let i=0;i<6;i++){const q=x=>Math.round($D*30*x/6)/30;console.log(q(i),q(i+1),'seg/adm'+i+'.mp4 reel4k')}" | xargs -P4 -L1 node render.js
for i in 0 1 2 3 4 5; do echo "file 'seg/adm$i.mp4'"; done > listadm.txt
ffmpeg -v error -y -f concat -i listadm.txt -i admission-mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -t $D ../output/DecodeSpark-Admission-Ad-9x16-4K.mp4
