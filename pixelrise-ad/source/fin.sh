while pgrep -f "ground.py 60" >/dev/null; do sleep 2; done
ls g | wc -l
for a in 0:81 81:162 162:243 243:323; do python3 comp.py ${a%:*} ${a#*:} & done; wait
printf "file 'seg%04d.mp4'\n" 0 81 162 243 > l.txt
for v in "mix PixelRise-Christmas-Ad" "sfx PixelRise-Christmas-Ad-no-music"; do set -- $v
ffmpeg -v error -y -f concat -i l.txt -i $1.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -shortest -movflags +faststart $2.mp4; done
ls -la *.mp4
