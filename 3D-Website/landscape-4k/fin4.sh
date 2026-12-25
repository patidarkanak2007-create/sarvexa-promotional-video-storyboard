cd /tmp/claude-0/s/524887824351/scratchpad; while pgrep -f "shots2.py certf" >/dev/null; do sleep 2; done
benv/bin/python -c "
import cv2;cv2.imwrite('out/cert_front.png',cv2.imread('out/certf/t0000.png'))"
rm -rf out/fin4; (cd web; NODE_PATH=$(npm root -g) node shot4.js all); ls out/fin4 | wc -l
O=/home/user/sarvexa-promotional-video-storyboard/output
ffmpeg -v error -y -framerate 24 -i out/fin4/%04d.jpg -i out/mix4.wav -vf "noise=alls=3:allf=t,format=yuv420p" -c:v libx264 -preset fast -crf 19 -maxrate 45M -bufsize 90M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -shortest -movflags +faststart $O/decode-spark-ad-4k.mp4
ffmpeg -v error -y -i $O/decode-spark-ad-4k.mp4 -vf "scale=1920:1080:flags=lanczos" -c:v libx264 -preset medium -crf 19 -maxrate 9M -bufsize 18M -c:a copy -movflags +faststart $O/decode-spark-ad-1080p.mp4
echo FINDONE
