export NODE_PATH=$(npm root -g); mkdir -p rk/ov
rng(){ python3 -c "
import json;s=[x for x in json.load(open('rk/cut.json'))['S'] if x['k']=='$1'][0];a=round(s['t0']*25);print(*range(a,a+s['n']))"; }
for k in s3 s1 s9 s4 s8 s7 s5 s6 s2; do
  F=$(rng $k); for i in $F; do f=rk/up/$(printf %04d $i).jpg; until [ -s $f ]; do sleep 4; done; done; sleep 3
  set -- $F; h=$(( ($#+1)/2 )); node rk/o.js 0/1 rk/ov 2 ${@:1:$h} & node rk/o.js 1/1 rk/ov 2 ${@:$((h+1))} & wait
done
n=$(ls rk/ov | wc -l); echo OV $n; [ $n = 733 ] || exit 1
O=/home/user/sarvexa-promotional-video-storyboard/output; V="format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709"
ffmpeg -v error -y -framerate 25 -i rk/ov/%04d.jpg -i rk/mix.wav -vf "scale=2160:3840:out_color_matrix=bt709:out_range=tv,$V" -c:v libx264 -preset medium -crf 19 -maxrate 45M -bufsize 60M -c:a aac -b:a 256k -shortest -movflags +faststart $O/decode-spark-kunal-reel-4k.mp4
ffmpeg -v error -y -framerate 25 -i rk/ov/%04d.jpg -i rk/mix.wav -vf "scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,$V" -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 256k -shortest -movflags +faststart $O/decode-spark-kunal-reel-1080.mp4
ls -la $O/decode-spark-kunal-reel*
