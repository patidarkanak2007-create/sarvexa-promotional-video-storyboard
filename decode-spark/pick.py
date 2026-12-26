# final takes -> vf/: trims, one consistent deep pitch (about 95 Hz)
import subprocess,os,soundfile as sf,sys;sys.path.insert(0,'.')
from f0 import f0
os.makedirs('vf',exist_ok=True)
P={'01':'dv/01a_2','02':'dv/02a_1','03':'dv/03a_2','04':'dv/04a_1','05':'dv/05d_5','06':'dv/06a_1','08':'dv/08b_1','09':'dv/09a_1','10':'dv/10a_2','11':'dv/11b_4',**{f's{i}':f'sg/{i}' for i in range(1,7)}}
T={'05':float(sys.argv[1])}
for k,p in P.items():
    a,sr=sf.read(p+'.wav');a=a[int(T.get(k,0)*sr):];sf.write('t.wav',a,sr);h=f0(a,sr);r=.78 if k=='s1' else min(1,max(.89,95/h))
    subprocess.run(['ffmpeg','-v','error','-y','-i','t.wav','-af',f'rubberband=pitch={r:.4f}:formant={"preserved" if k=="s1" else "shifted"}:pitchq=quality,bass=g=2.5:f=120:w=0.7','-ar','24000',f'vf/{k}.wav'],check=True)
    b,s2=sf.read(f'vf/{k}.wav');print(k,round(h),'->',round(f0(b,s2)),'Hz',round(len(b)/s2,2))
