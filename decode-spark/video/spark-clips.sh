#!/bin/bash
# Extra clips for the SPARK reel (Pexels, free commercial licence). Run after clips.sh and clips.sh 4k.
cd "$(dirname "$0")"; mkdir -p raw raw4k clips clips4k; U=https://videos.pexels.com/video-files
g(){ [ -s $1/$2.mp4 ] || curl -fsSL -o $1/$2.mp4 $U/$2/$2-$3.mp4; }
x(){ rm -rf $4/$1; mkdir -p $4/$1; ffmpeg -v error -ss $5 -i $2 -frames:v 60 -fps_mode passthrough -vf "scale=$3:force_original_aspect_ratio=increase:flags=lanczos,crop=$3" -q:v 3 $4/$1/%03d.jpg </dev/null; echo $4/$1 $(ls $4/$1 | wc -l); }
(g raw4k 5483089 uhd_2160_4096_25fps; x sn_ai raw4k/5483089.mp4 2160:3840 clips4k 2) &
(g raw 7413788 hd_1080_1920_24fps; x sn_vl raw/7413788.mp4 1080:1920 clips ${VL:-1.6}) & wait
