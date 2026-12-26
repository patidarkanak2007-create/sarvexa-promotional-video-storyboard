#!/bin/bash
# Joins the four rendered parts and the mix into the finished 4K ad. Run from decode-spark/work.
set -e; printf "file 'seg%s.mp4'\n" 0 1 2 3 > segs.lst
O=../../output/DecodeSpark-FDE-Ad-45s-4K.mp4; mkdir -p ../../output
ffmpeg -v error -y -f concat -i segs.lst -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -t 45 -movflags +faststart \
 -color_primaries bt709 -color_trc bt709 -colorspace bt709 $O
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_packets,duration:format=duration,size,bit_rate -of default=nw=1 $O
