#!/bin/bash
# Downloads the Pexels clips (free commercial licence) and cuts them into 30 fps frames. 24/25 fps clips play slightly slowed, so motion stays smooth.
cd "$(dirname "$0")"; mkdir -p raw clips; U=https://videos.pexels.com/video-files
c(){ # name id variant start frames [crop-x 0..1]
 [ -s raw/$2.mp4 ] || curl -fsSL -o raw/$2.mp4 $U/$2/$2-$3.mp4; rm -rf clips/$1; mkdir -p clips/$1
 ffmpeg -v error -ss $4 -i raw/$2.mp4 -frames:v $5 -fps_mode passthrough -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*${6:-.5}:(ih-1920)/2" -q:v 2 clips/$1/%03d.jpg; echo $1 $(ls clips/$1 | wc -l); }
c group 7971022 hd_1080_1920_30fps 1 75
c study 5676124 hd_1080_1920_25fps 1 75
c desk 7125838 hd_1080_1920_24fps 1 170
c resume 7125844 hd_1080_1920_24fps 0 60
c call 7125836 hd_1080_1920_24fps 3 50
c write 7125842 hd_1080_1920_24fps 3.2 80
c worry 7125844 hd_1080_1920_24fps 0.4 70
c ask 8189173 hd_1080_1920_25fps 6.6 100
c ask2 8189173 hd_1080_1920_25fps 10 65
c mock 8865594 hd_1080_1920_25fps 4 50
c five 8865585 hd_1080_1920_25fps 3.2 60
c grads 7971062 hd_1080_1920_30fps 0.3 110
c campus 7971018 uhd_3840_2160_24fps 0 75 .5
c bright 9116982 hd_1080_1920_24fps 0.5 90
c win 8865596 hd_1920_1080_25fps 1 170 .55
c office 5438951 hd_1080_1920_25fps 1 240
c talk 8865594 hd_1080_1920_25fps 9 120
# 4K copies for the 2160 x 3840 video, for the clips Pexels has in 4K. The other clips stay HD. Run with: clips.sh 4k
[ "$1" = 4k ] || exit 0
mkdir -p raw4k clips4k
k(){ [ -s raw4k/$2.mp4 ] || curl -fsSL -o raw4k/$2.mp4 $U/$2/$2-uhd_2160_3840_$3.mp4; rm -rf clips4k/$1; mkdir -p clips4k/$1
 ffmpeg -v error -ss $4 -i raw4k/$2.mp4 -frames:v $5 -fps_mode passthrough -vf "scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840" -q:v 3 clips4k/$1/%03d.jpg; echo $1 $(ls clips4k/$1 | wc -l); }
k resume 7125844 24fps 0 60 & k call 7125836 24fps 3 50 & k write 7125842 24fps 3.2 80 & wait
k worry 7125844 24fps 0.4 70 & k ask 8189173 25fps 6.6 100 & k ask2 8189173 25fps 10 65 & wait
k desk 7125838 24fps 1 170 & k bright 9116982 24fps 0.5 90 & k office 5438951 25fps 1 240 & wait
