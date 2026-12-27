# scenes one after another: steady colour -> lips -> real skin back.  waits for a scene's frames if they are still being unpacked
for k in $@; do
  [ -f rk/l2/$k.ok ] && continue
  src=$k; [ $k = s9 ] && src=s1
  while [ ! -f rk/fr_${src}_2/done ]; do sleep 5; done
  tenv/bin/python -I rk/prep.py $k | cut -c1-12
  tenv/bin/python -W ignore rk/lip.py rk/in_$k rk/vo/c_$k.wav rk/lp/$k > rk/lip_$k.log 2>&1
  tenv/bin/python -W ignore rk/lp3.py rk/in_$k rk/lp/$k rk/l2/$k 2>&1 | grep -E "Error|LP2"
  [ $(ls rk/in_$k | wc -l) = $(ls rk/l2/$k | wc -l) ] && touch rk/l2/$k.ok || echo "MISMATCH $k"
done
