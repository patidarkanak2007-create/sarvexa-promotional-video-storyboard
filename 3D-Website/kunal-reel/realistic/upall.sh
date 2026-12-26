# sharpen each scene to 4K as soon as its lips are finished
for k in s3 s1 s9 s4 s8 s7 s5 s6 s2; do while [ ! -f rk/l2/$k.ok ]; do sleep 5; done; TH=2 tenv/bin/python rk/up.py $k:rk/l2/$k; done; echo FRAMES $(ls rk/up | wc -l)
