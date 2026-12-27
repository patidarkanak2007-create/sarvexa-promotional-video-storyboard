# keep the real skin, moustache and lips of the clip; take only the mouth SHAPE (and the inside of the mouth) from the lip-sync result.  args: clip lipsync out [frame ...]
import sys;sys.path=[p for p in sys.path if 'scratchpad/rk' not in p]
import cv2,numpy as np,glob,os,mediapipe as mp
from scipy.interpolate import LinearNDInterpolator
A,B,O=sys.argv[1:4];o=mp.tasks.vision
def marks(d,n):
    D=o.FaceLandmarker.create_from_options(o.FaceLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_path='rk/w/face.task'),running_mode=o.RunningMode.VIDEO,num_faces=1));P=[]
    for i in range(n):
        f=cv2.imread(f'{d}/{i:04d}.png');H,W=f.shape[:2];r=D.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)),i*40)
        P.append(np.array([[q.x*W,q.y*H] for q in r.face_landmarks[0]]) if r.face_landmarks else P[-1])
    return np.array(P)
n=len(glob.glob(B+'/*.png'));P,G=marks(A,n),marks(B,n);# how far the mouth is open and how wide it is, in both; only these two numbers are taken over
pr=[(13,14),(82,87),(312,317)];gp=lambda Q:np.mean([np.linalg.norm(Q[:,a]-Q[:,b],axis=1) for a,b in pr],0);wd=lambda Q:np.linalg.norm(Q[:,61]-Q[:,291],axis=1)
sm=lambda v:.2*np.pad(v,1,'edge')[:-2]+.6*v+.2*np.pad(v,1,'edge')[2:]
gG,gP,wG,wP=sm(gp(G)),gp(P),sm(wd(G)),wd(P);GAIN=float(os.environ.get('GAIN','1.15'));gT=gG*GAIN;gT[gG<.012*np.ptp(P[0,:,0])]=0;gT=sm(gT)
# opening follows the voice itself: vowel-band strength of each frame, blended with the shape the lip-sync chose; silence closes the mouth
import soundfile as sf
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import gaussian_filter1d
au,sr=sf.read(f"rk/vo/c_{os.path.basename(B)}.wav");au=au if au.ndim==1 else au.mean(1);au=sosfiltfilt(butter(4,[250,3500],'band',fs=sr,output='sos'),au)
au=np.sqrt(np.maximum(gaussian_filter1d(au**2,sr*.014),0));ev=au[np.clip(((np.arange(n)+.5)*sr/25).astype(int),0,len(au)-1)];ev=np.clip(ev/np.quantile(ev,.88),0,1.1);fh=np.linalg.norm(P[:,10]-P[:,152],axis=1)
raw=gp(G)/fh;gT=fh*(.075*ev**.9+.55*raw*np.clip(ev*2.5,0,1));gT[ev<.10]=0
DN=os.environ.get('DON')
if DN:                                                                              # this scene has no clearly open mouth of its own: use one open mouth of another scene, a bit darker
    N2=len(glob.glob(f'rk/lp/{DN}/*.png'));GD=marks(f'rk/lp/{DN}',N2);rd=gp(GD)/np.linalg.norm(GD[:,10]-GD[:,152],axis=1);JD=int(np.argsort(rd)[-4]);IMD=(cv2.imread(f'rk/lp/{DN}/{JD:04d}.png')*.72).astype(np.uint8);print('LP2 donor',DN,JD,rd[JD].round(3))
def donor(i):                                                                       # inside of the mouth from the nearest frame that is open enough
    c=np.abs(np.arange(n)-i)*.0006+np.maximum(0,.95*max(min(gT[i]/fh[i],np.quantile(raw,.93)),.045)-raw)*8;return int(np.argmin(c))
