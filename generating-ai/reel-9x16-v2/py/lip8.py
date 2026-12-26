import cv2,numpy as np,subprocess,librosa
from scipy.signal import correlate
subprocess.run('ffmpeg -v error -y -i g8_1080.mp4 -vn -ac 1 -ar 16000 voc/fin8.wav',shell=True);A=librosa.load('voc/fin8.wav',sr=16000)[0]
k=cv2.VideoCapture('g8_1080.mp4');F=[]
while 1:
    o,f=k.read()
    if not o:break
    F.append(cv2.resize(f,(270,480),interpolation=3))
# clip, in, out, timeline offset, crop left edge in source px, source px -> 270x480 scale, y offset
for c,a,b,off,x0,s,y0 in((1,1.5,5.9,-1.0,312-101.25,480/360,0),(2,2.0,6.6,3.5,287-101.25,480/360,0),(5,.9,4.6,10.0,198,1594/360/4,82.5),(7,.7,4.2,17.0,320-101.25,480/360,0)):
    r=librosa.load(f'voc/v{c}.wav',sr=16000)[0][int(a*16000):int(b*16000)];i=int((a+off-.5)*16000);seg=A[i:i+len(r)+16000];al=int(np.argmax(correlate(seg,r,'valid')))/16000-.5
    v=cv2.VideoCapture(f'ct/c{c}.mp4');G=[]
    M=np.float32([[s,0,-x0*s],[0,s,y0]])
    while 1:
        o,f=v.read()
        if not o:break
        G.append(cv2.warpAffine(f,M,(270,480)))
    Y0=int(y0)+20;Y1=Y0+150;d=[]
    for t in np.arange(a+.2,b,.35):
        n=round((t+off)*24);g=F[n][Y0:Y1,80:200].astype(float);e=[np.abs(g-G[min(len(G)-1,round(t*24)+j)][Y0:Y1,80:200]).mean() for j in range(-4,5)];d.append(int(np.argmin(e))-4)
    print('clip',c,'audio shift ms',round(al*1000,1),'video frame shift',d)
