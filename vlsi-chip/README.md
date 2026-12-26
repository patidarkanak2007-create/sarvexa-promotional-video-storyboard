# VLSI Chip: Decode Spark VLSI Developer & Chip Design Course ad

1 min 46 s, 16:9, 3840 x 2160, 30 fps. Hindi and English voiceover with subtitles.

| File | What it does |
| --- | --- |
| `img/` | Logo. The 13 supplied photos (`01.jpg` to `13.jpg`, in the order sent) are not stored in this repository |
| `tts/say.py` | Voiceover (Kokoro, female voice `hf_alpha`); output in `tts/hf_alpha` |
| `prep.py` | Upscales photos and estimates depth |
| `plates.py` | Orbit camera moves over the photos; shot list and timing |
| `web/chip3d.html` | 3D exploded chip package |
| `web/cert.html` | 3D course completion certificate (sample design) |
| `web/ad.html` | Text, glass widgets, code carousel, comment box, collage, end card, subtitles |
| `mix.py` | Voice, music and effects |
| `build.sh` | Full render into `../output` |

## Rebuild

1. Put the photos in `img/`, then run `./setup.sh`. It downloads the fonts, three.js, models, music and effects.
2. `./build.sh` renders the film.

One frame: `python plates.py 900 901`, then `node render.js stills 30`.

Music and effects are from Mixkit; three office photos are from Pexels. Check the licence before paid advertising.

## Character version (sample)

`web/char.js` is Ananya, a 3D character built in code. `web/story.html` is the 15 s sample scene: no photos, lip sync from `web/lip.json`. Render with `S=1 node story.js 0 462 1`, mix with `mix_sample.py`.

## Creator-style reel (9:16)

`buildreel.sh` makes the 57 s vertical ad: `planreel.py` (timeline), `reelbg.py` (footage), `web/reel.html` (graphics).

## Sales cut

`buildsell.sh` makes the 54 s sales version: hook, course, syllabus, certificate, job support, offer, enroll. The script is in `sell_lines.py`, the shot list in `plansell.py`.

## High-energy cut

`buildfast.sh` makes the 76 s version: voice at 1.2x, cuts on the beat, word-by-word captions. `plan.py` holds the shot list. Music: Mixkit "Trap Electro Vibes".

## Footage

The ad uses moving footage, not photos (`footage.py`). Clips from Pexels: Ketut Subiyanto (4332771, 4333090, 4333472), A frame in motion (10271738, 10220594), Mikhail Nilov (9198446, 9198259), Pavel Danilyuk (8061455), RDNE Stock project (7581162), Tech Box Hindi (31003345), Azhaan Bashmil (31155915), Tima Miroshnichenko (6754834), Route4Design Agency (35977437).

The people are stock models. Do not present them as Decode Spark students or staff.
