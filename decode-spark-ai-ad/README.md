# Decode Spark: Artificial Intelligence Course ad

37 s, 1080 × 1920, 30 fps. The finished video goes in `output/`, which is not committed.

| File | Purpose |
| --- | --- |
| `web/app.js`, `web/index.html` | The animation. `seek(t)` draws the frame at `t` seconds. |
| `web/cfg.js` | Scene times and subtitles (Hindi in Roman script) |
| `shot.js` | Renders stills (`still 1,2,3`) or frames (`frames 0 1110 4 <worker>`) |
| `depth.py`, `prep.py`, `det.py` | Depth maps and cut-outs, logo layers, object detection |
| `tts/` | Voiceover takes used (Chatterbox Multilingual, synthetic reference voice) |
| `mix.py` | Music, voice and sound effects |

This repository is public, so the supplied images, the logo, the stock clips and the models are left out. A rebuild needs them, and the prep scripts expect the original upload file names in `uploads/`.

## Credits

- Footage (Pexels): Geancarlo Peruzzolo 18868077, Sandin Redzo 41301003, Mikhail Nilov 9198352, Mizuno K 12893579, Pavel Danilyuk 8328148, Sora Shimazaki 5925283
- Music and most sound effects: Mixkit ("Ramp It Up"). Check the Mixkit licence before running paid ads.
- Fonts: Anek Latin and Anek Devanagari (OFL)
