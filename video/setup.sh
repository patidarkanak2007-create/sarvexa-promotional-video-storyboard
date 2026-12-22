#!/bin/bash
# Fetches everything the renderer needs that is not stored in this repository.
set -e; cd "$(dirname "$0")"; mkdir -p cap aud font seg seg2
[ -d package ] || { npm pack three@0.160.0; tar xzf three-0.160.0.tgz; }
[ -d font/files ] || { npm pack @fontsource/gabarito@5.3.1; tar xzf fontsource-gabarito-5.3.1.tgz -C font --strip-components=1; }
[ -f cap/00001.jpg ] || ffmpeg -v error -i ../assets/app-recording.mp4 -vf "fps=30,trim=0:40,scale=864:1920:flags=lanczos,unsharp=5:5:0.5" -q:v 3 cap/%05d.jpg
for i in 31 175; do [ -f aud/m$i.mp3 ] || curl -fsSL -o aud/m$i.mp3 https://assets.mixkit.co/music/$i/$i.mp3; done
for i in 1492 1490 1489 1109 2568 3109 3108 1143 2350 3005 1107 2014 1486 3124; do [ -f aud/s$i.mp3 ] || curl -fsSL -o aud/s$i.mp3 https://assets.mixkit.co/active_storage/sfx/$i/$i-preview.mp3; done
if [ ! -f launch.jpg ]; then
  [ -f ../assets/home-screen.png ] || { echo "Add your phone home screen screenshot as assets/home-screen.png, then run this again."; exit 1; }
  ffmpeg -v error -i ../assets/home-screen.png -vf "scale=1682:-1:flags=lanczos,unsharp=5:5:0.4" -q:v 2 launch.jpg
fi
echo Ready.
