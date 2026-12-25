import cv2,glob,numpy as np
fs=sorted(glob.glob('www/seq/phones/*.jpg'));F=cv2.imread(fs[0]);x,y,w,h=464,844,192,156;T=F[y:y+h,x:x+w].copy()
yy,xx=np.mgrid[0:h+80,0:w+80].astype('f4');m0=np.clip(1.25-np.hypot((xx-(w+80)/2)/(w/2+22),(yy-(h+80)/2)/(h/2+22))*1.0,0,.25)*4
# cubic surface fitted to the clean ring around the mark
g=lambda:np.stack([(xx/200)**a*(yy/200)**b for a in range(4) for b in range(4-a)],-1);G=g();ring=(m0<.35)
rng=np.random.default_rng(1);log=[]
for f in fs:
    i=cv2.imread(f);a,b=max(0,x-60),max(0,y-60);R=cv2.matchTemplate(i[b:y+h+60,a:x+w+60],T,5);_,s,_,p=cv2.minMaxLoc(R);x,y=a+p[0],b+p[1];log.append(round(s,2));T=i[y:y+h,x:x+w].copy()
    X,Y=x-40,y-40;q=i[Y:Y+h+80,X:X+w+80].astype('f4');fill=np.zeros_like(q)
    for c in range(3):k=np.linalg.lstsq(G[ring],q[...,c][ring],rcond=None)[0];fill[...,c]=G@k
    fill+=cv2.GaussianBlur(rng.normal(0,3.,q.shape[:2]).astype('f4'),(0,0),.8)[...,None];i[Y:Y+h+80,X:X+w+80]=(q*(1-m0[...,None])+fill*m0[...,None]).clip(0,255);cv2.imwrite(f,i,[1,94])
print(min(log),x,y)
