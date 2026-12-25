#!/bin/bash
# Fetches everything not stored in the repository, then prepares stills, logo and 3D frames.
set -e; cd "$(dirname "$0")"; mkdir -p t font aud models web/env work/st work/seg
npm pack three@0.160.0 @fontsource/poppins@5.3.1 @fontsource/caveat @fontsource/cinzel; for f in *.tgz; do mkdir -p t/$f; tar xzf $f -C t/$f; done
J=t/three-0.160.0.tgz/package; cp $J/build/three.module.js web/; cp $J/examples/jsm/environments/RoomEnvironment.js $J/examples/jsm/geometries/RoundedBoxGeometry.js web/env/
for w in 500 600 700; do cp t/fontsource-poppins*/package/files/poppins-{devanagari,latin}-$w-normal.woff2 font/; done; cp t/fontsource-poppins*/package/files/poppins-latin-800-normal.woff2 font/
cp t/fontsource-caveat*/package/files/caveat-latin-600-normal.woff2 t/fontsource-cinzel*/package/files/cinzel-latin-{600,700}-normal.woff2 font/
mkdir -p work/px; for i in 4308099 4963448 4308091; do curl -fsSL -o work/px/$i.jpg "https://images.pexels.com/photos/$i/pexels-photo-$i.jpeg?auto=compress&cs=tinysrgb&w=4400"; done
curl -fsSL -o models/midas.onnx https://github.com/isl-org/MiDaS/releases/download/v2_1/model-f6b98070.onnx
curl -fsSL -o models/esr.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
for f in kokoro-v1.0.onnx voices-v1.0.bin; do curl -fsSL -o tts/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
curl -fsSL -o aud/m31.mp3 https://assets.mixkit.co/music/31/31.mp3
for i in 1492 1490 1489 2568 3109 3108 1143 2350 3005 1486; do curl -fsSL -o aud/s$i.mp3 https://assets.mixkit.co/active_storage/sfx/$i/$i-preview.mp3; done
python3 -m venv tts/env; tts/env/bin/pip -q install kokoro-onnx soundfile onnxruntime onnx opencv-python-headless
tts/env/bin/python prep.py 01 02 03 04 05 06 07 08 09 10 11 12 13 p1 p2 p3; tts/env/bin/python logo.py; node chip3d.js 0 150 1; node cert.js main 0 425 1; node cert.js end 0 87 1
echo Ready.
