"""desk.py photo.png rough-cutout.png upscaled-x4.png out.png : poster 37. Person, laptop, mug and the real desk out of the desk photo; the desk is carried on 330 px to the left to hold the 7."""
import sys,cv2,numpy as np
from pymatting import estimate_alpha_cf,estimate_foreground_ml
i=cv2.imread(sys.argv[1]);h,w=i.shape[:2];a=cv2.resize(cv2.imread(sys.argv[2],-1)[...,3],(w,h),interpolation=cv2.INTER_AREA);e=lambda n:cv2.getStructuringElement(2,(n,n))
r=(a>128).astype(np.uint8);cv2.fillPoly(r,[np.int32([(155,1012),(170,1005),(228,1002),(285,1005),(300,1012),(297,1190),(162,1190)])],1);cv2.ellipse(r,(133,1090),(29,50),0,90,270,1,13)
cv2.fillPoly(r,[np.int32([(185,960),(300,960),(300,1010),(190,1010)])],1)  # sleeve behind the mug
fg=cv2.erode(r,e(7));bg=1-cv2.dilate(r,e(7));H=np.zeros((h,w),np.uint8);H[:560]=1;fg=np.where(H,cv2.erode(r,e(13)),fg);bg=np.where(H,1-cv2.dilate(r,e(39)),bg)
t=np.full((h,w),.5);t[bg>0]=0;t[fg>0]=1;z=t[385:470,392:428];z[z==1]=.5;t[385:470,392:428]=z  # wall showing through the hair by the ear
al=np.clip((estimate_alpha_cf(i[:,:,::-1]/255.,t)-.04)/.92,0,1)
k=3;W2,H2=w*k,h*k;u=cv2.resize(cv2.imread(sys.argv[3]),(W2,H2),interpolation=cv2.INTER_AREA).astype(np.float32);c=cv2.resize(i,(W2,H2),interpolation=cv2.INTER_CUBIC).astype(np.float32)
u=(c*.6+u*.4+np.random.default_rng(4).normal(0,2,(H2,W2,1))).clip(0,255);al=cv2.resize(al,(W2,H2),interpolation=cv2.INTER_CUBIC).clip(0,1)
f=estimate_foreground_ml(u[:,:,::-1]/255.,al.astype(np.float64))[:,:,::-1]*255
bot=lambda x:1318-.0453*x
E=330;C=np.zeros((h*k+90,(w+E)*k,4),np.float32)
D=np.zeros((h*k,w*k),np.uint8);cv2.fillPoly(D,[np.int32(np.array([(88,1094),(300,1088),(640,1060),(1100,1043),(1147,1041),(1147,bot(1147)),(88,bot(88))])*k)],255);D=cv2.GaussianBlur(D,(0,0),1.2).astype(np.float32)/255
al=np.maximum(al,D);m=D[...,None];f=f*(1-m)+u*m
C[:h*k,E*k:]=np.dstack([f,al*255])
# mug handle, drawn as its own mask: the wall and chair seen through it go away
M=np.zeros((h*4,w*4),np.uint8);cv2.ellipse(M,(141*4,1091*4),(37*4,49*4),0,88,272,255,11*4,16);cv2.line(M,(141*4,1042*4),(162*4,1042*4),255,11*4,16);M=cv2.GaussianBlur(cv2.resize(M,(W2,H2),interpolation=cv2.INTER_AREA),(0,0),2.2).astype(np.float32)/255
Y,X0=slice(1026*k,1093*k),slice((E+88)*k,(E+157)*k);C[Y,X0,3]=np.maximum(M,D)[Y,88*k:157*k]*255;v=u[Y,88*k:157*k];hm=(M-D).clip(0,1)[Y,88*k:157*k][...,None];C[Y,X0,:3]=v*(1-hm)+np.minimum(v,42)*hm  # no wall colour on the handle's inner rim
# the desk, carried on along its own slope: grain of the clean strip left of the mug
s=u[:,85*k:93*k].mean(1);b=s.copy();y0,y1=1098*k,1300*k;yy=np.arange(y0,y1);good=(yy<1112*k)|(yy>1215*k)
for q in range(3):b[y0:y1,q]=np.interp(yy,yy[good],cv2.GaussianBlur(s[y0:y1,q:q+1],(1,41),0)[good,0])  # without the mug's shadow
X=96
al2=C[...,3].copy();O=C.copy()
for x in range(E*k+X*k):
    d=.0453*(E*k+88*k-x);y0,y1=1094*k+d*.35,bot(88)*k+d;y0=max(y0,0);ys=np.arange(int(y0),int(y1));q=np.interp(ys,[y0,y1],[1094*k,bot(88)*k]).clip(1099*k,(bot(88)-2)*k).astype(int)
    g=np.clip(d/.0453/(150*k),0,1);g=g*g*(3-2*g);v=s[q]*(1-g)+b[q]*g;C[ys,x,:3]=v;C[ys,x,3]=255;C[int(y0),x,3]=255*(1-y0%1);C[int(y1),x,:3]=v[-1];C[int(y1),x,3]=255*(y1%1)
g=np.random.default_rng(5).normal(0,1,(C.shape[0],1+(E+88)*k//60));g=cv2.resize(g,((E+88)*k,C.shape[0]),interpolation=cv2.INTER_CUBIC);C[:,:(E+88)*k,:3]+=(g*2.2)[...,None]*(C[:,:(E+88)*k,3:]>0)
n=(E+X)*k;m=np.clip((np.arange(C.shape[1])-(E+88)*k)/((X-88)*k),0,1)[None,:,None];C[:,:n]=np.where(C[:,:n,3:]>0,C[:,:n]*(1-m[:,:n])+np.where(O[:,:n,3:]>0,O[:,:n],C[:,:n])*m[:,:n],O[:,:n])
C[:,:18,3]*=0
# Decode Spark logo as a die-cut sticker on the laptop lid, in the lid's own perspective
L=cv2.imread('logo_full.png',-1).astype(np.float32);p=60;L=cv2.copyMakeBorder(L,p,p,p,p,cv2.BORDER_CONSTANT,value=(0,0,0,0));lh,lw=L.shape[:2];a=L[...,3:]/255
o=cv2.GaussianBlur(cv2.dilate(a[...,0],e(int(lw*.022)|1)),(0,0),1.5)[...,None];Z=np.dstack([L[...,:3]*a+244*(1-a),o*255])
q=cv2.getPerspectiveTransform(np.float32([(0,0),(1,0),(1,1),(0,1)]),np.float32([(700,757),(1184,738),(1090,1122),(608,1168)]))
sw=.50;sh=sw*484/395*lh/lw;b=np.float32([[(.5-sw/2,.48-sh/2),(.5+sw/2,.48-sh/2),(.5+sw/2,.48+sh/2),(.5-sw/2,.48+sh/2)]]);b=cv2.perspectiveTransform(b,q)[0]*k+[E*k,0]
Z[...,:3]*=Z[...,3:]/255;Z=cv2.warpPerspective(Z,cv2.getPerspectiveTransform(np.float32([(0,0),(lw,0),(lw,lh),(0,lh)]),np.float32(b)),(C.shape[1],C.shape[0]),flags=cv2.INTER_AREA)
za=Z[...,3:]/255;sd=cv2.GaussianBlur(np.roll(za[...,0],4,0),(0,0),5)[...,None]*.3;C[...,:3]=(C[...,:3]*(1-sd))*(1-za)+Z[...,:3]*.95
cv2.imwrite(sys.argv[4],C.clip(0,255).astype(np.uint8)[:, :(E+1147)*k])
