"""scene.py photo.png cutout.png out.jpg : poster 34 scene. Darkens the room behind the person at the desk, keeps person, laptop and desk lit, and lets the left side fade into navy for the text (3240 x 3733)."""
import sys,cv2,numpy as np
W,H,L,T=2682,2968,900,765;N=np.array([39,24,16.])
i=cv2.resize(cv2.imread(sys.argv[1]),(W,H),interpolation=cv2.INTER_AREA)
a=cv2.resize(cv2.imread(sys.argv[2],-1)[...,3],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
# the wall is upright, so its top strip can be pulled up to fill the space over the photo
i=np.vstack([cv2.resize(i[:200],(W,T+200),interpolation=cv2.INTER_CUBIC),i[200:]])
pad=lambda v:np.pad(v,((v.shape[0]<H+T and T or 0,0),(L,0))+((0,0),)*(v.ndim-2))[:,:3240]
i=pad(i).astype(np.float32);a=pad(a)[...,None]
b=cv2.GaussianBlur(i[:,L:],(0,0),7);d=np.zeros_like(i);d[:,L:]=b*.27+N*.55
s=lambda v:(lambda t:t*t*(3-2*t))(np.clip(v,0,1))
y=np.arange(H+T,dtype=np.float32)[:,None,None];x=np.arange(3240,dtype=np.float32)[None,:,None]
r=s((y-T-.72*H)/(.09*H));o=d*(1-r)+i*r*.93
f=s((x-L-10)/640);o=o*f+N*(1-f);o=o*(1-a)+i*a
cv2.imwrite(sys.argv[3],o.clip(0,255).astype(np.uint8),[1,95])
