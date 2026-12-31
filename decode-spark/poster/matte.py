"""matte.py photo.png rough-cutout.png upscaled-x4.png out.png [band px] : hair-level cut-out. Closed-form matting in a band round the rough mask, and the old background colour taken out of the edge pixels."""
import sys,cv2,numpy as np
from pymatting import estimate_alpha_cf,estimate_foreground_ml
i=cv2.imread(sys.argv[1]);h,w=i.shape[:2];a=cv2.resize(cv2.imread(sys.argv[2],-1)[...,3],(w,h),interpolation=cv2.INTER_AREA)
k=int(sys.argv[5]) if len(sys.argv)>5 else 12;e=lambda n:cv2.getStructuringElement(2,(n,n))
fg=cv2.erode((a>200).astype(np.uint8),e(9));bg=1-cv2.dilate((a>40).astype(np.uint8),e(7))
ys,xs=np.where(a>128);top=ys.min();head=np.zeros((h,w),np.uint8);head[:top+int(.42*(h-top))]=1  # loose hair: wider band
fg=np.where(head,cv2.erode(fg,e(k)),fg);bg=np.where(head,cv2.erode(bg,e(3*k)),bg)
t=np.full((h,w),.5);t[fg>0]=1;t[bg>0]=0
al=estimate_alpha_cf(i[:,:,::-1]/255.,t);al=np.clip((al-.04)/.92,0,1)
u=cv2.imread(sys.argv[3]).astype(np.float32);H,W=u.shape[:2];c=cv2.resize(i,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
u=c*.6+u*.4+np.random.default_rng(2).normal(0,2.2,(H,W,1))  # mostly the real photo, with its grain
al=cv2.resize(al,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)
f=estimate_foreground_ml(u[:,:,::-1].clip(0,255)/255.,al.astype(np.float64))[:,:,::-1]
cv2.imwrite(sys.argv[4],np.dstack([f*255,al*255]).clip(0,255).astype(np.uint8))
