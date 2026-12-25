# Decode Spark: Generative AI course ad

See `landscape-4k/` for the later 76 second 4K version, which replaces the old contact number.

35 second vertical ad (1080 x 1920, 30 fps). This folder is a snapshot of the source. The finished video, supplied images, stock footage and voice files are not stored here because this repository is public.

- `main.js`, `index.html`: every scene, drawn per frame by `renderAt(t)`. Expected in a `www/` folder.
- `vo.json`, `py/data.py`: scene times, voice timing and captions.
- `py/shots.py`: turns the stills into parallax camera moves. `py/score.py`: original music. `py/mix.py`: final sound mix.
- `render.js`, `run.sh`: render the frames and join them with the audio.

Footage: Mixkit 41274, 41276, 41294 (Stock Video Free License). Sound effects: vidIQ library. Voice: Kokoro and Chatterbox. Font: Anek Devanagari.
