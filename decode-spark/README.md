# Decode Spark ad, 9:16

Version 2: 48.5 s, 1080 × 1920, 30 fps, Hindi voices. The finished video is not stored here; build it with the steps below.

- `website-106-points.md`: everything found on decodespark.in, as a list.
- `video/index.html`, `main.js`: the animation. `render.js`: frames to video. `mix.py`: sound. `logo.py`: logo parts.

## Build

1. `video/clips.sh` downloads the Pexels clips.
2. Put the Mixkit files named in `mix.py` in `video/aud/` (the URL pattern is in `../video/setup.sh`).
3. `video/build.sh` writes `output/DecodeSpark-Ad-v2-9x16.mp4`.

Voices: Kokoro (`video/vo.py`, lines and pitch in `script-hi.json`). Footage: Pexels licence. Music and effects: Mixkit licence, check it before paid ads.
