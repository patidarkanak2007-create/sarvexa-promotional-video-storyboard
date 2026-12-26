import cv2,numpy as np,os,sys,glob
cv2.setNumThreads(1);N={'a':126,'b':126,'g':108,'j':102};SRC={'a':('1_full',24),'b':('2_full',42),'g':('5_full',12),'j':('7_full',12)}
def lay(n,i):  # canvas w,h, scale from 720-row source, first source row at canvas top
    if n=='a':return (1080,1920,2.1,655-1920/2.1) if i<60 else (1080,1920,2.92,2)
    return {'b':(1080,1920,2.05,718-1920/2.05),'g':(1080,1080,2.25,40),'j':(1080,1000,2.05,478-1000/2.05)}[n]
def keys(n):return sorted(int(os.path.basename(p)[:-4]) for p in glob.glob(f'w11/k/{n}/*.png'))
def src(n,i):r,s=SRC[n];return cv2.imread(f'ct/up/{r}_{s+i}.jpg')
def gray(n,i):return cv2.cvtColor(cv2.resize(src(n,i),(640,360),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);yy,xx=np.mgrid[0:360,0:640].astype('float32')
KC={}
def kmask(n,k):
    if (n,k) not in KC:
        if len(KC)>4:KC.clear()
        KC[n,k]=(cv2.imread(f'w11/k/{n}/{k}.png',0),gray(n,k))
    return KC[n,k]
def warp(n,i,k):
    m,g=kmask(n,k)
    if i==k:return m.astype('float32')
    f=dis.calc(gray(n,i),g,None);f=cv2.resize(f,(1280,720))*2;Y,X=np.mgrid[0:720,0:1280].astype('float32')
    return cv2.remap(m,X+f[...,0],Y+f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype('float32')
def alpha(n,i):
    K=keys(n);a=max(k for k in K if k<=i);b=min(k for k in K if k>=i);w=0 if a==b else (i-a)/(b-a);M=warp(n,i,a)*(1-w)+(warp(n,i,b)*w if w else 0)
    c,l,st,_=cv2.connectedComponentsWithStats((M>110).astype('uint8'));big=(l==1+np.argmax(st[1:,4])).astype('uint8')
    gate=cv2.GaussianBlur(cv2.dilate(big,np.ones((9,9))).astype('float32'),(0,0),1.5)
    core=cv2.GaussianBlur(cv2.erode(big,np.ones((9,9))).astype('float32'),(0,0),1.5)
    p=cv2.imread(f'w11/p/{n}/{i}.png',-1).astype('float32');r=p[...,3]/255
    # hair and finger edges come from the video matte, the body shape from the still matte
    A=np.maximum(np.minimum(np.maximum(r,.0),gate),core);A=np.where(gate>.02,np.maximum(A,np.minimum(M/255,gate)*.6+A*.4),0)
    A=np.clip((A-.08)/.87,0,1)
    # arms and hands: tight still matte only, pulled in slightly, so nothing of the old room survives beside them
    T=np.clip((cv2.GaussianBlur(np.minimum(M/255,gate),(0,0),.8)-.45)/.5,0,1);top=np.where(big.any(1))[0][0];w=np.clip((np.arange(720)-(top+230))/50,0,1)[:,None]
    # bright blue or lavender is never skin or the dark jacket: it is old screen light between the fingers
    q=cv2.GaussianBlur(cv2.resize(src(n,i),(1280,720),interpolation=cv2.INTER_AREA),(0,0),1).astype('float32')
    bl=((q[...,0]>q[...,2]+6)&(q.max(2)>105)).astype('uint8');bl=cv2.GaussianBlur(cv2.dilate(bl,np.ones((5,5))).astype('float32'),(0,0),1.2);T=T*(1-np.clip(bl*1.3,0,1))
    return (A*(1-w)+T*w).astype('float32'),p[...,:3]
def cxs(n):
    q=f'cq/cx_{n}.npy'
    if os.path.exists(q):return np.load(q)
    v=[]
    for i in range(N[n]):
        a=cv2.imread(f'w11/p/{n}/{i}.png',-1)[...,3]>128;ys=np.where(a.sum(1)>20)[0];y=ys[0];v.append(np.median(np.where(a[y:y+110])[1]))
    v=np.convolve(np.pad(v,12,'edge'),np.ones(25)/25,'valid');np.save(q,v);return v
c=cv2.VideoCapture('hd/src/918.mp4');BG=[]
while len(BG)<126:
    ok,f=c.read()
    if not ok:break
    BG.append(cv2.GaussianBlur(cv2.resize(f,(1920,1080),interpolation=cv2.INTER_AREA),(0,0),6))
G=[np.random.default_rng(j).normal(0,3,(1920,1080,1)).astype('float32') for j in range(4)]
def one(n,i,out):
    W,H,s,top=lay(n,i);A0,fg=alpha(n,i);cx=cxs(n)[i];M=np.array([[s,0,W/2-cx*s],[0,s,-top*s]],'float32');M2=np.array([[s/2,0,W/2-cx*s],[0,s/2,-top*s]],'float32')
    A=cv2.warpAffine(A0,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,1)
    soft=cv2.warpAffine(fg,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);hi=cv2.warpAffine(src(n,i).astype('float32'),M2,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    inn=cv2.GaussianBlur(cv2.erode((A>.97).astype('uint8'),np.ones((7,7))).astype('float32'),(0,0),2.5)[...,None];F=hi*inn+soft*(1-inn);F=F+.55*(F-cv2.GaussianBlur(F,(0,0),2))
    b=BG[i%len(BG)];z=1.35 if s>2.5 else 1;bw=int(1080*W/H/z);bh=int(1080/z);x0=int((1920-bw)*.62);y0=int((1080-bh)*.35);B=cv2.resize(b[y0:y0+bh,x0:x0+bw],(W,H),interpolation=cv2.INTER_CUBIC).astype('float32')*1.05+4
    A=A[...,None];F=F*np.array([.98,1.,1.03],'float32')*1.05+2;o=F*A+B*(1-A)+G[i%4][:H,:W];cv2.imwrite(out,o.clip(0,255).astype('uint8'),[1,95])
if __name__=='__main__':
    n,j,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);os.makedirs(f'w13/clip/{n}',exist_ok=True)
    for i in range(j*N[n]//m,(j+1)*N[n]//m):one(n,i,f'w13/clip/{n}/{i}.jpg')
    print(n,j,'ok',flush=True)
