cd /tmp/claude-0/s/762790461072/scratchpad; export DSF=2; N=decode-spark-reference-style-ad
E=$(python3 -c "import json;print(json.load(open('v10/tl.json'))['end'])")
node r10.js a 0 13 v10/seg/0.mp4 & node r10.js b 13 26 v10/seg/1.mp4 & node r10.js c 26 $E v10/seg/2.mp4 & wait
printf "file 'seg/0.mp4'\nfile 'seg/1.mp4'\nfile 'seg/2.mp4'\n" > v10/l.txt
C="-pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart"
ffmpeg -v error -y -f concat -i v10/l.txt -i v10/mix.wav -filter_complex "[0:v]split[a][b];[a]noise=alls=2:allf=t[x];[b]scale=1080:1920:flags=lanczos,noise=alls=3:allf=t[y]" -map "[x]" -map 1:a -c:v libx264 -preset veryfast -crf 20 -maxrate 28M -bufsize 42M $C $N-4K-9x16.mp4 -map "[y]" -map 1:a -c:v libx264 -preset veryfast -crf 19 -maxrate 13M -bufsize 20M $C $N-9x16.mp4 && echo ENCODED
