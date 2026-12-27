export NODE_PATH=$(npm root -g)
for w in 0 1; do TH=2 tenv/bin/python rk/upp.py $w/2 > rk/upp$w.log 2>&1 & done; wait
n=$(ls rk/upd | wc -l); echo UPD $n; [ $n = 733 ] || exit 1
rm -rf rk/ov; for w in 0 1 2; do node rk/o.js $w/3 rk/ov 2 all & done; wait
n=$(ls rk/ov | wc -l); echo OV $n; [ $n = 733 ] || exit 1
O=/home/user/sarvexa-promotional-video-storyboard/output; V="format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709"
ffmpeg -v error -y -framerate 25 -i rk/ov/%04d.jpg -i rk/mix.wav -vf "scale=2160:3840:out_color_matrix=bt709:out_range=tv,$V" -c:v libx264 -preset medium -crf 21 -maxrate 30M -bufsize 45M -c:a aac -b:a 256k -shortest -movflags +faststart $O/decode-spark-kunal-reel-4k.mp4
ffmpeg -v error -y -framerate 25 -i rk/ov/%04d.jpg -i rk/mix.wav -vf "scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,$V" -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 256k -shortest -movflags +faststart $O/decode-spark-kunal-reel-1080.mp4
ls -la $O/decode-spark-kunal-reel*
