import cv2,numpy as np,subprocess,librosa
from scipy.signal import correlate
subprocess.run('ffmpeg -v error -y -i g16_1080.mp4 -vn -ac 1 -ar 16000 voc/fin.wav',shell=True);A=librosa.load('voc/fin.wav',sr=16000)[0]
k=cv2.VideoCapture('g16_1080.mp4');F=[]
while 1:
    o,f=k.read()
    if not o:break
    F.append(cv2.cvtColor(cv2.resize(f,(640,360),interpolation=3),6))
for c,a,b,off in((1,1.5,5.9,-1.0),(2,2.0,6.6,3.5),(5,.9,4.6,18.0),(7,.7,4.2,27.0)):
    r=librosa.load(f'voc/v{c}.wav',sr=16000)[0][int(a*16000):int(b*16000)];s=int((a+off-.5)*16000);seg=A[s:s+len(r)+16000];al=int(np.argmax(correlate(seg,r,'valid')))/16000-.5
    v=cv2.VideoCapture(f'ct/c{c}.mp4');G=[]
    while 1:
        o,f=v.read()
        if not o:break
        G.append(cv2.cvtColor(f,6))
    R=dict(zip((1,2,5,7),((270,20,370,110),(200,30,300,110),(270,45,370,125),(270,40,370,120))))[c];x,y,X,Y=R;d=[]
    for t in np.arange(a+.2,b,.35):
        n=round((t+off)*24);g=F[n][y:Y,x:X].astype(float);e=[np.abs(g-G[round(t*24)+j][y:Y,x:X]).mean() for j in range(-4,5)];d.append(int(np.argmin(e))-4)
    print('clip',c,'audio shift ms',round(al*1000,1),'video frame shift',d)
