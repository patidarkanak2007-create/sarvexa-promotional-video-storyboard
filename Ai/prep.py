import numpy as np,cv2,onnxruntime as rt,json
from PIL import Image
im=np.array(Image.open('uploads/05e9bf5f-image.png'))
a=im[...,3]>10;ys,xs=np.where(a);x0,x1,y0,y1=xs.min()-4,xs.max()+5,ys.min()-4,ys.max()+5
print('box',x0,y0,x1,y1)
Y,X=np.mgrid[:im.shape[0],:im.shape[1]];org=(im[...,0].astype(int)-im[...,2]>60)
star=(Y<548)&(X>710)&(Y>355)&(((X-802)**2+(Y-454)**2)**.5<95)&org
star=cv2.dilate(star.astype('u1'),np.ones((3,3)))>0
sw=(Y<548)&(X>272)&~star&(X<770)
spark=(Y>728)&~star
w=~(star|sw|spark)
for n,m in dict(star=star,swoosh=sw,spark=spark,decode=w).items():
  o=im.copy();o[~m,3]=0;Image.fromarray(o[y0:y1,x0:x1]).save(f'web/img/logo_{n}.png')
Image.fromarray(im[y0:y1,x0:x1]).save('web/img/logo.png')
S=Image.new('RGB',(4*(x1-x0)//2,(y1-y0)//2),'white')
for i,n in enumerate(['star','swoosh','spark','decode']):
  l=Image.open(f'web/img/logo_{n}.png').resize(((x1-x0)//2,(y1-y0)//2));S.paste(l,(i*(x1-x0)//2,0),l)
S.save('logo_t.png')
