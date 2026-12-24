# Splits the supplied transparent logo into parts that animate separately. Its own alpha is kept; the grey fringe on the edges is cleaned.
import numpy as np
from PIL import Image
im=Image.open('../assets/logo.png').convert('RGBA').crop((40,340,940,960))
s=np.asarray(im).astype(float);w=s[...,3:]/255;pm=Image.fromarray((np.dstack([s[...,:3]*w,s[...,3]])).astype('uint8'),'RGBA').resize((2700,1860),Image.LANCZOS)
a=np.asarray(pm).astype(float);al=a[...,3]/255;NAVY=np.array([0,20,80.]);OR=np.array([255,115,0.])
isO=(a[...,0]-a[...,2])>a[...,3]*.12
al=np.clip((al-.3)/.45,0,1)
Y,X=np.mgrid[0:1860,0:2700];x=X/3+40;y=Y/3+340
starM=(x>705)&(y<552)&~((x<790)&(y>540))
# colour comes from the part a pixel belongs to, so thin dark edges cannot leak in
arc=(~isO)&(y<560)&(x>276)&(x<765);star=starM&~arc&(y<549);tri=(x<195)&(y<720)&(y>585)&(x-73+y-596<116);D=(x<274)&(y>520)&(y<726)&~arc&~tri
rest=~(star|arc|tri|D);spark=rest&((y>727)|((x>725)&(x<860)&(y>727)));ecode=rest&~spark
org=star|tri|spark
def save(n,m,flat=None):
    c=np.where(org[...,None],OR,NAVY) if flat is None else np.full((1860,2700,3),flat,float)
    Image.fromarray(np.dstack([c,al*m*255]).astype('uint8'),'RGBA').save(n,optimize=True)
for n,m in dict(star=star,arc=arc,tri=tri,D=D,spark=spark,ecode=ecode,full=np.ones_like(isO)).items(): save(f'logo_{n}.png',m)
