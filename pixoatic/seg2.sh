#!/bin/bash
# part 2 in 75 resumable segments: ./seg2.sh S folder [workers] [nice]
cd "$(dirname "$0")"; export S=$1 O=seg/$2 PAGE=part2.html FPS=60 CRF=${CRF:-17}; mkdir -p $O
seq 0 74 | xargs -P${3:-3} -I{} bash -c 'o=$O/$(printf %02d {}); [ -f $o.mp4 ] && exit 0; a=$(echo "{}*3.45"|bc); b=$(echo "if({}==74)258.8571 else ({}+1)*3.45"|bc); for k in 1 2; do node render.js $a $b $o.part.mp4 && [ "$(ffprobe -v error -show_entries stream=width -of csv=p=0 $o.part.mp4)" = $((1920*S)) ] && mv $o.part.mp4 $o.mp4 && echo OK {} $(date +%T) && exit 0; echo RETRY {}; done; echo FAIL {}' >> $O/log 2>&1
for i in $(seq -w 0 74); do echo "file '$i.mp4'"; done > $O/list.txt
