# Decode Spark: Artificial Intelligence Course ad

70 s, 30 fps, in two layouts from one page: 16:9 at 3840 × 2160 (`index.html?ls`) and 9:16 at 1080 × 1920. The finished video goes in `output/`, which is not committed.

| File | Purpose |
| --- | --- |
| `web/app.js`, `web/index.html` | The animation. `seek(t)` draws the frame at `t` seconds. |
| `web/cfg.js` | Scene times and subtitles (Hindi in Roman script) |
| `shot.js` | Renders stills (`still 1,2,3`) or frames (`frames 0 2100 4 <worker>`); `LS=1 DSF=2` selects the 4K landscape layout |
| `render.sh` | Renders and encodes both layouts |
| `depth.py`, `prep.py`, `det.py` | Depth maps and cut-outs, logo layers, object detection |
| `tts/` | Female voiceover takes used (Chatterbox Multilingual, synthetic reference voice) |
| `mix.py` | Music, voice and sound effects |

This repository is public, so the supplied images, the logo, the stock clips and the models are left out. A rebuild needs them, and the prep scripts expect the original upload file names in `uploads/`.

## Credits

- Footage (Pexels): Geancarlo Peruzzolo 18868077, Sandin Redzo 41301003, Mikhail Nilov 9198352, Mizuno K 12893579, Pavel Danilyuk 8328148, Sora Shimazaki 5925283, 7683487
- Music and most sound effects: Mixkit ("Ramp It Up"). Check the Mixkit licence before running paid ads.
- Fonts: Anek Latin, Anek Devanagari and Caveat (OFL)
