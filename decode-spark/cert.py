# Certificate scene: removes the template's dummy text, then places the supplied logo (uniform scale + rotation only, never stretched)
import cv2,numpy as np,subprocess,sys
im=cv2.imread('img/certsrc.jpg');h,w=im.shape[:2];g=cv2.cvtColor(im,6).astype('f4')
R=np.zeros((h,w),'u1')
cv2.fillPoly(R,[np.array([[470,424],[610,448],[960,528],[962,566],[800,548],[560,500],[470,456]])],255)      # lorem ipsum lines
cv2.fillPoly(R,[np.array([[772,602],[900,628],[900,652],[772,626]])],255)                                       # misspelt signature label
cv2.fillPoly(R,[np.array([[738,580],[952,632],[952,648],[738,598]])],255)  # signature rule, it would run through the logo
loc=cv2.GaussianBlur(g,(0,0),14);M=((g<loc-2)&(R>0)).astype('u1')*255;M=cv2.dilate(M,np.ones((5,5)))
rule=np.zeros_like(R);cv2.line(rule,(522,427),(962,520),255,3);M[rule>0]=0
o=cv2.inpaint(im,M,5,cv2.INPAINT_TELEA);b=cv2.GaussianBlur(o,(0,0),3);k=cv2.GaussianBlur(cv2.dilate(M,np.ones((3,3))),(0,0),1.2)[...,None]/255.;k[rule>0]=0
o=(o*(1-k)+b*k).astype('u1');cv2.imwrite('img/cert.png',o)
subprocess.run(['/opt/cb/bin/python','../sr.py','img','cert'],check=True)
c=cv2.imread('img/cert_4k.png').astype('f4');L=cv2.imread('../logo-original.png',-1)[363:943,72:914].astype('f4')
A=L[...,3:]/255;P=np.dstack([L[...,:3]*A,A]);wd=215*4;s=wd/L.shape[1];t=np.deg2rad(12.3);cx,cy=838*4,568*4
co,si=np.cos(t)*s,np.sin(t)*s;H,W=L.shape[:2];T=np.array([[co,-si,cx-co*W/2+si*H/2],[si,co,cy-si*W/2-co*H/2]])
Q=cv2.warpAffine(P,T,(c.shape[1],c.shape[0]),flags=cv2.INTER_AREA if s<.5 else cv2.INTER_CUBIC);a=np.clip(Q[...,3:],0,1)
cv2.imwrite('img/cert_4k.png',np.clip(c*(1-a)+Q[...,:3],0,255).astype('u1'))
