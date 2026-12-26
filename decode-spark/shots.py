# Builds the 2160x3840 background plate for every frame.
# shots.py extract            -> pulls source frames for stock footage
# shots.py render part n [step] -> writes bg/00000.jpg ...
import sys,os,cv2,numpy as np,subprocess,glob
cv2.setNumThreads(1)
W,H,FPS=2160,3840,30
# photo: (name, (cx,cy,zoom) start, end, (parallax x,y), dolly)  coords in original photo pixels
# clip:  (id, source start, seconds of source used, crop centre 0..1, grade gain)
S=[
(0.0,2.5,'p','presenter',(668,430,1.0),(668,395,1.30),(-7,3),.10),
(2.5,4.0,'v',47051,1.2,2.4,.60,1.12),
(4.0,5.5,'v',46635,1.0,2.6,.72,1.0),
(5.5,8.0,'p','dev',(440,400,1.08),(955,395,1.12),(12,2),.05),
(8.0,10.0,'p','presenter',(668,330,1.55),(668,325,1.80),(6,2),.08),
(10.0,12.0,'p','meeting',(618,392,1.02),(596,340,1.22),(8,2),.08),
(12.0,14.0,'p','workflow',(420,430,1.05),(660,410,1.12),(12,2),.06),
(14.0,17.0,'p','cap',(1504,430,1.22),(1504,430,1.0),(0,0),.0),
(17.0,20.0,'v',31771,2.0,4.2,.55,1.05),
(20.0,21.5,'v',41646,3.2,2.2,.50,1.15),
(21.5,23.0,'v',31510,2.0,2.6,.45,.9),
(23.0,24.5,'v',47050,4.0,3.4,.45,1.0),
(24.5,26.0,'v',47258,1.0,3.0,.62,.92),
(26.0,27.5,'v',23219,3.0,5.6,.50,1.1),
(27.5,30.0,'v',46680,2.0,3.0,.36,.82),
(30.0,32.5,'p','classroom',(655,430,1.02),(672,352,1.26),(9,2),.10),
(32.5,35.0,'v',23158,6.0,3.4,.40,.95),
(34.0,35.5,'p','cert',(835,430,1.0),(835,425,1.03),(0,0),.0),
(35.0,38.5,'p','presenter',(668,395,1.24),(668,425,1.02),(7,-3),.10),
(38.5,45.0,'p','horizon',(764,430,1.0),(764,470,1.16),(0,0),.0),
]
if os.path.exists('cuts.txt'):   # final beat-locked cut times
    c=[float(x) for x in open('cuts.txt').read().split()];S=[(c[i],c[i+1])+s[2:] for i,s in enumerate(S)]
BR='br';sm=lambda x:x*x*(3-2*x)
def ramp(u): # fast in, slow middle, fast out
    return .5+(.45*(2*u-1)+.55*(2*u-1)**3)/2
def info(i):
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',f'{BR}/{i}.mp4'],capture_output=True,text=True).stdout.strip().split(',')
    a,b=r[2].split('/');return int(r[0]),int(r[1]),int(a)/int(b)
def extract():
    for s in S:
        if s[2]!='v':continue
        a,b,_,i,t0,dur,cx,_g=s;w,h,f=info(i);cw=int(h*9/16)//2*2;d=f'src/{i}' if h==720 else f'up/{i}'
        if os.path.isdir(f'src/{i}') or os.path.isdir(f'up/{i}'):continue
        os.makedirs(d,exist_ok=True);x=int(np.clip(cx*w-cw/2,0,w-cw))
        subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(dur+.2),'-i',f'{BR}/{i}.mp4','-vf',f'crop={min(cw,w)}:{h}:{x}:0','-q:v','1',d+'/%04d.jpg'],check=True);print(i,w,h,f,len(os.listdir(d)))
def grade(im,g=1.):
    x=im.astype('f4')/255*g;l=x@np.array([.114,.587,.299],'f4')
    x=x+(1-np.clip(l*2.2,0,1))[...,None]*np.array([.030,.006,-.012],'f4')      # blue shadows
    x=np.clip(x,0,1);x=x*(1-.22)+(x*x*(3-2*x))*.22                             # gentle contrast
    return x
