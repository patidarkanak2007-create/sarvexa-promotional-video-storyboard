bash rk/dlw.sh | tail -1; tenv/bin/python rk/te2.py 2>&1 | tail -1; [ -f rk/wemb2.pt ] || exit 1; rm -rf rk/w/wan/text_encoder
tenv/bin/python rk/wan2.py 544 960 a7:rk/s7_1.png:97:2 a1:rk/s1_1.png:81:2 a2:rk/s2_1.png:41:2 a3:rk/s3_1.png:33:2 > rk/act.log 2>&1; tail -2 rk/act.log
tenv/bin/python rk/dec.py a7_2 a1_2 a2_2 a3_2 2>&1 | grep -E "DEC|Err"
