#!/bin/bash
# Downloads the music and sound effects (Mixkit), which are not stored here.
set -e; cd "$(dirname "$0")"; mkdir -p aud
for i in 53 706; do [ -f aud/$i.mp3 ] || curl -fsSL -o aud/$i.mp3 https://assets.mixkit.co/music/$i/$i.mp3; done
for i in 1143 1489 1490 1492 1109 2568 3005 3108 3109 3124; do [ -f aud/s$i.mp3 ] || curl -fsSL -o aud/s$i.mp3 https://assets.mixkit.co/active_storage/sfx/$i/$i-preview.mp3; done
