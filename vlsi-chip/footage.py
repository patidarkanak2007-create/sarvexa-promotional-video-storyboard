# Background footage (Pexels clips in work/v), graded and conformed to 30 fps. python footage.py <f0> <f1> [step] -> work/bg/NNNNN.jpg
import cv2,numpy as np,sys,os
from plates import W,H,F,X,ease,zoom,VIG,GR,gx
# clip, start, end, source second, speed, zoom0, zoom1, centre x, y, mirrored
SH=[('u4332771',0,4.7,1.3,1,1.0,1.08,.5,.5,0),('35977437',4.7,9.4,2,1,1.0,1.25,.5,.5,0),
('u10271738',9.4,12.9,.75,1,1.0,1.06,-.26,.52,0),('u6754834',12.9,16.4,14,1,1.0,1.1,.5,.5,0),
('9198446',16.4,20.1,1,1,1.0,1.08,.5,.55,0),('31003345',20.1,23.6,4,1,1.42,1.46,.64,.52,0),
('31155915',23.6,27.4,1.9,.68,1.0,1.06,.55,.5,0),('u10220594',27.4,30.8,2,1,1.2,1.28,.40,.45,0),
('3d',30.8,34.0),('u6754834',34.0,36.4,37,1,1.0,1.08,.5,.5,0),('u4333090',36.4,39.9,5,1,1.0,1.08,.5,.5,0),
('9198259',39.9,43.4,4.2,1,1.12,1.2,.40,.45,0),('9198259',43.4,46.6,18.6,1,1.25,1.36,.36,.45,0),
('ct',53.35,67.0,'main'),('u10271738',67.0,71.3,8.7,.62,1.0,1.05,.5,.52,1),
('u8061455',71.3,77.7,12.8,.8,1.0,1.04,.60,.5,1),('7581162',77.7,82.2,.3,1,1.0,1.08,.5,.45,0),
('u4333472',82.2,87.5,6.5,1,1.0,1.08,.5,.5,0),('ct',87.5,89.9,'end'),('35977437',89.9,95.6,8,1,1.1,1.2,.5,.5,0)]
END=95.5;cv2.setNumThreads(1)
class Clip: # sequential reader with in-between frames from optical flow, so 24/25 fps footage does not judder
    def __init__(s,n): s.c=cv2.VideoCapture(f'work/v/{n}.mp4');s.f=s.c.get(5);s.n=int(s.c.get(7));s.p=-1;s.b={}
    def raw(s,i):
        i=max(0,min(s.n-2,i))
        if i in s.b: return s.b[i]
        if i<=s.p or i>s.p+40: s.c.set(1,max(0,i));s.p=max(0,i)-1
        while s.p<i:
            ok,im=s.c.read()
            if not ok: break
            s.p+=1
            if s.p>=i-2: s.last=im
        s.b={k:v for k,v in s.b.items() if k>=i-3};s.b[i]=s.last;return s.last
    def at(s,t):
        x=max(0,t)*s.f;i=int(x);k=x-i;A=s.raw(i)
        if k<.06: return A
        B=s.raw(i+1)
        if k>.94: return B
        g=lambda q:cv2.cvtColor(cv2.resize(q,(640,360),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
        fl=cv2.DISOpticalFlow_create(1).calc(g(A),g(B),None);h,w=A.shape[:2];fl=cv2.resize(cv2.GaussianBlur(fl,(0,0),2),(w,h))*np.float32([w/640,h/360])
        yy,xx=np.mgrid[0:h,0:w].astype('f4');a=cv2.remap(A,xx-fl[...,0]*k,yy-fl[...,1]*k,1,borderMode=1);b=cv2.remap(B,xx+fl[...,0]*(1-k),yy+fl[...,1]*(1-k),1,borderMode=1);return cv2.addWeighted(a,1-k,b,k,0)
CL={};x=np.arange(256)/255.;c=x-.028*np.sin(2*np.pi*x);LUT=(np.stack([c*.93+.035*(1-x)**2,c*.905,c*.905],1).clip(0,1)*255).astype('uint8').reshape(1,256,3)
white=lambda n:'10271738' in n
def shot(s,t):
    n,a,b=s[:3];u=(t-a+X/2)/(b-a+X)
    if n=='ct': return cv2.imread(f'work/ct/{s[3]}{max(0,min((424 if s[3]=="main" else 86),round((t-a+X/2)*F))):03d}.jpg')
    if n=='3d': return cv2.imread(f'work/3d/{max(0,min(149,round((t-a+X/2)*F))):03d}.jpg')
    st,sp,z0,z1,cx,cy,fl=s[3:]
    if n+str(st) not in CL: CL[n+str(st)]=Clip(n)
    i=CL[n+str(st)].at(st+(t-a+X/2)*sp)
    if fl: i=i[:,::-1].copy()
    if n=='31155915': # file names on the monitor sit behind the code card; keep them unreadable
        w=i.shape[1];q=cv2.resize(cv2.GaussianBlur(cv2.resize(i,(480,270),interpolation=3),(0,0),3.2),(w,i.shape[0]));m=np.clip((.66-np.arange(w)/w)/.06,0,1).astype('f4')[None,:,None];i=(i*(1-m)+q*m).astype('uint8')
    h,w=i.shape[:2];z=z0+(z1-z0)*u;k=min(w/W,h/H)/z;off=0
    if white(n):
        off=.24*W if cx<0 else -.17*W;cx=.5;i=cv2.convertScaleAbs(i,alpha=1.03)
    cx=np.clip(cx,k*W/2/w,1-k*W/2/w);cy=np.clip(cy,k*H/2/h,1-k*H/2/h)
    im=cv2.warpAffine(i,np.float32([[k,0,cx*w-k*(W/2+off)],[0,k,cy*h-k*H/2]]),(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    if white(n): return im
    if k<.7: im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),2.2),-.35,0)
    return cv2.multiply(cv2.LUT(im,LUT),VIG,scale=1/255)
def frame(f):
    t=f/F;k=[j for j,s in enumerate(SH) if s[1]<=t<s[2]]
    if not k: return np.zeros((H,W,3),'uint8')
    k=k[0];im=shot(SH[k],t)
    for j,(o,cut) in enumerate(((k-1,SH[k][1]),(k+1,SH[k][2]))):
        if 0<=o<len(SH) and abs(t-cut)<X/2 and (SH[o][2]==cut or SH[o][1]==cut):
            m=ease((t-cut+X/2)/X);A,B=(shot(SH[o],t),im) if j==0 else (im,shot(SH[o],t));im=cv2.addWeighted(zoom(A,1+.08*m),1-m,zoom(B,1.07-.07*m),m,0)
            lk=np.exp(-((gx-(-.9+1.8*m))/.28)**2)*np.sin(np.pi*m);im=cv2.add(im,cv2.resize((lk[...,None]*np.float32([90,28,55])).astype('uint8'),(W,H)))
    if t<.4: im=cv2.convertScaleAbs(im,alpha=ease(t/.4))
    return cv2.addWeighted(im,1,GR[f%5],.6,-77)
TL=[('10271738',.8),('9198259',17.8),('4333090',4),('35977437',1),('4333472',8),('8061455',15),('6754834',12),('9198446',0),('10220594',2),('3d',0),('31003345',5),('7581162',1),('ct',0)]
def tiles(k): # the white collage: 13 small moving clips
    n,a=TL[k];os.makedirs(f'work/tiles/{k:02d}',exist_ok=True);C=None if n in('3d','ct') else Clip(n)
    for j in range(165):
        i=cv2.imread(f'work/3d/{min(149,j):03d}.jpg') if n=='3d' else cv2.imread(f'work/ct/main{150+j:03d}.jpg') if n=='ct' else C.at(a+j/F*(.55 if white(n) else 1));h,w=i.shape[:2];z=.68 if n=='31003345' else 1;ch=int(h*z);cw=int(ch*1.5);x=int(w*(.62 if z<1 else .5)-cw/2);x=max(0,min(w-cw,x));y=int(h*.52-ch/2) if z<1 else 0
        cv2.imwrite(f'work/tiles/{k:02d}/{j:03d}.jpg',cv2.resize(i[y:y+ch,x:x+cw],(732,488),interpolation=cv2.INTER_AREA),[1,92])
if __name__=='__main__':
    if sys.argv[1]=='tiles': tiles(int(sys.argv[2]));sys.exit()
    a,b=map(int,sys.argv[1:3]);st=int(sys.argv[3]) if len(sys.argv)>3 else 1
    for f in range(a,min(b,int(END*F)),st): cv2.imwrite(f'work/bg/{f:05d}.jpg',frame(f),[1,93])
