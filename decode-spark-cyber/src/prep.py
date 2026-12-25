import cv2,numpy as np
from PIL import Image,ImageFilter
U='/root/.claude/uploads/eb54e464-b9c8-5ea2-8d62-036db2d04f2b/'
# logo pieces, x2 not needed (956 wide source)
L=np.array(Image.open(U+'3026ec38-image.png')).astype('i4');H,W=L.shape[:2];Y,X=np.mgrid[:H,:W]
op=L[...,3]>0;org=(L[...,0]>L[...,2]+40)
star=op&org&(X>690)&(Y<550);arc=op&~org&(X>=275)&(Y<560)&~((X>735)&(Y>=548))
# antialiased fringe near star
k=cv2.dilate(star.astype('u1'),np.ones((5,5)))>0;star|=op&k&(Y<550)&~arc
rest=op&~star&~arc
box=(60,350,926,955)
for n,m in(('star',star),('arc',arc),('word',rest)):
    o=L.copy();o[~m]=0;Image.fromarray(o.astype('u1')).crop(box).save(f'web/i/l_{n}.png')
b=np.argwhere(star);print('star',b.min(0),b.max(0))
s=L.copy();s[~star]=0;Image.fromarray(s.astype('u1')).crop((706,357,897,552)).save('web/i/star.png')
# collage cut-outs: greyscale, sticker outline
for n,(x0,y0,x1,y1) in {'w1':(640,30,1376,768),'m2':(560,10,1200,630),'m3':(240,40,800,545),'w2':(60,0,800,563)}.items():
    im=cv2.imread(f'web/{n}_cut.png',-1)[y0:y1,x0:x1];im=cv2.resize(im,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC)
    a=im[...,3].astype('f4')/255;a=np.clip((a-.45)/.25,0,1)
    n_,lab,st,_=cv2.connectedComponentsWithStats((a>.5).astype('u1'));big=1+st[1:,4].argmax();a*=cv2.dilate((lab==big).astype('u1'),np.ones((3,3)))
    p=26;a=cv2.copyMakeBorder(a,p,0,p,p,cv2.BORDER_CONSTANT);g=cv2.copyMakeBorder(im[...,:3],p,0,p,p,cv2.BORDER_REPLICATE)
    g=cv2.cvtColor(g,cv2.COLOR_BGR2GRAY);g=cv2.createCLAHE(1.6,(6,6)).apply(g).astype('f4');g=np.clip(g*1.18+10,0,255)
    out=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)));out=np.clip((cv2.GaussianBlur(out,(0,0),4)-.45)*6,0,1)
    c=(g*a+250*(1-a))[...,None].repeat(3,2);Image.fromarray(np.dstack([c,out*255]).astype('u1')).save(f'web/i/{n}.png')
rng=np.random.default_rng(4)
def noise(h,w,s): return cv2.GaussianBlur(rng.standard_normal((h,w)).astype('f4'),(0,0),s)
def paper(w,h,col,name,edge=9,rough=1.0):
    p=30;WW,HH=w+2*p,h+2*p;n1=noise(HH,WW,7);n1/=n1.std();n2=noise(HH,WW,1.6);n2/=n2.std()
    y,x=np.mgrid[:HH,:WW];d=np.minimum.reduce([x-p,WW-p-x,y-p,HH-p-y]).astype('f4');q=d+(n1*4+n2*1.3)*rough
    a=np.clip(q,0,1);core=np.clip((q-edge-n1*2)/2,0,1)[...,None]
    f=noise(HH,WW,.8);f/=f.std();g=noise(HH,WW,30);g/=g.std();tex=(f*2.2+g*2.4)[...,None]
    c=np.array(col,'f4')*core+np.array([248,247,243],'f4')*(1-core)+tex
    Image.fromarray(np.dstack([np.clip(c,0,255),a*255]).astype('u1')).save(f'web/i/{name}.png')
NAVY=(6,24,84);OR=(255,111,4);BL=(37,104,214);WH=(250,249,245)
paper(900,190,NAVY,'sn1');paper(760,190,NAVY,'sn2');paper(700,190,OR,'so1');paper(920,170,NAVY,'sn3');paper(860,170,OR,'so2');paper(820,860,BL,'pb');paper(760,900,WH,'pw',2);paper(700,700,OR,'po');paper(980,230,OR,'so3')
for i,c in enumerate([OR,(236,92,0),(255,134,40),(246,103,10)]):paper(230,96,c,f'br{i}',4,.6)
b=np.full((1920,1080,3),(243,243,240),'f4');f=noise(1920,1080,.9);f/=f.std();g=noise(1920,1080,60);g/=g.std();cr=noise(1920,1080,14);cr/=cr.std()
b+=(f*2.6+g*3.2+np.clip(cr-1.2,0,1)*-5)[...,None];Image.fromarray(np.clip(b,0,255).astype('u1')).save('web/i/paper.jpg',quality=94)
Image.open(U+'de0c413d-image.jpg').save('web/i/shield.jpg',quality=95)
