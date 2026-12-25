# upscale selected shot windows: id start dur cx(0-1) reverse
import torch,torch.nn as nn,torch.nn.functional as F,subprocess,numpy as np,sys,os,cv2,time
torch.set_num_threads(2)
class N(nn.Module):
    def __init__(s):
        super().__init__();b=[nn.Conv2d(3,64,3,1,1),nn.PReLU(64)]
        for _ in range(32):b+=[nn.Conv2d(64,64,3,1,1),nn.PReLU(64)]
        b+=[nn.Conv2d(64,48,3,1,1)];s.body=nn.ModuleList(b);s.u=nn.PixelShuffle(4)
    def forward(s,x):
        o=x
        for l in s.body:o=l(o)
        return s.u(o)+F.interpolate(x,scale_factor=4,mode='nearest')
m=N();m.load_state_dict(torch.load('dl/esr.pth',map_location='cpu')['params']);m.eval()
n,i,t0,d,cx,w=sys.argv[1:7];w=int(w);k=int(sys.argv[7]);K=int(sys.argv[8])
x=int(max(0,min(1280-w,float(cx)*1280-w/2)))
raw=subprocess.run(['ffmpeg','-v','error','-ss',t0,'-i',f'src/{i}.mp4','-t',d,'-vf',f'fps=25,crop={w}:720:{x}:0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
A=np.frombuffer(raw,'u1').reshape(-1,720,w,3);os.makedirs(f'web/f/{n}',exist_ok=True);W=round(w*1920/720)
for j in range(k,len(A),K):
    p=f'web/f/{n}/{j:03d}.jpg'
    if os.path.exists(p):continue
    with torch.inference_mode():y=m(torch.from_numpy(A[j].copy()).permute(2,0,1)[None].float()/255).clamp(0,1)
    y=cv2.resize((y[0].permute(1,2,0).numpy()*255).astype('u1'),(W,1920),interpolation=cv2.INTER_AREA).astype('f4')
    z=cv2.resize(A[j],(W,1920),interpolation=cv2.INTER_CUBIC).astype('f4')
    o=np.clip(y*.7+z*.3,0,255).astype('u1');cv2.imwrite(p,o[:,:,::-1],[1,93])
print(n,len(A),W)
