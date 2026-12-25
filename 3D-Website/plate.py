# track the green monitor (51602) and composite the editor UI, per frame
import cv2,numpy as np,subprocess,sys
S='/tmp/claude-0/s/524887824351/scratchpad/';W,H=1920,1080
cap=cv2.VideoCapture(S+'src/51602.mp4');fps=23.976;t0=float(sys.argv[1]);n=int(sys.argv[2]);cap.set(cv2.CAP_PROP_POS_FRAMES,int(t0*fps))
eds=[cv2.imread(S+f'tex/ed{k}.png') for k in range(8,21,2)]
import os;os.makedirs(S+'out/dev',exist_ok=True);prev=None
only=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
for i in range(n):
    ok,f4=cap.read()
    if not ok:break
    f=cv2.resize(f4,(2880,1620),interpolation=cv2.INTER_AREA)
    b,g,r=[c.astype(np.float32) for c in cv2.split(f)]
    d=g-np.maximum(r,b)
    m=(d>45).astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9)))
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(cs,key=cv2.contourArea)
    hull=cv2.convexHull(c)[:,0,:].astype(np.float32);x0,y0=hull.min(0);x1,y1=hull.max(0)
    # fit edges by lines through contour points (robust to occlusion at corners)
    pt=c[:,0,:].astype(np.float32)
    def fit(sel,axis):
        p=pt[sel];
        for _ in range(4):
            A=np.polyfit(p[:,axis],p[:,1-axis],1);e=np.abs(np.polyval(A,p[:,axis])-p[:,1-axis]);p=p[e<max(1.5,np.percentile(e,80))]
        return A
    cx=(x0+x1)/2;ins=(pt[:,0]>x0+.08*(x1-x0))&(pt[:,0]<x1-.08*(x1-x0));mid=np.median(pt[ins][:,1])
    top=fit(ins&(pt[:,1]<mid),0);bot=fit(ins&(pt[:,1]>=mid),0)
    iy=(pt[:,1]>y0+.25*(y1-y0))&(pt[:,1]<y1-.25*(y1-y0))
    L_=fit(iy&(pt[:,0]<cx),1);R_=fit(iy&(pt[:,0]>cx),1)
    def X(h,v):y=(h[0]*v[1]+h[1])/(1-h[0]*v[0]);return (np.polyval(v,y),y)
    q=np.float32([X(top,L_),X(top,R_),X(bot,R_),X(bot,L_)]);q+= (q-q.mean(0))*.004
    prev=q if prev is None else prev*.5+q*.5 if np.abs(prev-q).max()<14 else q
    if only and i not in only:continue
    ed=eds[min(len(eds)-1,int(i/n*len(eds)))];eh,ew=ed.shape[:2]
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[ew,0],[ew,eh],[0,eh]]),prev);w=cv2.warpPerspective(ed,M,(2880,1620),flags=cv2.INTER_AREA).astype(np.float32)
    qm=np.zeros(m.shape,np.uint8);cv2.fillConvexPoly(qm,prev.astype(np.int32),255);qm=cv2.GaussianBlur(cv2.dilate(qm,np.ones((5,5))),(0,0),1.5).astype(np.float32)/255
    a=np.clip((d-8)/55,0,1);a=cv2.GaussianBlur(a,(0,0),1.0)*qm;a=a[...,None]
    # despill whole plate
    lim=np.maximum(r,b)*.92+np.minimum(r,b)*.08;g2=np.minimum(g,lim);base=np.dstack([b,g2,r])
    w=cv2.GaussianBlur(w,(0,0),.9)*1.0+6
    o=base*(1-a)+w*a
    glow=cv2.resize(cv2.GaussianBlur(cv2.resize(w*a,(480,270)),(0,0),16),(2880,1620));o=255-(255-o)*(255-glow*.38)/255
    # grade: greens/teals -> navy, lift violet
    l=o.mean(2,keepdims=True);o=o*np.float32([1.14,.88,1.02])+l*np.float32([.12,.0,.05]);o=np.clip(o,0,255)
    cv2.imwrite(S+f'out/dev/{i:04d}.jpg',o.astype(np.uint8),[1,94])
