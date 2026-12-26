# Rohan story, 3D character version (60 s, 1080x1920)
- `char.js` character rig (face, lids, brows, lip shapes, arm IK, legs); `stage.js` sets, lights and acting per scene
- Bundle: `npm i three@0.170 esbuild`, then `esbuild stage.js --bundle --minify --outfile=stage.bundle.js`
- `time.py` cues from the voice, `mix.py` audio and the lip-sync envelope, `build.py` page, `render.js` frames, `go.sh` full render
- Media, logo and voice files are kept out of the repository. No photos or stock footage are used.
