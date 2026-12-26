# Decode Spark AI course ad (28 s, 9:16, 4K)

One narrator voice; nobody on screen is meant to be speaking. Every phrase appears on screen at the word that says it.

1. `ad.py` makes the voice lines (Chatterbox Multilingual).
2. `mat5.py` cuts people out of the footage (RobustVideoMatting); `rem.py` tightens the edges.
3. `mix5.py` writes `cfg.js` (scene and word times), captions and the audio mix. It reuses helpers from `../mix.py` and `../drama/`.
4. `shot5.js frames 0 849 3 i` with `DSF=2` renders the frames; ffmpeg encodes them.

Not in this repository: logo, fonts, music, sound effects, footage and the finished video.
Footage (Pexels, "A frame in motion"): 10149023, 10149025, 10149026, 10149028, 10149030, 10149031, 10149177, 10149187, 10149189, 10150928, 10220589, 10220593, 11194546
