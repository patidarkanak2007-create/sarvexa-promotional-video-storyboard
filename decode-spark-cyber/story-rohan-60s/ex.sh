# name src t0 dur cropx(3840 basis, - for vertical)
while read n s t d x; do mkdir -p v3/f/$n; if [ $x = - ]; then V="scale=1080:1920"; elif [ $s = 5410 ]; then V="crop=405:720:$x:0,scale=1080:1920:flags=lanczos,unsharp=5:5:.6"; else V="crop=1215:2160:$x:0,scale=1080:1920"; fi
P=v3/k/$s.mp4; [ -e $P ] || P=v3/s/$s.mp4
ffmpeg -v error -y -threads 2 -ss $t -t $d -i $P -vf "$V,eq=contrast=1.12:saturation=1.08:gamma=1.05" -fps_mode passthrough -q:v 3 -start_number 0 v3/f/$n/%03d.jpg </dev/null; echo $n $(ls v3/f/$n | wc -l); done
