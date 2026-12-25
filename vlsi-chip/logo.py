import cv2,numpy as np
l=cv2.imread('img/logo.png',-1)[355:950,65:921].astype('f4');k=3
a=cv2.GaussianBlur(cv2.resize(l[...,3]/255,None,fx=k,fy=k,interpolation=2),(0,0),1.6);a=np.clip((a-.5)*2.6+.5,0,1)
o=((l[...,2]>l[...,0]+20)&(l[...,3]>60)).astype('f4');n=((l[...,2]<=l[...,0]+20)&(l[...,3]>60)).astype('f4')
B=lambda m:cv2.GaussianBlur(cv2.resize(m,None,fx=k,fy=k,interpolation=1),(0,0),4)
s=l[...,3]>250;co=np.median(l[s&(o>0)][:,:3],0);cn=np.median(l[s&(n>0)][:,:3],0);print(co,cn)
c=np.where((B(o)>B(n))[...,None],co,cn);cv2.imwrite('web/logo.png',np.dstack([c,a*255]).round().astype('uint8'))
for i in range(1,14):
    m=cv2.imread(f'work/{i:02d}.jpg');h,w=m.shape[:2]
    if i==6: r=w/1290;m=m[int(272*r):int(612*r),int(760*r):int(1045*r)]   # layout only: no names, stickers or brands
    if i==2: m=m[:,:int(w*.68)]
    h,w=m.shape[:2];t=1.5
    if w/h>t: x=int((w-h*t)/2);m=m[:,x:x+int(h*t)]
    else: y=int((h-w/t)*.35);m=m[y:y+int(w/t)]
    cv2.imwrite(f'web/p{i:02d}.jpg',cv2.resize(m,(900,600),interpolation=3),[1,92])
cv2.imwrite('web/end.jpg',cv2.resize(cv2.imread('work/11.jpg')[200:2600],(2400,1309),interpolation=3),[1,90])
