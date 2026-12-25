N=2286; K=24; rm -f g_*.mp4
seq 0 $((K-1)) | DS=2 xargs -P4 -I{} sh -c 'node render2.js video $((2286*{}/24))-$((2286*({}+1)/24)) g_{}.mp4'
for k in $(seq 0 $((K-1))); do echo "file 'g_$k.mp4'"; done > l2.txt; echo RENDERED
