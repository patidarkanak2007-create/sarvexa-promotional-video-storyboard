# Moving certificate shots from work/cert_src.jpg (customer's photo) with the Decode Spark text on the paper.
# python certgold.py plate | <reel|wide> <f0> <f1>
import cv2,numpy as np,sys,os
Q=np.float32([[547,207],[1296,349],[1045,789],[153,549]]);cv2.setNumThreads(1)
FW,FH=3840,2716;FQ=np.float32([[0,0],[FW,0],[FW,FH],[0,FH]])
def plate():
    i=cv2.imread('work/cert_src.jpg');fl=cv2.warpPerspective(i,cv2.getPerspectiveTransform(Q,FQ),(FW,FH),flags=2).astype('f4');s=FW/2000
    # clean paper: quadratic fit of the empty paper, plus fine grain
    y,x=np.mgrid[0:FH:8,0:FW:8].astype('f4');X,Y=x/FW,y/FH;sm=cv2.GaussianBlur(fl,(0,0),6)[::8,::8]
    ok=(X>.10)&(X<.89)&(Y>.13)&(Y<.865)&((X<.15)|(X>.84)|(Y<.21)|((Y>.44)&(Y<.55)&((X<.38)|(X>.62)))|((Y>.68)&(Y<.77)&((X<.40)|(X>.60))))
    B=lambda X,Y:np.stack([X*0+1,X,Y,X*Y,X*X,Y*Y],-1)
    co=np.linalg.lstsq(B(X[ok],Y[ok]),sm[ok],rcond=None)[0];paper=cv2.resize((B(X,Y)@co).astype('f4'),(FW,FH),interpolation=cv2.INTER_CUBIC)
    g=np.random.default_rng(1).normal(0,1,(FH//2,FW//2)).astype('f4');paper+=cv2.resize(cv2.GaussianBlur(g,(0,0),1.2),(FW,FH))[...,None]*3.5
    m=np.zeros((FH,FW),'f4');cv2.rectangle(m,(int(.147*FW),int(.13*FH)),(int(.853*FW),int(.868*FH)),1,-1);m=cv2.GaussianBlur(m,(0,0),14)[...,None]
    fl=fl*(1-m)+paper*m
    t=cv2.imread('work/certtext.png',-1);t=cv2.resize(t,(FW,FH)).astype('f4');a=t[...,3:]/255;lum=(paper/np.float32([190,216,232])).clip(.6,1.15)
    # ink sits in the light of the scene, with a thin embossed edge
    e=cv2.GaussianBlur(a,(0,0),1.5);em=np.roll(e,(2,2),(0,1))-np.roll(e,(-2,-2),(0,1));fl=fl*(1-a)+t[...,:3]*lum*a;fl+=em[...,None]*-16 if em.ndim==2 else em*-16
    hsv=cv2.cvtColor(t[...,:3].astype('uint8'),40);gold=((hsv[...,0]>12)&(hsv[...,0]<32)&(hsv[...,1]>80)&(hsv[...,2]>110)).astype('f4')*a[...,0];gold[:int(.215*FH),int(.4*FW):int(.6*FW)]=0
    bh=cv2.cvtColor(cv2.warpPerspective(i,cv2.getPerspectiveTransform(Q,FQ),(FW,FH)),40)[...,1].astype('f4');bg=np.clip((bh-85)/60,0,1)*(1-m[...,0])
    cv2.imwrite('work/cert_flat.png',fl.clip(0,255).astype('uint8'));cv2.imwrite('work/cert_gold.png',(np.clip(gold+bg,0,1)*255).astype('uint8'))
    b=cv2.resize(i,None,fx=2.5,fy=2.5,interpolation=cv2.INTER_LANCZOS4);b=cv2.addWeighted(b,1.35,cv2.GaussianBlur(b,(0,0),2.5),-.35,0);
    # the photo fades into dark navy past its edges instead of repeating
    h,w=b.shape[:2];P=1400;r=cv2.copyMakeBorder(b,P,P,P,P,cv2.BORDER_REPLICATE);sm=cv2.resize(cv2.GaussianBlur(cv2.resize(r,None,fx=.05,fy=.05,interpolation=3),(0,0),14),(r.shape[1],r.shape[0]),interpolation=cv2.INTER_CUBIC).astype('f4')
    yy=np.arange(h+2*P)-P;xx=np.arange(w+2*P)-P;dy=np.minimum(yy,h-1-yy)[:,None];dx=np.minimum(xx,w-1-xx)[None];dd=np.minimum(dx,dy).astype('f4')
    m=np.clip(dd/230,0,1);m=(m*m*(3-2*m))[...,None];far=np.clip(-dd/900,0,1)[...,None]*.6+.4;nav=sm*(1-far)*.55+np.float32([44,20,8])*far
    cv2.imwrite('work/cert_desk.png',(r*m+nav*(1-m)).clip(0,255).astype('uint8'))
E_=lambda x:1-(1-min(1,max(0,x)))**3
def main(kind,f0,f1):
    desk=cv2.imread('work/cert_desk.png');fl=cv2.imread('work/cert_flat.png');gold=cv2.imread('work/cert_gold.png',0);o=f'work/cg/{kind}';os.makedirs(o,exist_ok=True)
    W,H=(2160,1920) if kind=='reel' else (3840,2160);n=120
    if kind=='reel': A=np.float32([[250,170],[900,250],[850,720],[70,610]])*2;Z=np.float32([[165,120],[985,190],[930,790],[45,690]])*2
    else: A=np.float32([[1000,520],[2500,800],[2050,1620],[250,1180]]);Z=np.float32([[760,370],[2560,650],[2080,1800],[120,1330]])
    if kind=='wide': A,Z=[v*np.float32([.91,.95])+np.float32([-10,40]) for v in(A,Z)]
    xx=np.linspace(0,1,FW,dtype='f4')[None];yy=np.linspace(0,1,FH,dtype='f4')[:,None];d=xx+.35*yy
    for f in range(f0,f1):
        k=E_(f/75)*.88+.12*f/n;q=A*(1-k)+Z*k;s=-.2+1.75*((f-14)/62)
        G=(gold/255.*np.exp(-((d-s)/.10)**2)).astype('f4')[...,None];p=cv2.convertScaleAbs(fl)
        p=np.clip(p+G*np.float32([90,165,190]),0,255).astype('uint8')
        im=cv2.warpPerspective(desk,cv2.getPerspectiveTransform(Q*2.5+1400,q.astype('f4')),(W,H),flags=2,borderMode=cv2.BORDER_REFLECT)
        c=cv2.getPerspectiveTransform(FQ,q.astype('f4'));w=cv2.warpPerspective(p,c,(W,H),flags=cv2.INTER_AREA if 0 else 1);mk=np.full((FH,FW),255,'uint8');mk[:14]=0;mk[-14:]=0;mk[:,:14]=0;mk[:,-14:]=0
        mk=cv2.GaussianBlur(cv2.warpPerspective(mk,c,(W,H)),(0,0),2)[...,None]/255.;cv2.imwrite(f'{o}/{f:03d}.jpg',(im*(1-mk)+w*mk).astype('uint8'),[1,94])
if __name__=='__main__': plate() if sys.argv[1]=='plate' else main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