LL=[146,91,181,84,17,314,405,321,375,95,88,178,87,14,317,402,318,324,77,90,180,85,16,315,404,320,307,96,89,179,86,15,316,403,319,325]
IN=[78,191,80,81,82,13,312,311,310,415,308,324,318,402,317,14,87,178,88,95]
os.makedirs(O,exist_ok=True);S=[int(x) for x in sys.argv[4:]] or range(n)
for i in S:
    a,b=cv2.imread(f'{A}/{i:04d}.png'),cv2.imread(f'{B}/{i:04d}.png');q=P[i];H,W=a.shape[:2];fw=np.ptp(q[:,0])
    ex=q[454]-q[234];ex/=np.linalg.norm(ex);dn=np.array([-ex[1],ex[0]]);c0=(q[61]+q[291])/2;X_=(q-c0)@ex;Y_=(q-c0)@dn;hw=wP[i]/2
    lip=(q[14]-c0)@dn;low=np.clip((Y_-lip)/(fw*.02)+1,0,1);low[LL]=1;up=[185,40,39,37,0,267,269,270,409,191,80,81,82,13,312,311,310,415,78,308,61,291];low[up]=0
    ph=np.where(np.isin(np.arange(len(q)),LL),np.clip(1-(X_/hw)**2,0,1),np.exp(-(X_/(fw*.30))**2));dg=gT[i]-gP[i]
    wx=np.exp(-(np.clip(np.abs(X_)-hw,0,None)/(fw*.12))**2)*np.exp(-(Y_/(fw*.22))**2)*np.clip((Y_-(q[2]-c0)@dn)/(fw*.08),0,1);sx=.55*(wG[i]/wP[i]-1)
    t=q+dn*(dg*low*ph)[:,None]+ex*(X_*sx*wx)[:,None];x0,y0,x1,y1=[int(v) for v in(max(q[:,0].min()-20,0),max(q[:,1].min(),0),min(q[:,0].max()+20,W),min(q[:,1].max()+40,H))]
    c=np.array([[x,y] for x in np.linspace(x0,x1,8) for y in(y0,y1)]+[[x,y] for y in np.linspace(y0,y1,8) for x in(x0,x1)],float)
    f=LinearNDInterpolator(np.r_[t,c],np.r_[q-t,c*0],0.);X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));u=f(X,Y).astype(np.float32);u=cv2.GaussianBlur(u,(0,0),1.2)
    v=cv2.remap(a,X.astype(np.float32)+u[...,0],Y.astype(np.float32)+u[...,1],cv2.INTER_LANCZOS4).astype(np.float32);# inside of the mouth: his own teeth when his mouth was open far enough, otherwise the lip-sync picture moved onto the new lips
    jd=donor(i);bd,gd=(IMD,GD[JD]) if DN else (cv2.imread(f'{B}/{jd:04d}.png'),G[jd]);M=np.linalg.lstsq(np.c_[gd[IN],np.ones(20)],t[IN]-[x0,y0],rcond=None)[0].T;Mx=np.eye(2,3) if M is None else M
    g=cv2.warpAffine(bd,Mx,(x1-x0,y1-y0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);g=np.clip(g+.6*(g-cv2.GaussianBlur(g,(0,0),1.5)),0,255)
    own=np.clip((gP[i]/max(gT[i],1e-3)-.8)/.2,0,1);g=v*own+g*(1-own);sh=np.clip(1-gT[i]/(fw*.018),0,1)*np.clip((gP[i]/fw-.02)/.03,0,1)*.95;g=g*(1-sh)+np.float32([38,32,62])*sh
    go=np.linalg.norm(q[13]-q[14])/fw;k=np.zeros(v.shape[:2],np.float32);cv2.fillPoly(k,[((t[IN]-[x0,y0])*16).round().astype(np.int32)],1.,cv2.LINE_AA,4);k=cv2.dilate(k,np.ones((5,3) if gT[i]<fw*.018 else (3,3))) if go>.03 else k;gap=np.linalg.norm(t[13]-t[14])/fw;k=cv2.GaussianBlur(k,(0,0),1.3)[...,None]*max(np.clip((gap-.008)/.015,0,1),np.clip((go-.02)/.03,0,1))
    z=a.copy();z[y0:y1,x0:x1]=(v*(1-k)+g*k).clip(0,255);cv2.imwrite(f'{O}/{i:04d}.png',z)
print('LP2',O,len(list(S)))
