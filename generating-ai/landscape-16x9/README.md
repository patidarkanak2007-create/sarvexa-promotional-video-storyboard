# Generating AI: 16:9 version

48 seconds, 24 fps. The presenter shots run at their original speed with the presenter's own voice, so the lips match. `py/lipchk.py` measures this: 0 frames of drift in all four shots. Four lines without the presenter on screen use the Decode Spark female voice, because the source clips had a male voice there.

- `py/build6.py`: timeline, captions and which clip frames play when. `mk6.py` generates `main.js`; `render.js` renders it (`DS=2` gives 3840x2160).
- `py/sep.py` separates the presenter's voice from the clip music; `py/score6.py` and `py/mix6.py` make the music and the mix.
- `py/up16.py`, `up6b.py`, `fg6.py`: upscaling and the presenter cut-out for the orbit scene.

Clips, voices and finished videos are not stored here because this repository is public.
