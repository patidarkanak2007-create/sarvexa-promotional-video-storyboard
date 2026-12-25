cd /tmp/claude-0/s/524887824351/scratchpad; B="benv/bin/python -u"
for x in "3 site3d 50 84 96" "3 burst 0 38 98" "2 cert 0 80 150" "2 pay2 0 38 66" "2 devices2 0 28 80"; do set -- $x; $B bl/shots$1.py $2 75 10 all $3 $4 | grep --line-buffered -E "^F|Error"; $B interp.py $2 $5; echo "END $2"; done
$B bl/shots2.py certf 200 24 0 | grep --line-buffered ^F; echo Q3DONE
