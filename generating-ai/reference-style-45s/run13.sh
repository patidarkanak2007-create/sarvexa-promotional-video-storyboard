seq 0 15 | DS=2 xargs -P4 -I{} sh -c 'node render13.js video $((1168*{}/16))-$((1168*({}+1)/16)) h13_{}.mp4'
for k in $(seq 0 15); do echo "file 'h13_$k.mp4'"; done > l13.txt
C="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart"
ffmpeg -v error -y -f concat -safe 0 -i l13.txt -i mix12.wav -filter_complex "[0:v]split[a][b];[b]scale=1080:1920:flags=lanczos[s]" -map "[a]" -map 1:a -c:v libx264 -preset faster -crf 17 $C g13_4k.mp4 -map "[s]" -map 1:a -c:v libx264 -preset slow -crf 15 $C g13_1080.mp4; echo FIN
for f in g13_4k.mp4 g13_1080.mp4; do ffprobe -v error -show_entries stream=width,height,nb_frames:format=duration -of compact $f; done
