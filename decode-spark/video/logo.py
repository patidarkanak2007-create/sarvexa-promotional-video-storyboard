# Cuts the supplied logo into clean transparent parts, so they can animate separately.
import numpy as np
from PIL import Image
im=Image.open('../assets/logo-original.jpg').convert('RGB').crop((40,340,940,960)).resize((2700,1860),Image.LANCZOS)
a=np.asarray(im).astype(float);NAVY=np.array([0,20,80.]);OR=np.array([255,115,0.])
isO=a[...,0]-a[...,2]>40
al=np.where(isO,(255-a[...,2])/255,(255-a[...,0])/255)       # orange has no blue, navy has no red
al=np.clip((al-.25)/.5,0,1);al[al<.02]=0
def save(n,m,flat=None):
    c=np.where(isO[...,None],OR,NAVY) if flat is None else np.full(a.shape,flat,float)
    Image.fromarray(np.dstack([c,al*m*255]).astype('uint8'),'RGBA').save(n,optimize=True)
Y,X=np.mgrid[0:1860,0:2700];x=X/3+40;y=Y/3+340
star=isO&(y<552)&(x>705);arc=(~isO)&(y<560)&(x>276)&(x<765)&~((x>730)&(y>548))
tri=isO&(x<195)&(y<720)&(y>585);D=(~isO)&(x<274)&(y>520)&(y<726)&~arc
rest=~(star|arc|tri|D);spark=rest&isO;ecode=rest&~isO
for n,m in dict(star=star,arc=arc,tri=tri,D=D,spark=spark,ecode=ecode,full=np.ones_like(isO)).items(): save(f'logo_{n}.png',m)
save('logo_white.png',~isO,(255,255,255))
