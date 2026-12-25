E="-c:v libx264 -preset fast -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart -shortest"
for i in 0 1 2 3; do LS=1 DSF=2 node shot.js frames 0 2100 4 $i & done; wait
[ $(ls frl | wc -l) = 2100 ] || exit 1
ffmpeg -v error -y -framerate 30 -i frl/%05d.jpg -i aud/mix.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" $E -crf 19 -maxrate 40M -bufsize 80M out_169.mp4 && echo LSDONE
for i in 0 1 2 3; do DSF=2 node shot.js frames 0 2100 4 $i & done; wait
[ $(ls fr | wc -l) = 2100 ] || exit 1
ffmpeg -v error -y -framerate 30 -i fr/%05d.jpg -i aud/mix.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" $E -crf 19 -maxrate 40M -bufsize 80M out_916.mp4 && echo VDONE
