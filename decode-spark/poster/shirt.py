# python shirt.py in.png out.png : turns the blue shirt of a cut-out brand navy, keeps its folds; nothing else changes
import sys,cv2,numpy as np
i=cv2.imread(sys.argv[1],-1);a=i[:,:,3:];f=i[:,:,:3].astype(np.float32)
b,g,r=f[:,:,0],f[:,:,1],f[:,:,2]
s=cv2.GaussianBlur(f,(0,0),2);d=s[:,:,0]-np.maximum(s[:,:,2],s[:,:,1])
core=((d>22)&(a[:,:,0]>60)).astype(np.uint8)
core=cv2.morphologyEx(core,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(core);ys=st[:,3];keep=np.zeros_like(core)
for k in range(1,n):
    if st[k,4]>4000:keep[l==k]=1
near=cv2.dilate(keep,np.ones((9,9),np.uint8))
m=np.clip(((b-np.maximum(r,g))-6)/16,0,1)*near;m=np.maximum(m,cv2.erode(keep,np.ones((7,7),np.uint8)))
m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)
L=.114*b+.587*g+.299*r;hi=np.percentile(L[keep>0],[5,50,97]);print('shirt L',hi,'px',keep.sum(),'top',np.where(keep.any(1))[0][0])
x=L/hi[1]
c=np.dstack([x**.95*v for v in(64,40,27)])
o=f*(1-m[...,None])+np.clip(c,0,255)*m[...,None]
cv2.imwrite(sys.argv[2],np.dstack([o.astype(np.uint8),a]))
