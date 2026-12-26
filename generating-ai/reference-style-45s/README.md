# Generative AI course ad, coaching-ad style (9:16, 49 s, 24 fps)

Structure taken from two coaching ads: presenter to camera, proof screens, one yellow keyword at a time, a pill on every scene, call to action.

- Presenter lines use the voice from the original clips, played at their own frame rate so lips stay in sync.
- Her original background is removed with a video matte (`matte.py`, RobustVideoMatting) gated by a still matte (`lite.py`, `pass2.py`, BiRefNet lite), then replaced with moving office footage (`comp13.py`).
- Five extra lines (projects, syllabus, classrooms, support, certificate) are a synthetic female voice over graphics (`svo11.py`, `svo12.py`).
- The certificate is the supplied picture; `cert.py` replaces its placeholder text and fixes the misspelt signature label.
- Course facts come from the course page (`site2.js`). No batch date, seat count, salary or faculty is claimed.

Order: `matte.py`, `lite.py`, `pass2.py`, `comp13.py`, `svo11.py`, `svo12.py`, `cert.py`, `build12.py`, `score12.py`, `mix12.py`, `run13.sh`.
Clips, voices, fonts and rendered video are not in the repository.
