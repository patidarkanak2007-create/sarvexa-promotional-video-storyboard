# segments 0-12 (frames 0-883) are identical to the previous render, only the end is new
printf '%s\n' "884-955 h12_0" "955-1026 h12_1" "1026-1097 h12_2" "1097-1168 h12_3" | DS=2 xargs -P4 -L1 sh -c 'node render12.js video $0 $1.mp4'
(for k in $(seq 0 12); do echo "file 'h11_$k.mp4'"; done; for k in 0 1 2 3; do echo "file 'h12_$k.mp4'"; done) > l12.txt
C="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart"
ffmpeg -v error -y -f concat -safe 0 -i l12.txt -i mix12.wav -filter_complex "[0:v]split[a][b];[b]scale=1080:1920:flags=lanczos[s]" -map "[a]" -map 1:a -c:v libx264 -preset faster -crf 17 $C g12_4k.mp4 -map "[s]" -map 1:a -c:v libx264 -preset fast -crf 15 $C g12_1080.mp4; echo FIN
for f in g12_4k.mp4 g12_1080.mp4; do ffprobe -v error -show_entries stream=width,height,nb_frames:format=duration,size -of compact $f; done
