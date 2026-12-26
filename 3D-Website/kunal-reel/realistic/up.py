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
for a in sys.argv[1:]:
    k,d=a.split(':');s=next(x for x in C['S'] if x['k']==k);n0=round(s['t0']*25);F=sorted(glob.glob(d+'/*.png'))
    for j in range(s['n']):
        o=f'rk/up/{n0+j:04d}.jpg'
        if os.path.exists(o):continue
        im=cv2.imread(F[min(j,len(F)-1)]);x=torch.from_numpy(im[...,::-1].copy()).permute(2,0,1)[None].float()/255
        with torch.no_grad():y=g(x.to(torch.bfloat16)).float()[0].clamp(0,1)
        y=(y.permute(1,2,0).numpy()[...,::-1]*255).astype(np.uint8);y=cv2.resize(y,(2160,3840),interpolation=cv2.INTER_AREA if y.shape[1]>2160 else cv2.INTER_CUBIC)
        # the network alone paints skin smooth: keep most of the camera picture, add fine sensor grain
        l=cv2.resize(im,(2160,3840),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);l+=.5*(l-cv2.GaussianBlur(l,(0,0),4));z=MIX*y+(1-MIX)*l
        r=np.random.default_rng(n0+j);q=cv2.GaussianBlur(r.standard_normal((3840,2160),np.float32),(0,0),1.1)*2.6*4.2;m=z.mean(2)/255;z+=(q*(.35+.65*4*m*(1-m)))[...,None];y=z.clip(0,255).astype(np.uint8)
        cv2.imwrite(o,y,[cv2.IMWRITE_JPEG_QUALITY,95])
    print('UP',k,round(time.time()-t0),flush=True)
