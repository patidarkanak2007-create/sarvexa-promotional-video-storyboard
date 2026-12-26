# clip 5 again, allowing for the slow zoom the reel adds to this shot
import cv2,numpy as np
k=cv2.VideoCapture('g8_1080.mp4');v=cv2.VideoCapture('ct/c5.mp4');G=[]
while 1:
    o,f=v.read()
    if not o:break
    G.append(f)
d=[]
k.set(1,250);n=250;F={}
while n<360:
    o,f=k.read();F[n]=f;n+=1
for t in np.arange(1.1,4.6,.35):
    n=round((t+10)*24);u=n/24-10.5;z=1+.008*u;s=1594/360;g=F[n]
    M=np.float32([[s*z,0,540-(540+877)*z],[0,s*z,330+797-797*z]])
    e=[np.abs(g[430:900,420:680].astype(float)-cv2.warpAffine(G[round(t*24)+j],M,(1080,1920))[430:900,420:680]).mean() for j in range(-4,5)];d.append(int(np.argmin(e))-4)
print('clip 5 video frame shift',d)
