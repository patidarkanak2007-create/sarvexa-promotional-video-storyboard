import torch,sys,os,cv2,numpy as np
from PIL import Image
from shots import S
torch.set_num_threads(1);m=torch.jit.load('rvm.pth').eval()
for k in sys.argv[1:]:
  c,p,_=S[k];lo,hi=min(p),max(p);os.makedirs(f'w4/v/{k}',exist_ok=True);L=np.load(f'tkp/{c}.npy');v=cv2.VideoCapture(f'tk/{c}.mp4');W,H=v.get(3),v.get(4)
  x0=np.nanmedian(L[lo:hi+1,2])*W;x0=int(np.clip(x0-H/2,0,W-H));r=[None]*4;v.set(1,lo);h=min(1440,int(H));F=[]
  for n in range(lo,hi+1):
    ok,x=v.read()
    if not ok:break
    x=cv2.cvtColor(x[:,x0:x0+int(H)],4)
    if x.shape[0]!=h:x=cv2.resize(x,(h,h),interpolation=3)
    F.append((n,x))
  with torch.no_grad():
    for n,x in F[:4][::-1]+F:
      t=torch.from_numpy(x).permute(2,0,1)[None].float()/255;fg,a,*r=m(t,*r,.3)
      im=torch.cat([fg,((a-.05)/.9).clamp(0,1)],1)[0].permute(1,2,0).clamp(0,1).mul(255).byte().numpy();Image.fromarray(im,'RGBA').save(f'w4/v/{k}/{n:04d}.webp',quality=90,method=1)
  print(k,lo,hi,flush=True)
