import cv2,numpy as np,sys,os;sys.path.insert(0,'py');cv2.setNumThreads(2)
from depth import depth
ease=lambda x:(lambda x:x*x*x*(x*(x*6-15)+10))(np.clip(x,0,1))
def shot(name,img,n,cam,par,W,H,post=None,blur=5,q=93):
    o=f'w2/seq/{name}';os.makedirs(o,exist_ok=True)
    h,w=img.shape[:2];ds=min(1,1000/w);d=depth(cv2.resize(img,None,fx=ds,fy=ds,interpolation=cv2.INTER_AREA));d=cv2.GaussianBlur(cv2.dilate(d,np.ones((7,7))),(0,0),blur).astype('f4')
    r=4;gx=(np.arange(W//r,dtype='f4')+.5)*r-W/2;gy=(np.arange(H//r,dtype='f4')+.5)*r-H/2;X,Y=np.meshgrid(gx,gy)
    for f in range(n):
        t=f/max(1,n-1);cx,cy,s=cam(t);px,py,pz=par(t);A=(cx+X/s).astype('f4');B=(cy+Y/s).astype('f4');U,V=A,B
        for _ in range(6):
            g=cv2.remap(d,U*ds,V*ds,1,borderMode=cv2.BORDER_REPLICATE)-.5;U=(A+g*(px+pz*X/s)).astype('f4');V=(B+g*(py+pz*Y/s)).astype('f4')
        U=cv2.resize(U,(W,H),interpolation=1);V=cv2.resize(V,(W,H),interpolation=1)
        i=cv2.remap(img,U,V,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        if post:i=post(i,U,V,t,f)
        cv2.imwrite(f'{o}/{f+1:04d}.jpg',i,[1,q])
    print(name,n,flush=True)
def still(name,src,n,W,H,z0=1.02,z1=1.1,px=24,py=6,fx=(.5,.5),fy=(.5,.5),pz=.04):
    i=cv2.imread('w2/img/'+src);h,w=i.shape[:2];s0=max(W/w,H/h)
    def cam(t):
        s=s0*(z0+(z1-z0)*t);a,b=W/2/s,H/2/s;return np.clip(w*(fx[0]+(fx[1]-fx[0])*t),a,w-a),np.clip(h*(fy[0]+(fy[1]-fy[0])*t),b,h-b),s
    shot(name,i,n,cam,lambda t:((t-.5)*px*2,(t-.5)*py*2,pz*t),W,H)
def desk():
    i=cv2.imread('w2/img/desk.png');k=4.;N=150;IG=78;b=np.interp;W,H=3200,1800
    M=cv2.getPerspectiveTransform(np.float32([[61,283],[460,306],[461,584],[67,586]])*k,np.float32([[0,0],[1,0],[1,1],[0,1]]))
    def cam(t):
        f=t*(N-1);z=ease((f-88)/56);p=ease(f/84);cx=b(p,[0,1],[512,490]);cy=b(p,[0,1],[470,455]);s=b(p,[0,1],[W/1000,W/930])
        cx=cx*(1-z)+260*z;cy=cy*(1-z)+437*z;s=np.exp(np.log(s)*(1-z)+np.log(W/368)*z);return cx*k,cy*k,s/k
    def post(o,U,V,t,f):
        w=M[2,0]*U+M[2,1]*V+M[2,2];x=(M[0,0]*U+M[0,1]*V+M[0,2])/w;y=(M[1,0]*U+M[1,1]*V+M[1,2])/w
        ins=np.clip(np.minimum(np.minimum(x,1-x),np.minimum(y,1-y))*160,0,1);r=np.hypot((x-.62)*1.31,y-.45)+.05*np.sin(np.arctan2(y-.45,x-.62)*5+f*.2);R=ease((f-IG)/34)*1.35-.05
        on=f>=IG;lit=np.clip((R-r)*9,0,1) if on else np.zeros_like(r);e=np.exp(-((r-R)*16)**2)*ins*on*(1-ease((f-IG-20)/16))
        if f>IG+40:return o
        bl=np.stack([46+26*(1-y),20+10*(1-y),24+14*(1-y)],-1);m=(ins*(1-lit))[...,None];return np.clip(o*(1-m)+bl*m+e[...,None]*np.float32([90,170,255]),0,255).astype('u1')
    p=np.linalg.inv(M)@np.array([.62,.45,1]);p=p[:2]/p[2];cx,cy,s=cam(IG/(N-1));print('SP',960+(p[0]-cx)*s*.6,540+(p[1]-cy)*s*.6)
    shot('desk',i,N,cam,lambda t:(-26*4*(ease(t*1.5)-.5),0,0),W,H,post,7);import shutil;shutil.copy('w2/seq/desk/0145.jpg','w2/img/desk_end.jpg')
for a in sys.argv[1:]:eval(a)
