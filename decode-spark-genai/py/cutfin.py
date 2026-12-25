import cv2,numpy as np,sys
def go(out,n,src,x_off,x_crop,H,gain,ol):
    i=cv2.imread(f'www/img/{src}.png').astype('f4');a=cv2.imread(f'www/img/{n}_m.png',0)[:,x_off:].astype('f4')/255
    a=cv2.resize(a,(i.shape[1],i.shape[0]),interpolation=cv2.INTER_CUBIC);i,a=i[:,x_crop*4:],a[:,x_crop*4:]
    a=np.clip((a-.45)*3.2,0,1);nn,l,s,_=cv2.connectedComponentsWithStats((a>.3).astype('u1'));k=1+s[1:,4].argmax();a*=cv2.dilate((l==k).astype('u1'),np.ones((9,9)))
    k=H/i.shape[0];i=cv2.resize(i,None,fx=k,fy=k,interpolation=3);a=cv2.resize(a,None,fx=k,fy=k,interpolation=3)
    P=ol*2;i=cv2.copyMakeBorder(i,P,0,P,P,1);a=cv2.copyMakeBorder(a,P,0,P,P,0);i=np.clip(i*gain,0,255)
    if ol:
        w=cv2.dilate((a>.5).astype('f4'),cv2.getStructuringElement(2,(2*ol+1,)*2));w=cv2.GaussianBlur(w,(0,0),1.6)
        i=i*a[...,None]+252*(1-a[...,None]);a=np.maximum(a,w)
    ys,xs=np.where(a>.1);r=np.dstack([i,a*255]).clip(0,255).astype('u1')[ys.min():,xs.min():xs.max()+1];cv2.imwrite(f'www/img/{out}',r);print(out,r.shape)
for a in sys.argv[1:]:eval(a)
