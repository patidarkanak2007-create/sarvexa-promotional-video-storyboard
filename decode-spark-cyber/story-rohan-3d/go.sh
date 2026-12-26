cd /tmp/claude-0/s/762790461072/scratchpad
node r5.js a 0 20 v5/seg/0.mp4 & node r5.js b 20 40 v5/seg/1.mp4 & node r5.js c 40 60.04 v5/seg/2.mp4 & wait
printf "file 'seg/0.mp4'\nfile 'seg/1.mp4'\nfile 'seg/2.mp4'\n" > v5/l.txt
ffmpeg -v error -y -f concat -i v5/l.txt -i v5/mix.wav -vf "noise=alls=2:allf=t" -c:v libx264 -preset veryfast -crf 18 -maxrate 12M -bufsize 18M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart decode-spark-rohan-3d-story-60s-9x16.mp4 && echo ENCODED
