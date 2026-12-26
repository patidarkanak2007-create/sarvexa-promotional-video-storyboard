# Decode Spark Coaching: FDE course ad

45 s, 2160 x 3840, 30 fps. Source for the ad; the finished video is written to `output/`, which is not stored in git.

| File | What it does |
| --- | --- |
| `retake.py`, `pick.py` | Voiceover: deep male voice, several takes per line, then the chosen takes (Chatterbox) |
| `phon.py`, `score.py` | Pronunciation check: compares the sounds spoken with the sounds expected |
| `cert.py` | Certificate scene with the supplied logo |
| `tts.py`, `tts_hi.py` | First English voice (replaced) and an unfinished Hinglish voice |
| `words.py` | Word times for the captions |
| `mix.py` | Voice, music and effects; writes the cut times and `timeline.json` |
| `depth.py`, `sr.py` | Depth maps and upscaling for the supplied photos |
| `shots.py` | Background plate for every frame |
| `ad.html`, `render.js` | Captions, titles, end card and frame render |
| `build.sh` | Joins everything |
| `logo-original.png` | The supplied logo, unchanged |

Run order: `depth.py`, `sr.py`, `cert.py`, `retake.py`, `score.py`, `pick.py`, `words.py`, `mix.py`, `shots.py`, `render.js`, `build.sh`, all from `decode-spark/work`.

Models, photos and stock files are not stored here. Music (track 634), effects and stock footage are from Mixkit, whose free licences allow online ads. The music licence does not cover TV or radio.
