# Generative AI course ad, coaching-ad style (9:16, 45 s, 24 fps)

Structure taken from two coaching ads: presenter to camera, proof screens, one yellow keyword at a time, a pill on every scene, call to action.

- Presenter lines use the voice from the original clips, played at their own frame rate so lips stay in sync.
- Her original background is removed with RobustVideoMatting (`matte.py`) and replaced with moving office footage (`comp11.py`).
- Four extra lines (projects, syllabus, classrooms, support) are a synthetic female voice over graphics (`svo11.py`).
- Course facts come from the course page (`site2.js`). No batch date, seat count, salary or faculty is claimed.

Order: `matte.py`, `comp11.py`, `svo11.py`, `build11.py`, `score11.py`, `mix11.py`, `run11.sh`.
Clips, voices, fonts and rendered video are not in the repository.
