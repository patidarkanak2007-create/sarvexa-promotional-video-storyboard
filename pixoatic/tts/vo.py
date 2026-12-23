# python3 tts/vo.py gen   (needs the Kokoro model files in the working folder)
import sys,re,json
from kokoro_onnx import Kokoro
import soundfile as sf,numpy as np
# "Pixoatic" below is only a stand-in word that gen() speaks as the product name, PO
L=[(0.25,"Not another coding agent.",2.6),(3.55,"Your newest teammate. Meet Pixoatic.",4.1),(8.25,"It takes ownership. Asks when it's blocked. Then picks right back up.",6.0),
(15.5,"A bug comes in. Pixoatic checks for duplicates, finds the root cause, and proves the fix.",7.6),(24.1,"When a reviewer comments, Pixoatic fixes the code and replies on the pull request.",7),
(33.2,"It sees your whole system: the code, the tickets, and the reasons behind them.",5.2),(38.85,"GitHub shows what's built. Issue tickets, what's planned. Knowledge base, why.",4.75),
(43.75,"Pixoatic connects all three into one living knowledge base.",3.8),(47.95,"Every root cause and every review feeds back in, so the next ticket starts smarter.",5.9),
(54.75,"Across legacy platforms and every customer variant, it's always on.",5.6),(62.1,"And you stay in control.",1.9),(64.1,"Every merge and every closure is a human decision.",4.2),
(69.8,"A new project? Onboarding takes around an hour.",3.1),(73.05,"Import it, and Pixoatic discovers your repositories and spaces.",3.8)]
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
TM=json.load(open('time.json'));inv=lambda t:float(np.interp(t,TM['S'],TM['B']))  # scene time -> film time
VO=.8*k.get_voice_style('am_onyx')+.2*k.get_voice_style('am_fenrir')  # deep voice, livelier delivery
def gen(t,v,sp):
    p=k.tokenizer.phonemize(t,'en-us'); p=p.replace(k.tokenizer.phonemize("Pixoatic").strip(),"pˈoʊ")
    a,sr=k.create(p,voice=v,speed=sp,is_phonemes=True); i=np.where(abs(a)>.01)[0]; return a[max(0,i[0]-400):i[-1]+2000],sr
if __name__=='__main__':
    if sys.argv[1]=='test':
        import librosa
        for v in sys.argv[2:]:
            a,sr=gen(L[3][1],v,1); sf.write(f'vo/t_{v}.wav',a,sr)
            f=librosa.yin(a.astype('f4'),fmin=50,fmax=300,sr=sr); print(v,'median f0',round(float(np.median(f)),1),'dur',round(len(a)/sr,2))
    else:
        r=[];ST=[inv(t0) for t0,*_ in L]
        for n,(t0,t,_) in enumerate(L):
            mx=(ST[n+1] if n<13 else 72)-ST[n]-.12;sp=1.12
            for _ in range(4):
                a,sr=gen(re.sub(r'\.$','!',t),VO,sp); d=len(a)/sr
                if d<=mx: break
                sp*=d/mx*1.02
            sf.write(f'vo/{n:02d}.wav',a,sr); r.append((n,round(ST[n],3),round(d,2),round(ST[n]+d,2),round(sp,2)))
        json.dump(r,open('vo/len.json','w')); print(*r,sep='\n')
