# sync measured in the finished file itself: opening of the mouth in the video against the final mix's own voice track
import cv2,numpy as np,mediapipe as mp,json,soundfile as sf,subprocess
from scipy.signal import butter,sosfiltfilt
o=mp.tasks.vision;f='/home/user/sarvexa-promotional-video-storyboard/output/decode-spark-kunal-reel-1080.mp4';D=o.FaceLandmarker.create_from_options(o.FaceLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_path='rk/w/face.task'),num_faces=1))
subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','16000','rk/fin.wav']);a,sr=sf.read('rk/vo/all.wav');m,s2=sf.read('rk/fin.wav');a=a if a.ndim==1 else a.mean(1)
import librosa;v=librosa.resample(a,orig_sr=sr,target_sr=16000);L=min(len(v),len(m));c=np.fft.irfft(np.fft.rfft(m[:L],2*L)*np.conj(np.fft.rfft(v[:L],2*L)));k=int(np.argmax(c));print('SY voice sits in the file at ms',(k if k<L else k-2*L)/16)
C=cv2.VideoCapture(f);g=[]
while 1:
    ok,x=C.read()
    if not ok:break
    r=D.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(cv2.resize(x,(720,1280)),cv2.COLOR_BGR2RGB))).face_landmarks;g.append(abs(r[0][13].y-r[0][14].y)/abs(r[0][10].y-r[0][152].y) if r else np.nan)
g=np.array(g);h=sosfiltfilt(butter(4,[250,3500],'band',fs=sr,output='sos'),a);e=np.array([np.log(np.sqrt((h[int(i*sr/25):int((i+1)*sr/25)]**2).mean()+1e-9)+3e-3) if int((i+1)*sr/25)<=len(h) else np.nan for i in range(len(g))])
for s in range(-3,4):
    x=g[max(0,s):len(g)+min(0,s)];y=e[max(0,-s):len(g)-max(0,s)];q=~np.isnan(x)&~np.isnan(y);print('SY shift',s,round(float(np.corrcoef(x[q],y[q])[0,1]),2),end=' | ')
print('\nSY faces found',int((~np.isnan(g)).sum()),len(g))
