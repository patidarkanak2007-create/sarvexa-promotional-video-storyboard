import cv2,numpy as np
i=cv2.imread('../po/c29/h.png');gr=cv2.imread('green.png',0);H,W=i.shape[:2];k=1.5
s=cv2.resize(i,(1500,1000),interpolation=cv2.INTER_AREA);g=cv2.resize(gr,(1500,1000))>100
p=np.array([(0,457),(128,435),(136,440),(200,422),(275,392),(312,370),(350,310),(385,250),(425,203),(465,155),(495,127),(520,122),(548,132),(562,142),(585,118),(612,109),(650,125),(672,142),(700,133),(735,140),(765,162),(782,195),(815,180),(842,176),(855,190),(850,225),(896,233),(878,449),(770,442),(776,470),(768,495),(745,500),(700,488),(640,498),(560,530),(500,550),(420,568),(330,585),(230,605),(156,618),(158,667),(0,667)])*k
q=np.zeros((1000,1500),np.uint8);cv2.fillPoly(q,[p.astype(np.int32)],1);e=lambda n:cv2.getStructuringElement(2,(n,n))
m=np.where(cv2.dilate(q,e(37))>0,np.where(q>0,3,2),0).astype(np.uint8);m[cv2.erode(q,e(37))>0]=1;m[g]=1
b,f=np.zeros((1,65)),np.zeros((1,65));cv2.grabCut(s,m,None,b,f,6,cv2.GC_INIT_WITH_MASK)
a=((m==1)|(m==3)).astype(np.uint8);a=cv2.morphologyEx(cv2.morphologyEx(a,cv2.MORPH_OPEN,e(9)),cv2.MORPH_CLOSE,e(9));n,l,st,_=cv2.connectedComponentsWithStats(a);a=(l==1+st[1:,4].argmax()).astype(np.float32)
from pymatting import estimate_alpha_cf,estimate_foreground_ml
t=np.full(a.shape,.5);u8=(a>0).astype(np.uint8);t[cv2.erode(u8,e(13))>0]=1;t[cv2.dilate(u8,e(9))==0]=0;t[g]=1
a=np.clip((estimate_alpha_cf(s[:,:,::-1]/255.,t)-.08)/.84,0,1);a=cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)
f=i.astype(np.float32);F=cv2.resize(estimate_foreground_ml(s[:,:,::-1]/255.,cv2.resize(a,(1500,1000)).astype(np.float64))[:,:,::-1].astype(np.float32)*255,(W,H))
w=((a<.97)&(a>0)).astype(np.float32);w=cv2.GaussianBlur(cv2.dilate(w,e(9)),(0,0),3)[...,None];f=f*(1-w)+F*w  # clean colour on the rim only
c=1-cv2.GaussianBlur(cv2.dilate(gr,np.ones((5,5))).astype(np.float32)/255,(0,0),1.5);a=a*c
f[...,1]=np.minimum(f[...,1],np.maximum(f[...,2]*.86,f[...,0]))  # no green spill on the skin
f=255*(f/255)**.84  # lift for the dark poster
z=lambda x,y:(x*3.9,y*3.9);T=3
M=cv2.getAffineTransform(np.float32([z(511,199),z(896,233),z(497,417)]),np.float32([(390*T,300*T),(1010*T,300*T),(390*T,648*T)]))
o=cv2.warpAffine(np.dstack([f,a*255]).clip(0,255).astype(np.uint8),M,(1080*T,1000*T),flags=cv2.INTER_AREA);cv2.imwrite('hand-free2.png',o)
# tidy: leftover card outline, and the bit of old background between two fingers
h=o;h[:,2826:,3]=0;h[1925:1975,2530:,3]=0
z=h[770:900,1980:2230].astype(np.float32);q=cv2.GaussianBlur(z[...,:3],(0,0),1.5);k=((q[...,2]-q[...,0])/(q.max(2)+1)<.30).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(k)
k=cv2.GaussianBlur(cv2.dilate((l==1+st[1:,4].argmax()).astype(np.uint8),np.ones((9,9))).astype(np.float32),(0,0),2);z[...,3]*=1-k;h[770:900,1980:2230]=z.astype(np.uint8);cv2.imwrite('hand-free2.png',h)
