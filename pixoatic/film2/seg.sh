#!/bin/bash
# renders 41 resumable 8 s segments: film2/seg.sh [workers]   (S=2 for 4K)
cd "$(dirname "$0")"; export S=${S:-1} O=../seg/f2_$((1080*${S:-1})) FPS=60 CRF=${CRF:-17}; mkdir -p $O
seq 0 40 | xargs -P${1:-3} -I{} bash -c 'o=$O/$(printf %02d {}); [ -f $o.mp4 ] && exit 0; for k in 1 2; do node render.js $(({}*8)) $(({}*8+8)) $o.part.mp4 && [ "$(ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 $o.part.mp4)" = 480 ] && mv $o.part.mp4 $o.mp4 && echo OK {} $(date +%T) && exit 0; echo RETRY {}; done; echo FAIL {}' >> $O/log 2>&1
for i in $(seq -w 0 40); do echo "file '$i.mp4'"; done > $O/list.txt
