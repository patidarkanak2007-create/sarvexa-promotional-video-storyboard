# 4x super-resolution. sr.py img a.png,b.png | sr.py dir in_dir out_dir part nparts
import sys,os,glob,cv2,numpy as np,torch,torch.nn as nn,torch.nn.functional as F
torch.set_num_threads(int(os.environ.get('T','4')))
class V(nn.Module):
    def __init__(s,n=64,c=32):
        super().__init__();s.body=nn.ModuleList([nn.Conv2d(3,n,3,1,1),nn.PReLU(n)])
        for _ in range(c): s.body+= [nn.Conv2d(n,n,3,1,1),nn.PReLU(n)]
        s.body.append(nn.Conv2d(n,48,3,1,1))
    def forward(s,x):
        o=x
        for l in s.body:o=l(o)
        return F.pixel_shuffle(o,4)+F.interpolate(x,scale_factor=4,mode='nearest')
net=V();net.load_state_dict(torch.load('realesr-general-x4v3.pth',weights_only=True,map_location='cpu')['params']);net.eval();net.to(memory_format=torch.channels_last)
def up(im):
    x=torch.from_numpy(im[...,::-1].copy()).permute(2,0,1)[None].float()/255
    with torch.inference_mode(),torch.autocast('cpu',dtype=torch.bfloat16):y=net(x.to(memory_format=torch.channels_last)).float()[0].clamp(0,1).permute(1,2,0).numpy()[...,::-1]*255
    b=cv2.resize(im,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4)
    return (y*.72+b*.28).clip(0,255).astype('u1') # keep some original texture so skin stays natural
if sys.argv[1]=='img':
    for f in sys.argv[2].split(','):cv2.imwrite(f'img/{f}_4k.png',up(cv2.imread(f'img/{f}.png')));print(f,flush=True)
else:
    _,_,i,o,p,n=sys.argv;os.makedirs(o,exist_ok=True)
    for f in sorted(glob.glob(i+'/*'))[int(p)::int(n)]:
        if os.path.exists(o+'/'+os.path.basename(f)):continue
        cv2.imwrite(o+'/'+os.path.basename(f),up(cv2.imread(f)),[1,95])
