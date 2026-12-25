import cv2,numpy as np,glob
o=[];miss=[]
for f in sorted(glob.glob('out/w1/*.jpg')):
    im=cv2.imread(f);h=cv2.cvtColor(im[:260],cv2.COLOR_BGR2HSV);m=cv2.inRange(h,(80,70,110),(98,255,255));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7)));m[:, :650]=0
    n,_,s,_=cv2.connectedComponentsWithStats(m);c=[x for x in s[1:] if 60<x[2]<140 and 12<x[3]<50]
    k=int(f[-8:-4])
    if not c:miss.append(k)
    else:
        x,y,w,hh=max(c,key=lambda v:v[4])[:4];yc=y+hh//2+1
        x0,x1,y0,y1=x-119,x-13,yc-11,yc+13
        M=np.zeros(im.shape[:2],np.uint8);cv2.fillConvexPoly(M,np.int32([[x0,y0+3],[x1,y0],[x1,y1-2],[x0,y1+2]]),255)
        r=cv2.inpaint(im[y0-30:y1+30,x0-30:x1+30],M[y0-30:y1+30,x0-30:x1+30],4,cv2.INPAINT_TELEA)
        r=cv2.GaussianBlur(r,(0,0),2.5);A=cv2.GaussianBlur(M,(0,0),1.5)[y0-30:y1+30,x0-30:x1+30,None]/255.
        q=im[y0-30:y1+30,x0-30:x1+30];q[:]=(q*(1-A)+r*A).astype(np.uint8);cv2.imwrite(f,im,[1,96])
    if k<8 or k%8==0:o.append(im[50:190,620:])
print('no button:',miss);r=[cv2.resize(x,(920,280)) for x in o];
if len(r)%2:r.append(r[-1]*0)
cv2.imwrite('sheet.png',np.vstack([np.hstack(r[i:i+2]) for i in range(0,len(r),2)]))
