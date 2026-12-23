# Decode Spark ad, 9:16

50 s, 1080 × 1920, 30 fps, Hindi voice. The finished video is not stored here; build it with the steps below.

- `website-106-points.md`: everything found on decodespark.in, as a list.
- `video/index.html`, `main.js`: the animation. `render.js`: frames to video. `mix.py`: sound. `logo.py`: logo parts.

## Build

1. `video/clips.sh` downloads the Pexels clips.
2. Put the Mixkit files named in `mix.py` in `video/aud/` (the URL pattern is in `../video/setup.sh`).
3. `video/build.sh` writes `output/DecodeSpark-Ad-9x16.mp4`.

Voice: Kokoro (`video/vo.py`, voice `hf_alpha`, speed 1.05). Footage: Pexels licence. Music and effects: Mixkit licence, check it before paid ads.
