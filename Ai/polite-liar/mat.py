import torch,sys,glob,numpy as np
from PIL import Image
torch.set_num_threads(2);m=torch.jit.load('rvm.pth').eval();s,o=sys.argv[1:];r=[None]*4
F=sorted(glob.glob(s+'/*.jpg'))
with torch.no_grad():
  for f in F[:3][::-1]+F:
    x=torch.from_numpy(np.array(Image.open(f))).permute(2,0,1)[None].float()/255
    fg,a,*r=m(x,*r,.35)
    im=torch.cat([fg,((a-.04)/.92).clamp(0,1)],1)[0].permute(1,2,0).clamp(0,1).mul(255).byte().numpy()
    Image.fromarray(im,'RGBA').save(f'{o}/{f[-8:-4]}.webp',quality=92,method=1)
