seq 0 15 | DS=2 xargs -P4 -I{} sh -c 'node render11.js video $((1088*{}/16))-$((1088*({}+1)/16)) h11_{}.mp4'
for k in $(seq 0 15); do echo "file 'h11_$k.mp4'"; done > l11.txt
C="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart"
ffmpeg -v error -y -f concat -safe 0 -i l11.txt -i mix11.wav -filter_complex "[0:v]split[a][b];[b]scale=1080:1920:flags=lanczos[s]" -map "[a]" -map 1:a -c:v libx264 -preset faster -crf 17 $C g11_4k.mp4 -map "[s]" -map 1:a -c:v libx264 -preset slow -crf 15 $C g11_1080.mp4; echo FIN
for f in g11_4k.mp4 g11_1080.mp4; do ffprobe -v error -show_entries stream=width,height,nb_frames:format=duration -of compact $f; done
