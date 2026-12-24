# Voices: Kokoro. Each line is [voice, speed, pitch up in semitones, text]. Needs kokoro-v1.0.onnx and voices-v1.0.bin in the folder given.
import sys,json,os,subprocess,onnxruntime as rt,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
M=sys.argv[1];k=Kokoro.from_session(rt.InferenceSession(M+'/kokoro-v1.0.onnx',providers=['CPUExecutionProvider']),M+'/voices-v1.0.bin')
os.makedirs('tts',exist_ok=True)
for i,(v,s,p,t) in enumerate(json.load(open('script-hi.json')),1):
    a,sr=k.create(t,voice=v,speed=s,lang='hi');j=np.where(abs(a)>.01)[0];sf.write('/tmp/_v.wav',a[max(0,j[0]-400):j[-1]+1800],sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/_v.wav','-af',f'rubberband=pitch={2**(p/12):.5f}:formant=shifted:pitchq=quality:transients=smooth' if p else 'anull',f'tts/{i:02d}.wav'],check=True)
    print(i,round(sf.info(f'tts/{i:02d}.wav').duration,2))
