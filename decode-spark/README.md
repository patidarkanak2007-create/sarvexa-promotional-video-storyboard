# Decode Spark ad

Version 4: 75.5 s, 30 fps, one Hindi female voice, in two shapes: 1080 × 1920 (reels) and 3840 × 2160 (landscape). The finished videos are not stored here; build them with the steps below.

- `website-106-points.md`: everything found on decodespark.in, as a list. The phone number there is the one on the website; the ad uses 7415525567, given by the owner.
- `video/main.js`, `index.html`: the animation. `sync.js`: scene, voice and word times. `render.js`: frames to video. `mix.py`: sound. `logo.py`: logo parts.

## Build

1. `video/clips.sh` downloads the Pexels clips.
2. Put the Mixkit files named in `mix.py` in `video/aud/` (the URL pattern is in `../video/setup.sh`).
3. `video/build.sh` makes the 9:16 video, `video/build.sh 4k` the 16:9 one. Both go to `output/`.

Voice: Veena, speaker maitri, Apache 2.0 (`video/vo.py`, lines in `script-hi.json`). Footage: Pexels licence, filmed at up to 1080p or 4K, so in the 4K video text and graphics are true 4K and most footage is enlarged. Music and effects: Mixkit licence, check it before paid ads. The certificate is a sample design.
