import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
im=cv2.imread('/root/.claude/uploads/fc21d1ae-0467-5a93-9a4e-ec3932010613/f02471e5-image.jpg');h,w=im.shape[:2];print(w,h)
k=w/1540;S=np.float32([[547,207],[1296,349],[1042,788],[153,549]])*k;FW,FH=1600,1130
M=cv2.getPerspectiveTransform(S,np.float32([[0,0],[FW,0],[FW,FH],[0,FH]]));cv2.imwrite('cert_flat.jpg',cv2.warpPerspective(im,M,(FW,FH),flags=cv2.INTER_CUBIC))
Q=1.25;fw,fh=int(FW*Q),int(FH*Q)
M2=cv2.getPerspectiveTransform(S,np.float32([[0,0],[fw,0],[fw,fh],[0,fh]]));f=cv2.warpPerspective(im,M2,(fw,fh),flags=cv2.INTER_LANCZOS4)
def wipe(x0,y0,x1,y1):  # paper colour from the rows just above and below, plus grain
  x0,y0,x1,y1=[int(v*Q) for v in(x0,y0,x1,y1)];b=cv2.GaussianBlur(f,(0,0),14);t=b[y0-6,x0:x1].astype('f4');d=b[y1+6,x0:x1].astype('f4')
  a=np.linspace(0,1,y1-y0)[:,None,None];p=t[None]*(1-a)+d[None]*a;g=cv2.GaussianBlur(np.random.default_rng(1).normal(0,5,(y1-y0,x1-x0)).astype('f4'),(0,0),1.2)[...,None]
  m=np.zeros((y1-y0,x1-x0),'f4');m[8:-8,8:-8]=1;m=cv2.GaussianBlur(m,(0,0),4)[...,None];f[y0:y1,x0:x1]=np.clip(f[y0:y1,x0:x1]*(1-m)+(p+g)*m,0,255)
wipe(330,652,1270,765);wipe(1040,908,1280,948);wipe(700,120,900,240) if 0 else None
R=Image.fromarray(f[:,:,::-1]);d=ImageDraw.Draw(R);SB='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf';SR=SB.replace('Bold','Regular');SI=SB.replace('Bold','BoldItalic')
def T(x,y,s,sz,fn,c):d.text((x*Q,y*Q),s,font=ImageFont.truetype(fn,int(sz*Q)),fill=c,anchor='mm')
T(798,580,'Aapka Naam',86,SI,(74,52,24));T(798,690,'FOR SUCCESSFULLY COMPLETING THE',33,SR,(92,68,38));T(798,737,'DECODE SPARK AI COURSE',44,SB,(92,68,38));T(1160,927,'SIGNATURE',26,SR,(110,86,56))
lg=Image.open('web/img/logo.png').convert('RGBA');lg=lg.crop(lg.getchannel('A').getbbox());lw=int(176*Q);lg=lg.resize((lw,int(lg.height*lw/lg.width)),3);print(lg.size);R.paste(lg,(int(798*Q-lw/2),int(112*Q)),lg)
R.crop((6,6,fw-10,fh-12)).save('w8/cert.jpg',quality=95)
cv2.imwrite('w8/desk.jpg',cv2.GaussianBlur(cv2.resize(im,None,fx=1.3,fy=1.3,interpolation=cv2.INTER_CUBIC),(0,0),13))
