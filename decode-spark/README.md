# Decode Spark ad

Version 5: 75.5 s, 30 fps, one Hindi female voice. Sizes: 2160 × 3840 (reels, 4K), 1080 × 1920 and 3840 × 2160 (landscape). The finished videos are not stored here; build them with the steps below.

- `website-106-points.md`: everything found on decodespark.in, as a list. The phone number there is the one on the website; the ad uses 7415525567, given by the owner.
- `video/main.js`, `index.html`: the animation. `sync.js`: scene, voice and word times. `render.js`: frames to video. `mix.py`: sound. `logo.py`: logo parts.

## Build

1. `video/clips.sh` downloads the Pexels clips.
2. Put the Mixkit files named in `mix.py` in `video/aud/` (the URL pattern is in `../video/setup.sh`).
3. `video/build.sh reel4k` makes the 9:16 4K video (run `video/clips.sh 4k` first), `video/build.sh` the 9:16 HD one, `video/build.sh 4k` the 16:9 one. They go to `output/`.

Voice: Veena, speaker maitri, Apache 2.0 (`video/vo.py`, lines in `script-hi.json`). Footage: Pexels licence, nine clips are 4K, the others are HD and enlarged. Music and effects: Mixkit licence, check it before paid ads. The certificate is a sample design.

## SPARK reel

25 s, 2160 × 3840: `video/spark-build.sh` (first `video/clips.sh`, `video/clips.sh 4k`, `video/spark-clips.sh`). Scenes: `video/spark.js`, times: `video/spark-sync.js`, sound: `video/spark-mix.py`, voice lines: `video/tts-spark/`. Script: `reel-scripts-5-tracks.md`. The final fee stays masked.

## Admission ad (31 s, 9:16, 4K)

`cd decode-spark/video && bash admission-build.sh` renders `admission.html` to `output/DecodeSpark-Admission-Ad-9x16-4K.mp4` (clips: `clips.sh 4k` and `spark-clips.sh`; set `PY` to a Python with numpy and soundfile). Times are in `admission-sync.js`, voice lines in `tts-admission/`.

## Posters (23 + a 10-page carousel, 4:5)

`cd decode-spark/poster && node render.js` writes 3240 x 4050 PNGs to `output/posters/` (1-5 `posters.html`, 6-15 `posters2.html`, 16-23 `posters3.html`, 24-33 `posters4.html`, `posters5.html` (34-36, after three reference posters; `office-me.jpg` from `scene.py` with the owner's desk photo, `person-matte.png` from `matte.py` with the crossed-arms photo, `hand-free.png` from `hand.py` with Pexels photo 6373876; none is in git), `posters6.html` (37-40, New Year 2027: `person-desk.png` from `desk.py`, `office-ny.jpg` from `scene.py ... low`, `keys-flat.png` from `keys.js flat`, `person-full.png` and `person-stand.png` from `matte.py`, `keys.png` from `keys.js` with the npm package three copied to `poster/three`, `robot.png` cut from Pexels photo 6153354, mirrored; none is in git): the Data Analyst carousel, 5:7, 3240 x 4536, palette #101827 #F28A19 #FFFFFF). Not stored here, needed first: `person.png` (cut-out of the owner's photo, 1882 x 3344), `person-pocket.png` (second pose, 986 x 3344), their `-navy.png` versions (`shirt.py`), `curtain.png` (`curtain.py`), `qr.svg` (QR of https://decodespark.in), `cert-photo.jpg` (copy from `video/`) and `chair.jpg` (Pexels photo 18721873).
