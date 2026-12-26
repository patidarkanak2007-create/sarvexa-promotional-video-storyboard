import cv2,numpy as np,os,sys
from concurrent.futures import ThreadPoolExecutor as T
cv2.setNumThreads(1);N={'a':126,'b':126,'g':108,'j':102}
# clip: canvas w,h, presenter scale, cut row (burned-in text below it), background offset
K={'a':(1080,1920,1.95,720),'b':(1080,1920,2.05,720),'g':(1080,1080,1.75,720),'j':(1080,1000,2.05,478)}
c=cv2.VideoCapture('hd/src/918.mp4');BG=[]
while len(BG)<130:
    ok,f=c.read()
    if not ok:break
    f=cv2.resize(f,(1920,1080),interpolation=cv2.INTER_AREA);BG.append(cv2.GaussianBlur(f,(0,0),9))
def clean(a):
    n,l,st,_=cv2.connectedComponentsWithStats((a>225).astype('uint8'));
    if n<2:return a
    m=(l==1+np.argmax(st[1:,4])).astype('uint8');m=cv2.dilate(m,np.ones((23,23)));return (a*cv2.GaussianBlur(m.astype('float32'),(0,0),2)).clip(0,255)
def head(n,i):
    a=cv2.imread(f'w11/p/{n}/{i}.png',-1)[:,:,3];a=clean(a);ys=np.where((a>128).sum(1)>20)[0];y=ys[0] if len(ys) else 0;xs=np.where(a[y:y+110]>128)[1];return y,float(np.median(xs))
rng=np.random.default_rng(1);G=[rng.normal(0,3.2,(1920,1080,1)).astype('float32') for _ in range(4)]
def run(n):
    W,H,s,cut=K[n];h=np.array([head(n,i) for i in range(N[n])]);cx=np.convolve(np.pad(h[:,1],12,'edge'),np.ones(25)/25,'valid')
    os.makedirs(f'w11/clip/{n}',exist_ok=True)
    def one(i):
        p=cv2.imread(f'w11/p/{n}/{i}.png',-1).astype('float32');a=clean(p[:,:,3])/255;f=p[:,:,:3]
        a=np.clip((a-.06)/.9,0,1);oy=H-cut*s
        M=np.array([[s,0,W/2-cx[i]*s],[0,s,oy]],'float32');F=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);A=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR)[:,:,None]
        F=F+.75*(F-cv2.GaussianBlur(F,(0,0),2.2))
        b=BG[i%len(BG)];bw=int(1080*W/H) if W/H<1.6 else 1920;x0=int((1920-bw)*.62);B=cv2.resize(b[:,x0:x0+bw],(W,H),interpolation=cv2.INTER_CUBIC).astype('float32')*1.08+6
        wrap=cv2.GaussianBlur(B,(0,0),25)*.10*(1-cv2.GaussianBlur(A,(0,0),10)[:,:,None])   # office light spilling onto her edges
        F=(F*np.array([.97,1.0,1.05],'float32')*1.06+3)+wrap
        o=F*A+B*(1-A)+G[i%4][:H,:W];cv2.imwrite(f'w11/clip/{n}/{i}.jpg',o.clip(0,255).astype('uint8'),[1,95])
    with T(3) as e:list(e.map(one,range(N[n])))
    print(n,'ok',flush=True)
for n in sys.argv[1:]:run(n)
