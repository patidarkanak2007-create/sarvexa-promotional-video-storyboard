# Aryan: Gen AI batch story Reel

86 seconds, 1080x1920 at 30 fps. One female narrator tells the whole story; nobody speaks on screen.

- `py/emo.py`: the script with the emotion, speed and pauses for each line. `py/svo2.py` voices it.
- `py/build7.py`: picks the takes and times every scene and caption to the spoken words (`data.json`).
- `main.js`: the scenes. `render.js` renders them (`DS=2` gives 2160x3840).
- `py/score7.py`, `py/mix7.py`: music, effects and mix.

The final price is never shown. The story is marked "Illustrative story" on screen. Clips, voices and finished videos are not stored here because this repository is public.
