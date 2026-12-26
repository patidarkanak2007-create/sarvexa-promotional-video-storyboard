# mouth of each frame re-drawn from the voice (MuseTalk v1.5, MIT), run on the CPU
import sys,os;sys.path=[p for p in sys.path if 'scratchpad/rk' not in p]
import cv2,numpy as np,torch,glob,json,mediapipe as mp,time
from diffusers import UNet2DConditionModel,AutoencoderKL
from transformers import WhisperModel
sys.path.insert(0,'rk/mt/MuseTalk')
from musetalk.utils.audio_processor import AudioProcessor
torch.set_num_threads(4);T=torch.bfloat16
src,wav,out,FPS=sys.argv[1],sys.argv[2],sys.argv[3],25
fs=[cv2.imread(f) for f in sorted(glob.glob(src+'/*.png'))];H,W=fs[0].shape[:2]
o=mp.tasks.vision;d=o.FaceLandmarker.create_from_options(o.FaceLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_path='rk/w/face.task'),running_mode=o.RunningMode.VIDEO,num_faces=1))
P=[]
for i,f in enumerate(fs):
    r=d.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)),i*40);P.append(np.array([[q.x*W,q.y*H] for q in r.face_landmarks[0]]) if r.face_landmarks else (P[-1] if P else None))
assert P[0] is not None,'no face';P=np.array(P)
k=np.array([1,2,3,2,1.])/9;Pp=np.pad(P,((2,2),(0,0),(0,0)),'edge');P=sum(k[j]*Pp[j:j+len(P)] for j in range(5))
print('face w',np.ptp(P[...,0],1).mean().round(),flush=True)
ap=AudioProcessor('rk/w/whisper');wh=WhisperModel.from_pretrained('rk/w/whisper').eval()
unet=UNet2DConditionModel(**json.load(open('rk/w/musetalk.json')));unet.load_state_dict(torch.load('rk/w/unet.pth',map_location='cpu'));unet=unet.to(T).eval();vae=AutoencoderKL.from_pretrained('rk/w/vae').to(T).eval();sf=vae.config.scaling_factor
pe=torch.zeros(100,384);pos=torch.arange(100.)[:,None];dv=torch.exp(torch.arange(0,384,2)*(-np.log(1e4)/384));pe[:,0::2]=torch.sin(pos*dv);pe[:,1::2]=torch.cos(pos*dv)
OV=[c.start for c in o.FaceLandmarksConnections.FACE_LANDMARKS_FACE_OVAL]
os.makedirs(out,exist_ok=True);t0=time.time()
with torch.no_grad():
    F,L=ap.get_audio_feature(wav);A=ap.get_whisper_chunk(F,'cpu',torch.float32,wh,L,fps=FPS);n=min(len(A),len(fs))
    for s in range(0,n,8):
        X=[];B=[]
        for i in range(s,min(s+8,n)):
            p=P[i];x1,x2=p[OV,0].min(),p[OV,0].max();y2=p[OV,1].max();c=p[197,1];y1=c-(y2-c);x1,y1,x2,y2=[int(v) for v in(max(x1,0),max(y1,0),min(x2,W),min(y2+10,H))];B.append((x1,y1,x2,y2))
            im=cv2.cvtColor(cv2.resize(fs[i][y1:y2,x1:x2],(256,256),interpolation=cv2.INTER_LANCZOS4),cv2.COLOR_BGR2RGB);t=torch.from_numpy(im.copy()).permute(2,0,1).float()/255;h=t.clone();h[:,128:]=0;X+=[h*2-1,t*2-1]
        z=vae.encode(torch.stack(X).to(T)).latent_dist.mode()*sf;z=torch.cat([z[0::2],z[1::2]],1)
        e=vae.decode(unet(z,torch.tensor([0]),encoder_hidden_states=(A[s:s+len(B)]+pe[:A.shape[1]]).to(T)).sample/sf).sample.float();e=((e/2+.5).clamp(0,1)*255).permute(0,2,3,1).numpy()
        for j,(x1,y1,x2,y2) in enumerate(B):
            i=s+j;f=fs[i].astype(np.float32);w,h=x2-x1,y2-y1;g=cv2.resize(e[j][...,::-1],(w,h),interpolation=cv2.INTER_LANCZOS4)
            m=np.zeros((H,W),np.float32);cv2.fillConvexPoly(m,cv2.convexHull(P[i][OV].astype(np.int32)),1.);ym=int(P[i][2,1]);m[:ym]=0;b=max(5,int(w*.09))|1;m=cv2.GaussianBlur(cv2.erode(m,np.ones((b//2+1,)*2)),(b,b),0)[y1:y2,x1:x2,None]
            f[y1:y2,x1:x2]=f[y1:y2,x1:x2]*(1-m)+g*m;cv2.imwrite(f'{out}/{i:04d}.png',f.clip(0,255).astype(np.uint8))
        print('L',min(s+8,n),n,round(time.time()-t0),flush=True)
