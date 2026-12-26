# Decode Spark AI course ad (28 s, 9:16, 4K)

One narrator voice; nobody on screen is meant to be speaking. Every phrase appears on screen at the word that says it.

1. `ad.py` makes the voice lines (Chatterbox Multilingual).
2. `mat5.py` cuts people out of the footage (RobustVideoMatting); `rem.py` tightens the edges.
3. `mix5.py` writes `cfg.js` (scene and word times), captions and the audio mix. It reuses helpers from `../mix.py` and `../drama/`.
4. `shot5.js frames 0 849 3 i` with `DSF=2` renders the frames; ffmpeg encodes them.

Not in this repository: logo, fonts, music, sound effects, footage and the finished video.
Footage (Pexels, "A frame in motion"): 10149023, 10149025, 10149026, 10149028, 10149030, 10149031, 10149177, 10149187, 10149189, 10150928, 10220589, 10220593, 11194546

## Version 2

`ad2.py` re-records the lines that say "AI" as "ए आई" (`fm.py` checks that each one starts with the "ए" vowel). `mix6.py` replaces `mix5.py`: scene cuts sit on the half beat of the music. `wowfix.py` removes grey background left around the hair. The page now matches version 2 (856 frames).
Extra footage: 10166643, 10220594, 10515014

## Version 3 (`v3/`)

No cut-out people and no shake: every shot is full-screen footage from real locations. Voice, timing and audio are the same as version 2. `ext.sh`, then `ext2.sh`, list the clip, start time, length and crop of each shot; `mk7.py` derives the page from the version 2 page.
Footage (Pexels): 7581342, 7581345, 7581373, 10150922, 10150923, 10150928, 10150929, 10166640, 10166643, 10220589, 10220591, 10220593, 10220594, 10220595, 10220597

## Version 4 (`v4/`)

Direct-to-viewer script with split screens, proof cards, a fixed "Admission open" strip and a comment form. `v4.py` records the lines, `mix8.py` sets the timing, captions and audio, `cert.py` prepares the supplied certificate picture, `shot8.js` renders the page. Footage is the same as version 3.
