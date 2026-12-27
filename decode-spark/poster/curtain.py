# White cloth pulled together at one point, for poster 3. Writes curtain.png (3240 x 4050, transparent).
import numpy as np,cv2
W,H=1620,2025;k=1.5;x,y=np.meshgrid(np.arange(W)/k,np.arange(H)/k)
yp=640;d=(y-yp);p=np.exp(-(d/210)**2) # p: how close to the tie
L=np.where(d<0,250+245*np.exp(-(d/330)**2),300+195*np.exp(-(d/330)**2))+10*np.sin(y/70)*(1-p);R=np.where(d<0,640-72*p,650-82*p)
u=(x-L)/(R-L);w=u+.05*np.sin(y/190+u*4)*(1-p)
h=np.zeros_like(u)
for f,a,ph,s in((3.1,1,.4,.0009),(5.7,.55,1.9,-.0014),(9.3,.26,.7,.002),(15,.1*1.6,2.2,.001)): h+=a*np.sin(2*np.pi*f*w+ph+s*d*3)
h=h*(.62+.6*p)+.5*np.sin(d/120+u*5)*(1-p)*.5
h=cv2.GaussianBlur(h.astype(np.float32),(0,0),2.2);gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=5)/20;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=5)/20
n=1/np.sqrt((gx*5)**2+(gy*5)**2+1);light=(-gx*5*-.62+gy*5*.2+.76)*n
occ=np.clip((h-cv2.GaussianBlur(h,(0,0),16))*.12,-.17,.06);v=np.clip(.36+.66*light+occ,.3,1.0);v=1-(1-np.clip(v,.36,1))*.62
fade=np.clip((u-.74)/.26,0,1)**1.4;v=v*(1-fade)+.985*fade # the right side runs into the white wall
v-=.18*np.exp(-(d/16)**2)*(1-fade*.4)
c=np.stack([v*255+3,v*250+3,v*246+2],-1).clip(0,255) # B,G,R: slightly cool white
a=np.clip((x-L)*k+.5,0,1);a=np.where(x>R,1-np.clip((x-R)/60,0,1),a)
c=cv2.resize(c.astype(np.uint8),(3240,4050),interpolation=cv2.INTER_CUBIC);a=cv2.resize((a*255).astype(np.uint8),(3240,4050),interpolation=cv2.INTER_CUBIC)
cv2.imwrite('curtain.png',np.dstack([c,a]))
