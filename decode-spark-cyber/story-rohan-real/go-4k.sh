cd /tmp/claude-0/s/762790461072/scratchpad; export DSF=2
node r8.js a 0 14 v8/seg/0.mp4 & node r8.js b 14 28 v8/seg/1.mp4 & node r8.js c 28 42.04 v8/seg/2.mp4 & wait
printf "file 'seg/0.mp4'\nfile 'seg/1.mp4'\nfile 'seg/2.mp4'\n" > v8/l.txt
ffmpeg -v error -y -f concat -i v8/l.txt -i v7/mix.wav -vf "noise=alls=2:allf=t" -c:v libx264 -preset veryfast -crf 20 -maxrate 28M -bufsize 42M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart decode-spark-rohan-real-energy-42s-4K-9x16.mp4 && echo ENCODED
