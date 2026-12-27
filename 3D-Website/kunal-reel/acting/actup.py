# lip-synced clip -> sharper 2x..4x picture (Real-ESRGAN general x4v3, BSD), written on the cut's frame numbers.  args: scene w/n
import torch,cv2,sys,glob,json,os,numpy as np,time
from torch import nn
torch.set_num_threads(int(os.environ.get('TH','4')));C=0
b=[nn.Conv2d(3,64,3,1,1),nn.PReLU(64)]
for _ in range(32):b+=[nn.Conv2d(64,64,3,1,1),nn.PReLU(64)]
b+=[nn.Conv2d(64,48,3,1,1)]
class G(nn.Module):
    def __init__(s):super().__init__();s.body=nn.ModuleList(b);s.u=nn.PixelShuffle(4)
    def forward(s,x):
        o=x
        for l in s.body:o=l(o)
        return s.u(o)+nn.functional.interpolate(x,scale_factor=4,mode='nearest')
g=G();g.load_state_dict(torch.load('rk/esr/g.pth',map_location='cpu')['params']);g=g.eval().to(torch.bfloat16).to(memory_format=torch.channels_last)
MIX=float(os.environ.get('MIX','.4'));os.makedirs('rk/up',exist_ok=True);t0=time.time()
# acting clips: steady colour, light ESRGAN mix, grain.  OFF = first source frame used, N = how many the reel needs
J={'a1':(6,71),'a2':(4,34),'a3':(2,14),'a7':(6,88)};lab=lambda i:cv2.cvtColor(i.astype(np.float32)/255,cv2.COLOR_BGR2LAB);st=lambda l:np.r_[l.mean((0,1)),l.std((0,1))]
for k,(a,n) in J.items():
    F=sorted(glob.glob(f'rk/fr_{k}_2/*.png'));assert len(F)>=a+n,(k,len(F));o=f'rk/b/{k}';os.makedirs(o,exist_ok=True)
    s=np.array([st(lab(cv2.resize(cv2.imread(f),(136,240),interpolation=cv2.INTER_AREA))) for f in F]);med=np.median(s[12:],0);t=.5*s[0]+.5*med;t[1:3]=s[0,1:3];w=np.clip((np.arange(len(F))-6)/8,0,1)[:,None];u=s*(1-w)+med*w
    for j in range(n):
        i=a+j;l=lab(cv2.imread(F[i]));l=(l-u[i,:3])*(t[3:]/u[i,3:])+t[:3];b=(cv2.cvtColor(l.astype(np.float32),cv2.COLOR_LAB2BGR).clip(0,1)*255).round().astype(np.uint8)
        x=torch.from_numpy(b[...,::-1].copy()).permute(2,0,1)[None].float()/255
        with torch.no_grad():y=g(x.to(torch.bfloat16)).float()[0].clamp(0,1)
        y=cv2.resize(y.permute(1,2,0).numpy()[...,::-1]*255,(2160,3840),interpolation=cv2.INTER_AREA);l=cv2.resize(b,(2160,3840),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);l+=.5*(l-cv2.GaussianBlur(l,(0,0),4));z=MIX*y+(1-MIX)*l
        q=cv2.GaussianBlur(np.random.default_rng(j).standard_normal((3840,2160),np.float32),(0,0),1.1)*2.6*4.2;m=z.mean(2)/255;z+=(q*(.35+.65*4*m*(1-m)))[...,None];cv2.imwrite(f'{o}/{j:03d}.jpg',z.clip(0,255).astype(np.uint8),[1,95])
    print('AUP',k,n,round(time.time()-t0),flush=True)
