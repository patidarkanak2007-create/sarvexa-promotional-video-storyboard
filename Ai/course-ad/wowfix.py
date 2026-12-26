import glob,numpy as np
from PIL import Image,ImageFilter
for f in glob.glob('w5/v/wow/*.webp'):
  a=np.array(Image.open(f)).astype('f4');r=a[200:820,60:600,:3];l=r.mean(2);sat=r.max(2)-r.min(2)
  k=np.clip((130-l)/75,0,1);k=np.where(sat<34,k,1);k=np.minimum(1,k+np.clip((sat-22)/12,0,1)*(sat<34))
  xx=np.clip((np.arange(60,600)-520)/70,0,1)[None];k=k*(1-xx)+xx
  a[200:820,60:600,3]*=k;a[200:820,60:600,:3]*=np.where((sat<34)&(k<1),.6,1)[...,None]*(1-xx[...,None])+xx[...,None]
  Image.fromarray(a.clip(0,255).astype('u1'),'RGBA').save(f,quality=90,method=1)
