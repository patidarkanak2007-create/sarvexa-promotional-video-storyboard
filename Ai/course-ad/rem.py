import sys,glob,numpy as np
from PIL import Image
for n in sys.argv[1:]:
  for f in glob.glob(f'w5/v/{n}/*.webp'):
    a=np.array(Image.open(f));x=a[...,3].astype('f4')/255;a[...,3]=(np.clip((x-.4)/.55,0,1)*255).astype('u1');Image.fromarray(a).save(f,quality=90,method=1)
