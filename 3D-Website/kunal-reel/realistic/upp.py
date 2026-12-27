# lip-synced clip -> sharper 2x..4x picture (Real-ESRGAN general x4v3, BSD), written on the cut's frame numbers.  args: scene w/n
import torch,cv2,sys,glob,json,os,numpy as np,time
from torch import nn
torch.set_num_threads(int(os.environ.get('TH','4')));C=json.load(open('rk/cut.json'))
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
W0,W1=map(int,sys.argv[1].split('/'));J=[(round(s['t0']*25)+j,s['k'],j) for s in C['S'] for j in range(s['n'])][W0::W1]
for c,(n,k,j) in enumerate(J):                                   # redo only the rows of the picture where the mouth changed
    a,b=cv2.imread(f'rk/l2/{k}/{j:04d}.png'),cv2.imread(f'rk/l3/{k}/{j:04d}.png');r=np.where((a!=b).any((1,2)))[0];o=f'rk/up/{n:04d}.jpg';mk=f'rk/upd/{n:04d}'
    if os.path.exists(mk):continue
    if len(r):
        y0,y1=max(r[0]-10,0),min(r[-1]+11,960);p0,p1=max(y0-36,0),min(y1+36,960);im=b[p0:p1];x=torch.from_numpy(im[...,::-1].copy()).permute(2,0,1)[None].float()/255
        with torch.no_grad():y=g(x.to(torch.bfloat16)).float()[0].clamp(0,1)
        y=(y.permute(1,2,0).numpy()[...,::-1]*255);h=(p1-p0)*4;y=cv2.resize(y,(2160,h),interpolation=cv2.INTER_AREA)
        l=cv2.resize(im,(2160,h),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);l+=.5*(l-cv2.GaussianBlur(l,(0,0),4));z=MIX*y+(1-MIX)*l
        q=cv2.GaussianBlur(np.random.default_rng(n).standard_normal((3840,2160),np.float32),(0,0),1.1)[p0*4:p1*4]*2.6*4.2;m=z.mean(2)/255;z+=(q*(.35+.65*4*m*(1-m)))[...,None]
        u=cv2.imread(o);u[y0*4:y1*4]=z[(y0-p0)*4:(y1-p0)*4].clip(0,255);cv2.imwrite(o,u,[cv2.IMWRITE_JPEG_QUALITY,95])
    open(mk,'w').close()
    if c%40==0:print('UPP',c,len(J),round(time.time()-t0),flush=True)
print('UPP done',W0)
