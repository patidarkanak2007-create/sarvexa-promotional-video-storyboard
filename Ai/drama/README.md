# Drama reel: 30.8 s, 2160 × 3840

Client, engineer, AI bot and trainer each speak their own lines.

- `lip.py` measures lip opening in the footage. `al.py` finds the part of each take, and the playback speed, that best fits each spoken line. Faces are never altered; only the timing changes.
- `mat3.py` cuts the actors out, `mix3.py` writes the timing and mixes the sound (reusing `../mix.py` and `../polite-liar/mix2.py`), `shot4.js` renders frames.
- Footage (Pexels, A frame in motion): 10149181, 11194551, 10515020, 10515022, 10515023, 10515026, 10271743, 10150923, 10150928, 10150929, 10166640. Music and most effects: Mixkit. Voices are synthetic.
