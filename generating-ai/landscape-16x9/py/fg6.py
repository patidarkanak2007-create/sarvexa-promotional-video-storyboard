import cv2,numpy as np,sys,os
sys.path.insert(0,'py')
import mod
g0=None
for i in range(12,121):
    I=cv2.imread(f'ct/up/5_full_{i}.jpg');p=f'ct/up/m5_{i}.png';R=I[:,198*4:442*4]
    m=cv2.imread(p,0)
    if m is None:
        k=min(max(i,13),113);cv2.imwrite('ct/up/5_198_0_%d.jpg'%i,R,[1,96]);g=cv2.dilate(cv2.imread(f'ct/up/m5_{k}.png',0),np.ones((9,9),'u1'),iterations=5)/255.;m=(mod.mt(i)*g).astype('u1')
    a=np.zeros(I.shape[:2],'u1');a[:,198*4:442*4]=m;f=round(18.5*24)+i-12
    if f<552:cv2.imwrite(f'w6/clip/g/{f}.webp',np.dstack([I,a]),[64,90])
print('FG6')
