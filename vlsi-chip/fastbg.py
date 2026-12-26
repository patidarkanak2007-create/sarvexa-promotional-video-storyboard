# Beat-cut background for the high-energy version. python fastbg.py <f0> <f1> -> work/fb/NNNNN.jpg
import cv2,numpy as np,sys,os,json
from footage import Clip,white,W,H,F,GR,gx
from plates import gy
PL=json.load(open(os.environ.get('PLAN','work/plan.json')));SH,strong=PL['sh'],PL['strong'];
if 'seg' in PL: old=lambda t:next((x+(y-x)*(t-a)/(b-a) for a,b,x,y in PL['seg'] if a-1e-6<=t<b-1e-6),.5)
else: _x,_o=np.array(PL['knots']).T;old=lambda t:float(np.interp(t,_x,_o))
x=np.arange(256)/255.;c=np.clip(x-.045*np.sin(2*np.pi*x),0,1);LUT=(np.stack([c*1.0+.03*(1-x)**2,c*.985,c*1.0],1).clip(0,1)*255).astype('uint8').reshape(1,256,3)
VG=cv2.resize(np.clip(1.08-.75*(gx**2+gy**2*.8),.6,1),(W,H));VG=cv2.merge([(VG*255).clip(0,255).astype('uint8')]*3);CL={}
def frame(f):
    t=f/F;k=[j for j,s in enumerate(SH) if s[0]-1e-6<=t<s[1]-1e-6]
    if not k: return None
    k=k[0];s=SH[k];u=t-s[0];n=s[2]
    z=1.0+.05*u+.17*np.exp(-u/.10);z+=.03*np.exp(-min([t-b for b in strong if b<=t+1e-6] or [9])/.13);rot=(1 if k%2 else -1)*2.2*np.exp(-u/.12);m=0
    if n in('ct','ce','3d'):
        o=old(t);i=cv2.imread(f'work/3d/{max(0,min(149,round((o-30.8+.25)*F))):03d}.jpg' if n=='3d' else f'work/ct/main{max(0,min(424,round((o-53.35+.25)*F))):03d}.jpg' if n=='ct' else f'work/ct/end{max(0,min(86,round(u*F*1.5))):03d}.jpg')
        if n=='ct' and 'seg' in PL: i=cv2.imread(f'work/cg/wide/{min(119,round(u*30)):03d}.jpg')
        zz=1.0;cx=cy=.5
        if n=='3d': z=1.0;rot=0 # labels are pinned to this model
        elif n=='ct' and o>57: rot=0;z=1+.10*np.exp(-u/.10)
    else:
        st,zz,cx,cy,m=s[3:]
        if k not in CL: CL.clear();CL[k]=Clip(n)
        cl=CL[k];sp=1.1 if cl.f>31 else F/cl.f;i=cl.raw(int(round((st+u*sp)*cl.f)))
        if m: i=i[:,::-1].copy()
        if n=='31155915': w=i.shape[1];q=cv2.resize(cv2.GaussianBlur(cv2.resize(i,(480,270),interpolation=3),(0,0),3.2),(w,i.shape[0]));a=np.clip((.66-np.arange(w)/w)/.06,0,1).astype('f4')[None,:,None];i=(i*(1-a)+q*a).astype('uint8')
    h,w=i.shape[:2];Z=z*zz;q=min(w/W,h/H)/Z;off=0
    if cx<0: off=.24*W if cx==-1 else -.17*W;cx=.5
    cx=np.clip(cx,q*W/2/w,1-q*W/2/w);cy=np.clip(cy,q*H/2/h,1-q*H/2/h);r=np.deg2rad(rot);co,si=np.cos(r)*q,np.sin(r)*q;X0=W/2+off
    im=cv2.warpAffine(i,np.float32([[co,-si,cx*w-co*X0+si*H/2],[si,co,cy*h-si*X0-co*H/2]]),(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE if white(n) else cv2.BORDER_REFLECT)
    if n in('ct','ce','3d'): return im
    if white(n): return cv2.convertScaleAbs(im,alpha=1.03)
    if q<.8: im=cv2.addWeighted(im,1.45,cv2.GaussianBlur(im,(0,0),2.4),-.45,0)
    im=cv2.LUT(im,LUT);g=cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);im=cv2.addWeighted(im,1.2,g,-.2,0) if n!='35977437' else im
    im=cv2.multiply(im,VG,scale=1/255);return cv2.addWeighted(im,1,GR[f%5],.5,-64)
if __name__=='__main__':
    a,b=map(int,sys.argv[1:3]);O='work/'+os.environ.get('FB','fb');os.makedirs(O,exist_ok=True)
    for f in range(a,b):
        im=frame(f)
        if im is not None: cv2.imwrite(f'{O}/{f:05d}.jpg',im,[1,94])
