# Depth-parallax camera moves: turns one still into a moving shot
import cv2,numpy as np,sys,os,json;sys.path.insert(0,'py')
from depth import depth
FPS=30
ease=lambda x:(lambda x:x*x*x*(x*(x*6-15)+10))(np.clip(x,0,1))
def shot(name,img,n,cam,par,W=1080,H=1920,post=None,blur=5):
    os.makedirs(f'www/seq/{name}',exist_ok=True)
    for f in os.listdir(f'www/seq/{name}'):os.remove(f'www/seq/{name}/{f}')
    d=depth(img);d=cv2.GaussianBlur(cv2.dilate(d,np.ones((7,7))),(0,0),blur)
    X,Y=np.meshgrid(np.arange(W,dtype='f4')-W/2,np.arange(H,dtype='f4')-H/2)
    for f in range(n):
        t=f/max(1,n-1);cx,cy,s=cam(t);px,py,pz=par(t)
        U0=(cx+X/s).astype("f4");V0=(cy+Y/s).astype("f4");U,V=U0,V0
        for _ in range(6):
            q=cv2.remap(d,U,V,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)-.5
            U=(U0+q*(px+pz*X/s)).astype("f4");V=(V0+q*(py+pz*Y/s)).astype("f4")
        o=cv2.remap(img,U,V,cv2.INTER_CUBIC if s>.8 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
        if post:o=post(o,U,V,t,f)
        cv2.imwrite(f'www/seq/{name}/{f+1:04d}.jpg',o,[1,93])
    print(name,n,flush=True)
R=lambda n:cv2.imread(f'www/img/{n}.png')
def half(i,k=.5):return cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
def desk():
    i=half(R('desk'));k=2.  # image is 2x original pixels
    N=150;IG=int(os.environ.get('IG','78')) # ignition frame
    q=np.float32([[61,283],[460,306],[461,584],[67,586]])*k
    Hm=cv2.getPerspectiveTransform(q,np.float32([[0,0],[1,0],[1,1],[0,1]]))
    a,b=ease,np.interp
    def cam(t):
        f=t*(N-1);z=ease((f-88)/60);p=ease(f/84)
        cx=b(p,[0,1],[640,350]);cy=430;s=b(p,[0,1],[1920/860*1.02,1920/860*1.10])
        cx=cx*(1-z)+300*z;cy=cy*(1-z)+441*z;s=np.exp(np.log(s)*(1-z)+np.log(1920/268)*z)
        h=960/s;cy=np.clip(cy,h+2,860-h-2);cx=max(cx,540/s+1)
        return cx*k,cy*k,s/k
    def post(o,U,V,t,f):
        w=Hm[2,0]*U+Hm[2,1]*V+Hm[2,2];x=(Hm[0,0]*U+Hm[0,1]*V+Hm[0,2])/w;y=(Hm[1,0]*U+Hm[1,1]*V+Hm[1,2])/w
        ins=np.clip(np.minimum(np.minimum(x,1-x),np.minimum(y,1-y))*160,0,1)
        # person in front of the panel stays lit: panel ends before the figure in this frame
        r=np.hypot((x-.62)*1.31,y-.45)+.05*np.sin(np.arctan2(y-.45,x-.62)*5+f*.2)
        R0=ease((f-IG)/34)*1.35-.05
        lit=np.clip((R0-r)*9,0,1) if f>=IG else np.zeros_like(r)
        edge=np.exp(-((r-R0)*16)**2)*ins*(f>=IG)*(1-ease((f-IG-20)/16))
        blank=np.stack([46+26*(1-y),20+10*(1-y),24+14*(1-y)],-1)
        m=(ins*(1-lit))[...,None];o=o*(1-m)+blank*m+edge[...,None]*np.float32([90,170,255])
        return np.clip(o,0,255).astype('u1')
    shot('desk',i,N,cam,lambda t:(-26*ease(t*1.5)+13,0,.0),post=post,blur=7)
def still(name,src,n,W,H,z0=1.02,z1=1.14,px=20,py=6,fx=(.5,.5),fy=(.5,.5),k=.5,pz=.06):
    i=half(R(src),k);h,w=i.shape[:2];s0=max(W/w,H/h)
    def cam(t):
        e=t;s=s0*(z0+(z1-z0)*e);hx,hy=W/2/s,H/2/s
        return np.clip(w*(fx[0]+(fx[1]-fx[0])*e),hx,w-hx),np.clip(h*(fy[0]+(fy[1]-fy[0])*e),hy,h-hy),s
    shot(name,i,n,cam,lambda t:((t-.5)*px*2,(t-.5)*py*2,pz*t),W,H)
if __name__=='__main__':
    for a in sys.argv[1:]:
        eval(a)
