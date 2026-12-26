# Footage slots for the 9:16 reel. python reelbg.py <f0> <f1> -> work/rb/<slot>/NNNNN.jpg
import cv2,numpy as np,sys,os,json
from footage import Clip,white
P=json.load(open('work/planreel.json'));CL={};AR=dict(F=(9,16),T=(9,8),B=(9,8),C=(1,1),M=(9,8));OW=dict(F=2160,T=2160,B=2160,C=1100,M=2160)
x=np.arange(256)/255.;k=np.clip(x-.04*np.sin(2*np.pi*x),0,1);LUT=(np.stack([k,k*.99,k*1.0],1).clip(0,1)*255).astype('uint8').reshape(1,256,3)
a,b=map(int,sys.argv[1:3])
for s in 'FTBCM': os.makedirs(f'work/rb/{s}',exist_ok=True)
for f in range(a,b):
    t=f/30;q=next(j for j,s in enumerate(P['sh']) if s[0]-1e-6<=t<s[1]-1e-6);A,_,_,sl=P['sh'][q];u=t-A
    for slot,n,st,z,cx,cy,m,v in sl:
        if n=='3d': i=cv2.imread(f'work/3d/{min(149,round((st+u*1.1)*30)):03d}.jpg')
        elif n=='ct': i=cv2.imread(f'work/ct/main{min(424,round((st+u)*30)):03d}.jpg')
        else:
            if (q,slot) not in CL: CL[q,slot]=Clip(n)
            cl=CL[q,slot]
            if v!=1: i=cl.at(st+u*v)
            else: i=cl.raw(int(round((st+u*(1.1 if cl.f>31 else 30/cl.f))*cl.f)))
        if n=='31155915': w=i.shape[1];g=cv2.resize(cv2.GaussianBlur(cv2.resize(i,(480,270),interpolation=3),(0,0),3.2),(w,i.shape[0]));al=np.clip((.66-np.arange(w)/w)/.06,0,1).astype('f4')[None,:,None];i=(i*(1-al)+g*al).astype('uint8')
        h,w=i.shape[:2];aw,ah=AR[slot];ch=min(h,w*ah/aw)/z;cw=ch*aw/ah
        X=int(np.clip(cx*w-cw/2,0,w-cw));Y=int(np.clip(cy*h-ch/2,0,h-ch));i=i[Y:Y+int(ch),X:X+int(cw)]
        W=OW[slot];i=cv2.resize(i,(W,W*ah//aw),interpolation=cv2.INTER_CUBIC)
        if n not in('3d','ct'):
            if white(n): i=cv2.convertScaleAbs(i,alpha=1.05)
            else:
                i=cv2.addWeighted(i,1.4,cv2.GaussianBlur(i,(0,0),2.2),-.4,0);i=cv2.LUT(i,LUT);g=cv2.cvtColor(cv2.cvtColor(i,6),8);i=cv2.addWeighted(i,1.12,g,-.12,0)
        cv2.imwrite(f'work/rb/{slot}/{f:05d}.jpg',i,[1,93])
