# Polite Liar: 25 s Reel

2160 × 3840, 30 fps, seamless loop. No generated images: people are Pexels footage, the bot is drawn in code (`app.js`).

- `mix2.py` places the voice takes, writes `cfg.js` (timing) and `p.srt`, and mixes the sound. It reuses helpers from `../mix.py`.
- `mat.py` cuts the presenters out with Robust Video Matting. `shot2.js` renders the frames.
- Footage (Pexels, A frame in motion): 10150929, 10166643, 10515026, 10149181. Music and most effects: Mixkit.
