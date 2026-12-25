# Decode Spark: 3D Website Development Course ad

Source for the 38.75 s vertical ad (1080 x 1920, 24 fps).

- `blender/`: ray-traced shots (Blender Cycles through the `bpy` package). `shots.py <shot> <percent> <samples> all`
- `web/gen.js`: the original website designs shown on screens. `web/edit.html` is the timeline, `web/shot.js` renders its frames.
- `plate.py`: replaces the green monitor in the developer footage. `blurnum.py`: removes the phone number in the Legacy Linq clip.
- `voice/`: Hindi voiceover (VoxCPM2). `mix.py`: music, effects and voice mix.
- `fin.sh`: final export.

The scripts use absolute paths to the working folder they were made in, so change those paths before running.
The logo, client website recordings and Mixkit footage and music are not stored here.
