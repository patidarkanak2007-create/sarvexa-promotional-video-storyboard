# Sarvexa promotional video

Storyboard and source for the Sarvexa app promo videos, in Hindi and English.

| Folder | Contents |
| --- | --- |
| `storyboard/` | The approved 12-scene storyboard. Open `index.html`. |
| `assets/` | The app screen recording and splash screen. |
| `video/` | Animation, voiceover and sound mix source. |

## Two versions

- **Dark cinematic, 4K (current):** `dark.html`, `main2.js`, `render2.js`, `mix2.py`. 1 min 40 s, 2160 × 3840.
- **Bright, 1080p (first):** `index.html`, `main.js`, `render.js`, `mix.py`. 1 min 41 s.

The bright videos already delivered show a "Painting" card where "Meditation" should be. The source here has the fix.

## Build

Needs Node with Playwright and Chromium, Python 3, ffmpeg and curl.

1. Save the phone home screen screenshot as `assets/home-screen.png`. It is kept out of this public repository because it shows other installed apps.
2. Run `video/setup.sh`.
3. Run `video/build-4k.sh`. The videos appear in `output/`.

Check single frames with `S=1 node render2.js en stills 7,30,60 frame-` from `video/`.

## Notes

- Voiceover: Kokoro (`tts/say.py`). The recorded lines are in `tts/en` and `tts/hi`.
- Music and sound effects come from Mixkit and are downloaded by `setup.sh`, not stored here. Check their licence before running paid ads.
- Still needed: a sharper app recording, the original logo file, the store name for the closing line, and corrected "Purifer", "Prefered Trainer" and Air Conditioner entries in the app.

## Pixoatic film

`pixoatic/` holds a separate 81 s, 1920 × 1080, 60 fps film. Run `pixoatic/build.sh`; it needs Node with Playwright, Python 3, ffmpeg and bc. `scenes.js` has the 12 scenes, `boot.js` the captions, `mix.py` the sound, `tts/` the voice scripts. Check frames with `node render.js stills 5,20,60 frame-`. Music and effects come from Mixkit: check their licence before paid ads.

`pixoatic/film2/` is part two of that film (5:28), about what else PO does. Run `pixoatic/setup.sh`, then from `pixoatic/`: `python3 film2/mix.py` for the sound, `film2/seg.sh` for the picture. `s1.js`, `s2.js` and `s3.js` hold the 24 scenes, `models.js` the 3D objects (three.js), `lines.py` the script. `vo.py` makes the voice, `layout.py` the timing, `hits.js` the effect times.
