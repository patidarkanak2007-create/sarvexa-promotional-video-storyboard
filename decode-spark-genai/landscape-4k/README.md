# Decode Spark: Generative AI course ad, landscape 4K

76 second landscape version (3840 x 2160, 30 fps) with a female voice, a course completion certificate section, a 100% Job Support section and new contact details. Source only: the finished video, photos, footage and voice files are not stored here because this repository is public.

- `main.js`, `index.html`: every scene, drawn per frame by `renderAt(t)`. Expected in a `w2/` folder.
- `py/lines2.py`, `fem.py`, `fix.py`: script and voice takes. `pick.json`, `anchors.json`: chosen takes and word times.
- `py/build2.py`: builds the timeline and captions from the real voice lengths. `py/score2.py`: original music. `py/mix2.py`: final mix.
- `py/shots2.py`: parallax camera moves. `render2.js`, `run2.sh`: render at 4K in parallel parts.

The certificate is a sample design with a placeholder name. Job support is career guidance and support, not a job guarantee.

Footage: Mixkit 41276 (Stock Video Free License). Photos: Pexels 4308102, 7129651, 16659308, 18848927, 7752846, 8171166 (Pexels License). Sound effects: vidIQ library. Voice: Kokoro and Chatterbox (synthetic). Fonts: Anek Devanagari, Cinzel, Caveat.
