cd /tmp/claude-0/s/524887824351/scratchpad/web; NODE_PATH=$(npm root -g) node shot.js all; cd ..
O=/home/user/sarvexa-promotional-video-storyboard/output; mkdir -p $O
ffmpeg -v error -y -framerate 24 -i out/fin/%04d.jpg -i out/mix.wav -vf "unsharp=3:3:0.35,noise=alls=3:allf=t,format=yuv420p" -c:v libx264 -preset slow -crf 17 -maxrate 14M -bufsize 28M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -shortest -movflags +faststart $O/decode-spark-3d-website-ad.mp4
echo FINDONE
