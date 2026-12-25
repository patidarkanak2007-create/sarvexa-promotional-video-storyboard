# Generating AI: Decode Spark 9:16 Reel

Source for the 43 second vertical Reel that uses the client's own 10 clips with the Decode Spark script and female voiceover.

- `main.js`, `index.html`, `data.json`, `logo.json`: the animated page; `renderAt(t)` draws any moment. `mk5.py` generates `main.js`.
- `render.js`: turns the page into stills or video (`DS=2` gives 2160x3840).
- `py/segs.py`: which clip plays when, how it is cropped, and the word timings that sync it to the voice.
- `py/clipup.py`, `py/interp.py`: upscale the 360p clips and retime them to 30 fps.
- `py/hyb.py`, `py/mod.py`: cut out the presenter for the orbit scene.
- `py/reelvo.py`, `build4.py`, `score4.py`, `mix4.py`: voice, timeline, music and mix.

Effects: orbit, glass widgets, white collage, comment box.

Clips, voice, images, fonts and finished videos are not stored here because this repository is public. The scripts expect them in the original working folder, so this folder alone does not render the video.
