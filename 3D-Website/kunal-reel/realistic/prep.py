# clip frames -> exactly the scene's length, one steady colour from first to last frame.  args: scene ...
import cv2,numpy as np,glob,json,os,sys
C={s['k']:s for s in json.load(open('rk/cut.json'))['S']}
def pick(k,n,L):
    if k=='s9':return list(range(n+5,5,-1))                    # opening clip backwards: last frame meets the first one
    if k=='s4':                                              # only the part where he faces the camera, there and back
        a=list(range(L-1,63,-1));b=a+a[::-1][1:-1];return [b[i%len(b)] for i in range(n)]
    a=list(range(6,L));b=a+a[::-1][1:-1];return [b[i%len(b)] for i in range(n)]   # skip the first frames, where the colour is still settling
lab=lambda i:cv2.cvtColor(i.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
st=lambda l:np.r_[l.mean((0,1)),l.std((0,1))]
for k in sys.argv[1:]:
    src='s1' if k=='s9' else k;F=sorted(glob.glob(f'rk/fr_{src}_2/*.png'));n=C[k]['n'];ix=pick(k,n,len(F));o=f'rk/in_{k}';os.makedirs(o,exist_ok=True)
    s=np.array([st(lab(cv2.resize(cv2.imread(f),(136,240),interpolation=cv2.INTER_AREA))) for f in F]);med=np.median(s[12:],0);t=.5*s[0]+.5*med;t[1:3]=s[0,1:3]
    # after the settling-in, use one fixed correction so his own movement does not pump the picture
    w=np.clip((np.arange(len(F))-6)/8,0,1)[:,None];u=s*(1-w)+med*w
    for j,i in enumerate(ix):
        l=lab(cv2.imread(F[i]));l=(l-u[i,:3])*(t[3:]/u[i,3:])+t[:3];b=cv2.cvtColor(l.astype(np.float32),cv2.COLOR_LAB2BGR)
        cv2.imwrite(f'{o}/{j:04d}.png',(b.clip(0,1)*255).round().astype(np.uint8))
    print('IN',k,n,s[0].round(1),med.round(1),flush=True)
