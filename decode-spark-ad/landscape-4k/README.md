# Decode Spark ad, 16:9 4K version

Source for the 65 second landscape ad (3840 x 2160, 24 fps): 3D website opening, services, client sites, course completion certificate, 100% job support, contact details.

- `blender/shots3.py`: the AVIATOR 3D website and the helmet leaving the laptop. `shots2.py`: certificate, desktop and phone, checkout phones. Both use `../blender/lib.py` and `shots.py`.
- `web/edit2.html` is the edit, `web/time.js` holds the scene timing, `web/shot4.js` renders the frames.
- `voice/`: Hindi and Hinglish female voiceover (VoxCPM2). `mix4.py`: final sound mix. `fin4.sh`: export.

Assets not stored here: Flight Helmet model (Khronos glTF Sample Assets, CC0), sky from Poly Haven (CC0), Pexels footage (10150926, 10150927, 10150928, 7581165, 7581220), Mixkit footage, music and effects, the logo and the client website recordings.
The scripts use absolute paths to the folder they were made in.
