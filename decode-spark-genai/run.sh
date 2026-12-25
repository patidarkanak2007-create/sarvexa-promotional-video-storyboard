N=1062; for k in 0 1 2 3; do node render.js video $((N*k/4))-$((N*(k+1)/4)) seg$k.mp4 & done; wait
printf "file 'seg%d.mp4'\n" 0 1 2 3 > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -shortest out.mp4; echo FIN
