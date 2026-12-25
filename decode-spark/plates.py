# Background plates: 2.5D orbit camera moves over the photos. python plates.py <f0> <f1> [step]  -> work/bg/NNNNN.jpg
import cv2,numpy as np,sys,os,functools
cv2.setNumThreads(1);W,H,F=3840,2160,30
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
# id, start, end, zoom0, zoom1, centre x0,y0 -> x1,y1 (source fraction), parallax, orbit start/end angle (rad), roll0, roll1 (deg)
SH=[('11',0,4.7,1.95,1.12,.42,.46,.47,.48,.010,-1.2,1.2,-7,0),
('04',4.7,9.4,1.08,1.42,.50,.50,.51,.45,.012,-1.6,1.4,3,-3),
('07',9.4,11.9,1.06,1.17,.50,.50,.55,.47,.013,-1.4,1.2,0,0),
('13',11.9,14.2,1.20,1.06,.53,.55,.50,.52,.013,1.6,-1.0,0,0),
('10',14.2,16.4,1.05,1.20,.50,.50,.57,.55,.013,-1.6,1.0,0,0),
('05',16.4,20.1,1.05,1.18,.50,.45,.54,.44,.013,-1.5,1.3,0,0),
('12',20.1,23.6,1.20,1.06,.56,.50,.52,.50,.013,1.5,-1.2,0,0),
('08',23.6,27.4,1.04,1.16,.50,.52,.49,.47,.012,-1.5,1.2,0,0),
('09',27.4,30.8,1.04,1.13,.50,.46,.52,.45,.012,1.4,-1.2,0,0),
('3d',30.8,35.0),
('02',35.0,37.5,1.06,1.22,.52,.46,.46,.42,.012,-1.4,1.2,0,0),
('01',37.5,39.9,1.20,1.06,.45,.45,.50,.48,.013,1.5,-1.2,0,0),
('03',39.9,46.6,1.05,1.22,.50,.50,.56,.50,.014,-1.6,1.4,0,0),
('ct',53.35,67.0,'main'),
('p1',67.0,71.3,1.22,1.08,.47,.54,.50,.52,.013,-1.5,1.2,0,0),
('p2',71.3,77.7,1.02,1.14,.50,.45,.50,.40,.013,-1.4,1.3,0,0),
('05',77.7,82.2,1.20,1.05,.44,.42,.50,.45,.013,1.5,-1.2,0,0),
('p3',82.2,87.5,1.05,1.20,.50,.50,.52,.47,.013,-1.5,1.3,0,0),
('ct',87.5,89.9,'end'),
('p2',89.9,93.9,1.30,1.22,.50,.50,.50,.45,.012,-1,1,0,0)]
END=93.8;X=.5
gx,gy=np.meshgrid((np.arange(W//4)+.5)/(W//4)-.5,(np.arange(H//4)+.5)/(H//4)-.5);gx=gx.astype('f4');gy=gy.astype('f4')
vig=np.clip(1.06-1.15*(gx**2+gy**2*.8),.45,1)[...,None]
VIG=cv2.resize((vig*255).clip(0,255).astype('uint8'),(W,H));VIG=cv2.merge([VIG]*3)
rs=np.random.RandomState(3);GR=[cv2.merge([rs.normal(128,4.2,(H//2,W//2)).clip(0,255).astype('uint8')]*3) for _ in range(5)];GR=[cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR) for g in GR]
def lut(n):
    x=np.arange(256)/255.;c=x+.06*np.sin((x-.5)*2*np.pi)*(-1)*-1 if False else x-.035*np.sin(2*np.pi*x)
    b,g,r=c+.035*(1-x)**2,c*.985,c*.98
    if n in('p1','p2','p3'): b,g,r=c*.90+.05*(1-x)**2,c*.87,c*.87
    if n in('09','12','02'): b,g,r=c*.96+.04*(1-x)**2,c*.90,c*.90
    if n=='09': b,g,r=b*.74+.02,g*.70,r*.70
    if n=='13': b,g,r=c*1.08+.05*(1-x),c*.95,c*.97
    return (np.stack([b,g,r],1).clip(0,1)*255).astype('uint8')[None].reshape(1,256,3)
@functools.lru_cache(2)
def src(n):
    i=cv2.imread(f'work/{n}.jpg')
    if n=='02': # stray lettering on the shelf box
        h,w=i.shape[:2];m=np.zeros((h,w),'uint8');k=w/1280;cv2.rectangle(m,(int(914*k),int(280*k)),(int(956*k),int(304*k)),255,-1);s=cv2.resize(i,None,fx=.25,fy=.25);s=cv2.inpaint(s,cv2.resize(m,(s.shape[1],s.shape[0])),7,cv2.INPAINT_TELEA);s=cv2.resize(s,(w,h));i=np.where(cv2.GaussianBlur(m,(0,0),5)[...,None]>20,s,i)
    if n=='05': # neon green wall light -> brand purple
        hs=cv2.cvtColor(i,cv2.COLOR_BGR2HSV);H_,S_,V_=cv2.split(hs);m=((H_>42)&(H_<78)&(S_>150)&(V_>70)).astype('f4');m[int(i.shape[0]*.72):]*=1;m=cv2.GaussianBlur(m,(0,0),4)[...,None]
        h2=hs.copy();h2[...,0]=132;h2[...,1]=(S_*.72).astype('uint8');i=(i*(1-m)+cv2.cvtColor(h2,cv2.COLOR_HSV2BGR)*m).astype('uint8')
    i=cv2.LUT(i,lut(n));d=cv2.imread(f'work/{n}_d.png',-1).astype('f4')/65535
    if n in('11','04'): d=np.repeat(np.linspace(0,1,d.shape[0],dtype='f4')[:,None],d.shape[1],1) # flat boards: a clean ground plane
    return i,d
def shot(s,t):
    n,a,b=s[:3];u=(t-a+X/2)/(b-a+X)
    if n=='ct': return cv2.imread(f'work/ct/{s[3]}{max(0,min((424 if s[3]=="main" else 86),round((t-a+X/2)*F))):03d}.jpg')
    if n=='3d': return cv2.imread(f'work/3d/{max(0,min(149,round((t-a+X/2)*F))):03d}.jpg')
    z0,z1,x0,y0,x1,y1,par,o0,o1,r0,r1=s[3:];i,d=src(n);h,w=i.shape[:2];e=.65*u+.35*ease(u);L=lambda p,q:p+(q-p)*e
    z=np.exp(L(np.log(z0),np.log(z1)));base=min(w/W,h/H);vw,vh=W*base/z/w,H*base/z/h
    cx=np.clip(L(x0,x1),vw/2+par,1-vw/2-par) if vw+2*par<1 else .5;cy=np.clip(L(y0,y1),vh/2+par,1-vh/2-par) if vh+2*par<1 else .5
    r=np.deg2rad(L(r0,r1));k=W/H;X_=gx*k;px=(X_*np.cos(r)-gy*np.sin(r))/k;py=X_*np.sin(r)+gy*np.cos(r)
    sx=cx+px*vw;sy=cy+py*vh;an=L(o0,o1);ox,oy=par*np.sin(an),par*.45*np.cos(an);dh,dw=d.shape
    D=cv2.remap(d,(sx*dw).astype('f4'),(sy*dh).astype('f4'),1,borderMode=cv2.BORDER_REPLICATE)
    for _ in range(2):D=cv2.remap(d,((sx+ox*(D-.45))*dw).astype('f4'),((sy+oy*(D-.45))*dh).astype('f4'),1,borderMode=cv2.BORDER_REPLICATE)
    mx=cv2.resize(((sx+ox*(D-.45))*w).astype('f4'),(W,H));my=cv2.resize(((sy+oy*(D-.45))*h).astype('f4'),(W,H))
    im=cv2.remap(i,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    if n=='04': # light travelling outward through the traces
        s4=cv2.resize(im,(W//4,H//4)).astype('f4');m=np.clip((s4[...,2]-s4[...,0]-70)/90,0,1);rr=np.hypot((gx+.01)*k,(gy+.03)*1.5)
        g=1+m*(.55*np.maximum(0,np.sin(rr*17-t*5.2))**3-.12);im=cv2.multiply(im,cv2.resize((g[...,None]*np.ones(3,'f4')).astype('f4'),(W,H)),dtype=cv2.CV_8U)
    if n=='11': # inspection light sweep and rack focus
        sw=np.exp(-((gx*k*.8+gy*.6-(-1.3+t*.62))/.16)**2);im=cv2.multiply(im,cv2.resize((.86+.75*sw)[...,None].repeat(3,2).astype('f4'),(W,H)),dtype=cv2.CV_8U)
        bl=1-ease(t/1.5)
        if bl>.02:
            q=cv2.GaussianBlur(cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),.1+14*bl);im=cv2.addWeighted(cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC),min(1,bl*4),im,1-min(1,bl*4),0)
    return im
def zoom(i,z): return cv2.warpAffine(i,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=1,borderMode=cv2.BORDER_REFLECT)
def frame(f):
    t=f/F;k=[j for j,s in enumerate(SH) if s[1]<=t<s[2]]
    if not k: return np.zeros((H,W,3),'uint8') # white collage section: no photo behind
    k=k[0];im=shot(SH[k],t)
    for j,(o,cut) in enumerate(((k-1,SH[k][1]),(k+1,SH[k][2]))): # push-through dissolve
        if 0<=o<len(SH) and abs(t-cut)<X/2 and (SH[o][2]==cut or SH[o][1]==cut):
            m=ease((t-cut+X/2)/X);A,B=(shot(SH[o],t),im) if j==0 else (im,shot(SH[o],t))
            im=cv2.addWeighted(zoom(A,1+.12*m),1-m,zoom(B,1.10-.10*m),m,0)
            g=np.sin(np.pi*m);lk=np.exp(-((gx-(-.9+1.8*m))/.28)**2)*g;im=cv2.add(im,cv2.resize((lk[...,None]*np.float32([90,28,55])).astype('uint8'),(W,H)))
    if t<.7: im=cv2.convertScaleAbs(im,alpha=ease(t/.7))
    im=cv2.multiply(im,VIG,scale=1/255);return cv2.addWeighted(im,1,GR[f%5],1,-128)
if __name__=='__main__':
    a,b=map(int,sys.argv[1:3]);st=int(sys.argv[3]) if len(sys.argv)>3 else 1;os.makedirs('work/bg',exist_ok=True)
    for f in range(a,min(b,int(END*F)),st): cv2.imwrite(f'work/bg/{f:05d}.jpg',frame(f),[1,94])
