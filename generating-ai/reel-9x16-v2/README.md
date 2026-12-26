# Generating AI: 9:16 Reel, version 2

33.5 seconds, 24 fps. Replaces the first Reel, where another voice was laid over the presenter's lips.

- One voice throughout: the presenter's own, at the original speed. `py/lip8.py` and `py/lip8b.py` measure the match (audio 0 ms, picture within 1 frame).
- No photo cards. Every scene is full-screen moving footage of the presenter or the students.
- The projects and job support scenes have on-screen text, music and effects only, because the presenter does not say those lines.

`py/build8.py` sets the timeline, `mk8.py` generates `main.js`, `render.js` renders it (`DS=2` gives 2160x3840), and `py/score8.py` and `py/mix8.py` make the sound.

Clips, voices and finished videos are not stored here because this repository is public.
