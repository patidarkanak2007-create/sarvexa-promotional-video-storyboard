#!/bin/bash
# Downloads the Pexels clips (free commercial licence) and cuts them into 30 fps frames. 24/25 fps clips play slightly slowed, so motion stays smooth.
cd "$(dirname "$0")"; mkdir -p raw clips; U=https://videos.pexels.com/video-files
c(){ # name id variant start frames [crop-x 0..1]
 [ -s raw/$2.mp4 ] || curl -fsSL -o raw/$2.mp4 $U/$2/$2-$3.mp4; rm -rf clips/$1; mkdir -p clips/$1
 ffmpeg -v error -ss $4 -i raw/$2.mp4 -frames:v $5 -fps_mode passthrough -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*${6:-.5}:(ih-1920)/2" -q:v 2 clips/$1/%03d.jpg; echo $1 $(ls clips/$1 | wc -l); }
c write 7125842 hd_1080_1920_24fps 0.5 110
c campus 7971018 uhd_3840_2160_24fps 0 75 .5
c group 7971022 hd_1080_1920_30fps 1 75
c study 5676124 hd_1080_1920_25fps 1 75
c code 5483090 hd_1080_2048_25fps 0 65
c keys 7989703 hd_1920_1080_25fps 1 75 .4
c coder 5483089 hd_1080_2048_25fps 2 130
c desk 7125838 hd_1080_1920_24fps 1 170
c team 6774633 uhd_3840_2160_30fps 1 170 .45
c girl 13929691 hd_1080_1920_24fps 0.3 200
c grads 7971062 hd_1080_1920_30fps 0.3 170
c resume 7125844 hd_1080_1920_24fps 0 60
c interview 8189173 hd_1080_1920_25fps 6 65
c call 7125836 hd_1080_1920_24fps 3 50
c shake 7413796 hd_1080_1920_24fps 0.2 50
c five 8865585 hd_1080_1920_25fps 2 75
