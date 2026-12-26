# Prints cert-paper.html onto the paper of the certificate photo. Usage: python cert-photo.py photo.jpg text.png out.jpg
import sys,cv2,numpy as np
im=cv2.imread(sys.argv[1]);W,H=1400,1000;k=2
q=np.float32([[547,207],[1296,349],[1042,789],[153,549]]);M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),q*k)
big=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);flat=cv2.warpPerspective(big,np.linalg.inv(M),(W,H),flags=cv2.INTER_AREA).astype(float)
x,y=np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,H));A=np.stack([x**i*y**j for i in range(4) for j in range(4-i)],-1)
R=np.zeros((H,W),np.uint8);R[190:882,205:1192]=1;R[695:870,600:792]=0
ok=cv2.erode((np.abs(cv2.cvtColor(flat.astype(np.float32),cv2.COLOR_BGR2GRAY)-cv2.medianBlur(flat.astype(np.uint8),201)[...,1])<14).astype(np.uint8),np.ones((9,9)))&R
c=np.linalg.lstsq(A[ok>0][::7],flat[ok>0][::7],rcond=None)[0];paper=np.clip(A@c,0,255)
m=cv2.GaussianBlur(R.astype(np.float32),(0,0),5)[...,None];rng=np.random.default_rng(1);g=cv2.GaussianBlur(rng.standard_normal((H,W)),(0,0),1.1)[...,None]*3
def onto(a): return cv2.warpPerspective(a.astype(np.float32),M,(big.shape[1],big.shape[0]),flags=cv2.INTER_AREA)
mm=onto(m[...,0])[...,None];out=big*(1-mm)+onto(paper+g)*mm
t=cv2.imread(sys.argv[2],-1).astype(np.float32);a=t[...,3:]/255;light=paper[...,1:2]/paper[...,1].max()
M2=M@np.diag([W/t.shape[1],H/t.shape[0],1]);w=lambda z:cv2.warpPerspective(z.astype(np.float32),M2,(big.shape[1],big.shape[0]),flags=cv2.INTER_AREA)
L=cv2.resize(light.astype(np.float32),(t.shape[1],t.shape[0]))[...,None];pm=w(t[...,:3]*L*a);al=w(a[...,0])[...,None]*.94
hi=np.roll(al,(2,2),(0,1))*(1-al)*.16 # soft light edge, like pressed foil
out=out*(1-hi)+255*hi;out=out*(1-al)+pm*.94;cv2.imwrite(sys.argv[3],np.clip(out,0,255).astype(np.uint8),[1,93])
