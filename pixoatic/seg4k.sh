#!/bin/bash
# renders the 24 4K segments into seg/uhd, skipping finished ones: ./seg4k.sh [workers]
cd "$(dirname "$0")"; mkdir -p seg/uhd
seq 0 23 | S=2 CRF=17 FPS=60 xargs -P${1:-3} -I{} bash -c 'o=seg/uhd/$(printf %02d {}); [ -f $o.mp4 ] && exit 0; a=$(echo "{}*3.15"|bc); b=$(echo "x=({}+1)*3.15; if({}==23)74.5714 else x"|bc); for k in 1 2; do node render.js $a $b $o.part.mp4 && [ "$(ffprobe -v error -show_entries stream=width -of csv=p=0 $o.part.mp4)" = 3840 ] && mv $o.part.mp4 $o.mp4 && echo OK {} $(date +%T) && exit 0; echo RETRY {}; done; echo FAIL {}' >> seg/uhd/log 2>&1
