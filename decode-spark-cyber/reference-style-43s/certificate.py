import cv2,numpy as np
o=cv2.imread('v11/o.jpg').astype('f4');M=np.load('v11/M.npy');W,H=1500,1060
f=cv2.warpPerspective(o,M,(W,H),flags=cv2.INTER_CUBIC);yy,xx=np.mgrid[0:H,0:W].astype('f4');mk=np.zeros((H,W),'f4')
rng=np.random.default_rng(1)
for x0,y0,x1,y1 in[(315,612,1185,716),(985,852,1185,888)]:      # placeholder text areas
    X0,Y0,X1,Y1=x0-30,y0-10,x1+30,y1+14;s=(slice(Y0,Y1),slice(X0,X1));ring=np.ones((Y1-Y0,X1-X0),bool);ring[y0-Y0:y1-Y0,x0-X0:x1-X0]=0
    u=(xx[s]-xx[s].mean())/200;v=(yy[s]-yy[s].mean())/50;A=np.stack([np.ones_like(u),u,v,u*v,u*u],-1)
    for c in range(3):
        k=np.linalg.lstsq(A[ring],f[s][...,c][ring],rcond=None)[0];f[s][...,c]=np.where(ring,f[s][...,c],A@k)
    f[y0:y1,x0:x1]+=cv2.GaussianBlur(rng.normal(0,5,(y1-y0,x1-x0)).astype('f4'),(0,0),1.2)[...,None]
    mk[y0:y1,x0:x1]=1
mk=cv2.GaussianBlur(mk,(0,0),3);S=2;D=np.diag([S,S,1.]);Mi=D@np.linalg.inv(M);sz=(1540*S,860*S)
big=cv2.resize(o,sz,interpolation=cv2.INTER_LANCZOS4);g=cv2.GaussianBlur(big,(0,0),2);big=np.clip(big+.6*(big-g),0,255)
fw=cv2.warpPerspective(f,Mi,sz,flags=cv2.INTER_CUBIC);mw=cv2.warpPerspective(mk,Mi,sz)[...,None];big=big*(1-mw)+fw*mw
t=cv2.imread('v11/t.png',-1).astype('f4');t[...,:3]*=t[...,3:]/255
tw=cv2.warpPerspective(t,Mi@np.diag([.5,.5,1.]),sz,flags=cv2.INTER_AREA);tw=cv2.GaussianBlur(tw,(0,0),.9);a=tw[...,3:]/255
light=np.clip(cv2.GaussianBlur(big,(0,0),25)/np.float32([190,215,235]),0,1.1)     # take on the desk light
big=big*(1-a*.95)+tw[...,:3]*light*.95
cv2.imwrite('v11/cert.jpg',np.clip(big,0,255).astype('u1'),[1,94])
