# Decode Spark: Cyber Security Course ad

Two cuts, 25 fps: 16:9 (3840 x 2160, 62 s, `src-16x9/`) and the earlier vertical one (1080 x 1920, 30 s, `src/`). The finished MP4s are not stored here.

`src-9x16-full/` is the 62 s cut in 1080 x 1920, with the same audio mix as the 16:9 cut.

`mix-30s.py` in that folder mixes the 30 s cut; its `Q` list holds the frame ranges taken from the 62 s video. Frames 945-1065 are re-rendered with no caption after 41.6 s.

The 16:9 cut adds the certificate, 100% Job Support and the new contact ending. Render it with `WEB=<page folder> DSF=2 node render.js x <start> <end> out.mp4`.

- `src/index.html`: all scenes, timing, text and subtitles. `render.js` renders it frame by frame.
- `src/mix.py`: voice, music and sound effects mix.
- `src/say.py`: Hindi/English voiceover (VoxCPM2). Recorded lines are in `voiceover/`.
- `src/prep.py`, `matte.py`, `up.py`, `upimg.py`: paper textures, cut-outs, logo pieces and upscaling.

Footage (Mixkit IDs): 17585, 24033, 23673, 23161, 4915, 23232; the 16:9 cut also uses 23006 and 46755. Music: Mixkit 464 "Sci-Fi Score". Sound effects: Mixkit.
The client's photos and logo are not stored in this repository.
