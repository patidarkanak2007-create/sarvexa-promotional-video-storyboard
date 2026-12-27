# mouth opening (as a share of face height) in the clip, the lip-sync result and the final frames, against the voice
import cv2,numpy as np,mediapipe as mp,sys,soundfile as sf,os
from scipy.signal import butter,sosfiltfilt
o=mp.tasks.vision;k=sys.argv[1];n=len(os.listdir(f'rk/lp/{k}'))
def gap(d):
    D=o.FaceLandmarker.create_from_options(o.FaceLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_path='rk/w/face.task'),running_mode=o.RunningMode.IMAGE,num_faces=1));g=[]
    for i in range(n):
        r=D.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(cv2.imread(f'{d}/{i:04d}.png'),cv2.COLOR_BGR2RGB))).face_landmarks
        g.append(np.hypot((r[0][13].x-r[0][14].x)*544,(r[0][13].y-r[0][14].y)*960)/abs((r[0][10].y-r[0][152].y)*960) if r else np.nan)
    g=np.array(g);return np.where(np.isnan(g),np.nanmean(g),g)
a,sr=sf.read(f'rk/vo/c_{k}.wav');a=a if a.ndim==1 else a.mean(1);a=sosfiltfilt(butter(4,[300,3000],'band',fs=sr,output='sos'),a)
e=np.log(np.array([np.sqrt((a[int(i*sr/25):int((i+1)*sr/25)]**2).mean()) for i in range(n)])+3e-3)
G={x:gap(d) for x,d in(('clip',f'rk/in_{k}'),('lips',f'rk/lp/{k}'),('final',f'{sys.argv[2]}/{k}'))}
c=lambda x,y:round(float(np.corrcoef(x,y)[0,1]),2)
for x,g in G.items():print('SY',k,x,'open mean %.3f sd %.3f'%(g.mean(),g.std()),{s:c(g[max(0,s):n+min(0,s)],e[max(0,-s):n-max(0,s)]) for s in range(-4,5)})
print('SY',k,'final~lips',c(G['final'],G['lips']),'final~clip',c(G['final'],G['clip']),'quiet/loud lips',G['lips'][e<np.quantile(e,.2)].mean().round(3),G['lips'][e>np.quantile(e,.7)].mean().round(3),'final',G['final'][e<np.quantile(e,.2)].mean().round(3),G['final'][e>np.quantile(e,.7)].mean().round(3))