rng=np.random.default_rng(1);G=[cv2.resize(rng.normal(0,.011,(H//2,W//2)).astype('f4'),(W,H)) for _ in range(6)]
cache={}
def photo(n):
    if n not in cache:
        cache.clear();p=f'img/{n}_4k.png';im=cv2.imread(p if os.path.exists(p) else f'img/{n}.png');d=cv2.imread(f'img/{n}_d.png',-1).astype('f4')/65535
        d=cv2.GaussianBlur(cv2.dilate(d,np.ones((7,7))),(0,0),2.5);cache[n]=(im,d,im.shape[1]/d.shape[1])
    return cache[n]
yy,xx=np.mgrid[0:H//4,0:W//4].astype('f4');xx=xx*4+1.5;yy=yy*4+1.5
def render(k):
    t=k/FPS;s=next(s for s in S if s[0]-1e-6<=t<s[1]-1e-6);a,b=s[:2];u=(t-a)/(b-a)
    if s[2]=='p':
        n,A,B,off,dol=s[3:];im,d,q=photo(n);h0,w0=d.shape;e=.55*u+.45*sm(u)
        if n in('dev','workflow'):e=sm(u)
        c=[A[i]+(B[i]-A[i])*e for i in range(3)];z=H/h0*c[2]
        cx=np.clip(c[0],W/2/z,w0-W/2/z);cy=np.clip(c[1],H/2/z,h0-H/2/z)
        hx=np.sin(t*2.1)*1.0+np.sin(t*3.7)*.4;hy=np.cos(t*1.7)*.9                  # hand-held drift
        U=cx+(xx-W/2)/z;V=cy+(yy-H/2)/z;X,Y=U,V;d0=.45;p=2*u-1
        if off!=(0,0) or dol:
            for _ in range(4):
                D=cv2.remap(d,X.astype('f4'),Y.astype('f4'),1,borderMode=cv2.BORDER_REPLICATE)-d0
                X=U+D*(off[0]*p+hx)-(U-cx)*D*dol*p;Y=V+D*(off[1]*p+hy)-(V-cy)*D*dol*p
        X=cv2.resize(X.astype('f4'),(W,H))*q;Y=cv2.resize(Y.astype('f4'),(W,H))*q
        o=cv2.remap(im,X,Y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);o=grade(o,.93 if n in('meeting','classroom') else 1.)
    else:
        i,t0,dur,cx,g=s[3:];w,h,f=info(i) if i not in cache.setdefault('i',{}) else cache['i'][i]
        N0=len(os.listdir(f'src/{i}' if os.path.isdir(f'src/{i}') else f'up/{i}'));m=min(int(ramp(round((t-a)*FPS)/round((b-a)*FPS))*dur*f),N0-1);o=cv2.imread(f'up/{i}/{m+1:04d}.jpg')
        z=1.0+.10*u;h1,w1=o.shape[:2];sc=max(W/w1,H/h1)*z
        M=np.array([[sc,0,W/2-sc*w1/2],[0,sc,H/2-sc*h1/2]]);o=grade(cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_CUBIC),g)
    # impact zoom-blur on the first 3 frames after a cut
    o=o+G[k%6][...,None]
    return (np.clip(o,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    if sys.argv[1]=='extract':extract()
    elif sys.argv[1]=='at':
        os.makedirs('st',exist_ok=True)
        for t in sys.argv[2].split(','):cv2.imwrite(f'st/{float(t):05.2f}.jpg',cv2.resize(render(round(float(t)*30)),(540,960),interpolation=cv2.INTER_AREA))
    else:
        p,n=int(sys.argv[2]),int(sys.argv[3]);os.makedirs('bg',exist_ok=True);N=round(S[-1][1]*FPS)
        kind=sys.argv[4];ks=[k for k in range(N) if next(s for s in S if s[0]-1e-6<=k/FPS<s[1]-1e-6)[2]==kind];ks=ks[len(ks)*p//n:len(ks)*(p+1)//n]
        for k in ks:
            if os.path.exists(f'bg/{k:05d}.jpg'):continue
            cv2.imwrite(f'bg/{k:05d}.jpg',render(k),[1,94])
