# Ai: Decode Spark Artificial Intelligence Course ad

70 s, 30 fps, in two layouts from one page: 16:9 at 3840 × 2160 (`index.html?ls`) and 9:16 at 2160 × 3840. The finished video goes in `output/`, which is not committed.

| File | Purpose |
| --- | --- |
| `web/app.js`, `web/index.html` | The animation. `seek(t)` draws the frame at `t` seconds. |
| `web/cfg.js` | Scene times and subtitles (Hindi in Roman script) |
| `shot.js` | Renders stills (`still 1,2,3`) or frames (`frames 0 2100 4 <worker>`); `DSF=2` renders 4K and `LS=1` selects the landscape layout |
| `render.sh` | Renders and encodes both layouts |
| `depth.py`, `prep.py`, `det.py` | Depth maps and cut-outs, logo layers, object detection |
| `tts/` | Female voiceover takes used (Chatterbox Multilingual, synthetic reference voice) |
| `mix.py` | Music, voice and sound effects |

This repository is public, so the supplied images, the logo, the stock clips and the models are left out. A rebuild needs them, and the prep scripts expect the original upload file names in `uploads/`.

## Credits

- Footage (Pexels): Geancarlo Peruzzolo 18868077, Sandin Redzo 41301003, A frame in motion 10150922, 10150923, 10150927, 10150928, 10150929, 10166643
- Music and most sound effects: Mixkit ("Ramp It Up"). Check the Mixkit licence before running paid ads.
- Fonts: Anek Latin, Anek Devanagari and Caveat (OFL)
