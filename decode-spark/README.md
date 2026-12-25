# Decode Spark: VLSI Developer & Chip Design Course ad

58 s, 16:9, 3840 x 2160, 30 fps. Hindi and English voiceover with subtitles.

| File | What it does |
| --- | --- |
| `img/` | Logo. The 13 supplied photos (`01.jpg` to `13.jpg`, in the order sent) are not stored in this repository |
| `tts/say.py` | Voiceover (Kokoro, voice `hm_omega`); output in `tts/hm_omega` |
| `prep.py` | Upscales photos and estimates depth |
| `plates.py` | Orbit camera moves over the photos; shot list and timing |
| `web/chip3d.html` | 3D exploded chip package |
| `web/ad.html` | Text, glass widgets, code carousel, comment box, collage, end card, subtitles |
| `mix.py` | Voice, music and effects |
| `build.sh` | Full render into `../output` |

## Rebuild

1. Put the photos in `img/`, then run `./setup.sh`. It downloads the fonts, three.js, models, music and effects.
2. `./build.sh` renders the film.

One frame: `python plates.py 900 901`, then `node render.js stills 30`.

Music and effects are from Mixkit. Check the licence before paid advertising.
