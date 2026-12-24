import cv2,numpy as np,sys,json,math,subprocess,os
from PIL import Image,ImageDraw,ImageFont
from tl import *
W,HH=1080,1920; F=np.float32; cv2.setNumThreads(1)
def rd(p): i=cv2.imread(p,-1).astype(F)/255; i=i[...,[2,1,0,3]]; i[...,:3]*=i[...,3:]; return i
def over(dst,src,x=0,y=0,op=1):
    h,w=src.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(dst.shape[1],x+w),min(dst.shape[0],y+h)
    if x1<=x0 or y1<=y0: return
    s=src[y0-y:y1-y,x0-x:x1-x]*op; d=dst[y0:y1,x0:x1]; d*=1-s[...,3:]; d+=s[...,:3]
santa=rd('santa.png'); sl=rd('sleigh.png'); logo=rd('/root/.claude/uploads/71e85c46-7121-5649-b41b-b99cd5a93f39/d51e42aa-image.png')
rope=santa[196:228,900:1540].copy(); rope=santa[196:228,860:1500].copy(); _q=np.linspace(0,1,40)[None,:,None].astype(F); rope[:,-40:]=rope[:,-40:]*(1-_q)+santa[196:228,820:860]*_q; santa[196:228,1500:]=0; santa[190:236,716:]=0
# grade cutouts a little toward the warm sunset light
def warm(i): i[...,:3]*=np.array([1.05,1.0,.95],F); return i
warm(santa)
# ---- PIXELRISE wordmark painted on the sleigh side (exact logo lettering, brightened white)
wm=logo[272:420,576:1852].copy(); a=wm[...,3:]; col=np.where((wm[...,2:3]-wm[...,:1])>.25*a,wm[...,:3],a*np.array([1,.98,.93],F)); wm=np.concatenate([col,a],-1)
ww=800; wm=cv2.resize(wm,(ww,round(ww*wm.shape[0]/wm.shape[1])),interpolation=cv2.INTER_AREA)
wm[...,:3]=np.where((wm[...,2:3]-wm[...,:1])>.15*wm[...,3:],np.minimum(wm[...,3:],wm[...,:3]*1.1+.10*wm[...,3:]*np.array([0,1,.3],F)),wm[...,:3])
wx,wy=790-ww//2,1292-772-wm.shape[0]//2
sh=np.zeros(sl.shape,F); over4=lambda d,s,x,y,o=1:(d.__setitem__((slice(y,y+s.shape[0]),slice(x,x+s.shape[1])),d[y:y+s.shape[0],x:x+s.shape[1]]*(1-s[...,3:]*o)+s*o))
blk=np.zeros_like(wm); blk[...,3]=wm[...,3]; over4(sh,blk,wx+3,wy+4); sh=cv2.GaussianBlur(sh,(0,0),3); sl[:]=sl*(1-sh[...,3:]*.6)+np.concatenate([np.zeros_like(sh[...,:3]),sh[...,3:]*.6*sl[...,3:]],-1)
lit=wm.copy(); lit[...,:3]*=np.linspace(1.0,.84,wm.shape[0])[:,None,None]; over4(sl,lit,wx,wy)
warm(sl)
Hs,Ws=santa.shape[:2]; Hl,Wl=sl.shape[:2]
# bulbs mask for twinkle
lum=sl[...,:3].min(-1); yy,xx=np.mgrid[0:Hl,0:Wl].astype(F)
gar=(xx>150)&(yy>240)&(yy<460); bm=((sl[...,0]>.85)&(sl[...,1]>.55)&(sl[...,2]<.75)&gar).astype(F); 
top_=np.interp(xx[0],[160,400,850,1250,1500],[270,370,415,360,270]); bm*=((yy>top_-15)&(yy<top_+60)); bmg=[cv2.GaussianBlur(bm*(((xx//23)%3)==k),(0,0),7) for k in range(3)]
def santa_at(t):
    e=effort(t); wob=math.sin(t*41)*1.6*e
    v=np.clip((746-np.mgrid[0:Hs+40,0:Ws+160][0].astype(F)+40)/746,0,1); Y,X=np.mgrid[0:Hs+40,0:Ws+160].astype(F); X-=160; Y-=40
    k=v**1.55; head=np.exp(-((X-350)**2+(Y-90)**2)/(2*120**2))
    dx=-(92*e)*k+wob*k*2+math.sin(t*2.2)*4*k; dy=(30*e)*k**.9-(12*e)*head+math.sin(t*2.2+1)*2*k
    pom=np.exp(-((X-215)**2+(Y-140)**2)/(2*45**2)); dx+=pom*math.sin(t*7)*9; dy+=pom*math.cos(t*6)*6
    im=cv2.remap(santa,(X-dx).astype(F),(Y-dy).astype(F),cv2.INTER_CUBIC,borderValue=0)
    s=SS; o=cv2.resize(np.clip(im,0,1),None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    kh=((746-211)/746)**1.55; hx=(716-92*e*kh+wob*kh*2+math.sin(t*2.2)*4*kh)*s+SANTAX; hy=BASEY+(211-746+30*e*((746-211)/746)**1.4+math.sin(t*2.2+1)*2*kh)*s
    return o,round(SANTAX-160*s),round(BASEY-(746+40)*s),hx,hy
def sleigh_at(t):
    e=effort(t); above=np.clip((top_[None]-yy)/230,0,1)
    ph=np.interp(xx,[380,560,755,1010,1175,1365],[0,1.7,3.1,4.4,5.6,7.0]); sw=np.sin(t*3.1+ph)
    dx=above*(sw*7+5*e); dy=above*(np.sin(t*4.3+ph*1.9)*4)
    h=np.exp(-((xx-918)/55)**2-((yy-125)/62)**2); dx+=h*math.sin(t*8)*13
    im=cv2.remap(sl,(xx-dx).astype(F),(yy-dy).astype(F),cv2.INTER_CUBIC,borderValue=0)
    g=sum(b*(.5+.5*math.sin(t*5+k*2.1)) for k,b in enumerate(bmg)); im[...,:3]+=g[...,None]*np.array([1.9,1.25,.5],F)*np.clip(im[...,3:]+.5,0,1)
    return cv2.resize(np.clip(im,0,1),None,fx=LS,fy=LS,interpolation=cv2.INTER_AREA)
def draw_rope(fr,x0,y0,x1,y1):
    n=rope.shape[1]; xs=np.arange(max(0,int(x0)),min(W,int(x1)+1))
    if len(xs)==0: return
    u=(xs-x0)/(x1-x0); yc=y0+(y1-y0)*u+10*np.sin(np.pi*u); s=SS*(1-.05*u); band=np.arange(int(yc.min())-20,int(yc.max())+21)
    mx=np.repeat((((xs-x0)/SS)%n)[None],len(band),0).astype(F); my=((band[:,None]-yc[None])/s+15.5).astype(F)
    r=cv2.remap(rope,mx,my,cv2.INTER_LINEAR,borderValue=0); over(fr,r,int(xs[0]),int(band[0]))
# ---- sky
gy=np.linspace(0,1,1300)[:,None]; stops=[0,.35,.62,.80,1]; cols=np.array([(22,34,86),(58,72,142),(146,122,170),(240,178,150),(255,214,176)],F)/255
SKY=np.stack([np.interp(gy[:,0],stops,cols[:,i]) for i in range(3)],-1)[:,None].repeat(W,1).astype(F)
r=np.random.default_rng(7); cl=np.zeros((1300,W+800),F)
for o in range(5): cl+=cv2.resize(r.random((4*2**o,3*2**o)).astype(F),(W+800,1300),interpolation=cv2.INTER_CUBIC)/2**o
cl=(cl-cl.mean())/cl.std(); 
ry,rx=np.mgrid[0:HH:4,0:W:4].astype(F); ang=np.arctan2(ry+260,rx+260); dist=np.hypot(ry+260,rx+260)
def rays(t):
    q=sum(np.maximum(0,np.sin(ang*f+p+t*s))**3*a for f,p,s,a in((17,.4,.10,.5),(29,2,-.13,.35),(43,1,.17,.25))); q*=np.exp(-dist/1050)
    return cv2.resize(q.astype(F),(W,HH),interpolation=cv2.INTER_LINEAR)
P=r.random((420,6)).astype(F)
def snow(fr,t,cam,dark=False):
    lay=np.zeros((HH,W),F)
    for i,(a,b,c,d,e,g) in enumerate(P):
        z=.25+c**6*2.4 if i>=24 else 1.7+c*2; sp=70+130*z
        x=(a*W*1.4+math.sin(t*(.6+d)+e*6)*22*z-cam*(.25+.55*min(z,2))-t*26*z)%(W*1.4)-W*.2; y=(b*HH*1.2+t*sp)%(HH*1.2)-HH*.1; R=1.5+2.5*z if i>=24 else 7+9*c
        cv2.circle(lay,(int(x*8),int(y*8)),int(R*8),float((.35+.5*g)*(1 if i>=24 else .42)),-1,cv2.LINE_AA,3)
        
    big=cv2.GaussianBlur(lay,(0,0),1.6); v=(camx(t+1/60)-camx(t-1/60))*.5
    if v>4: big=cv2.blur(big,(int(v)|1,1))
    fr+= (1-fr)*np.clip(big,0,1)[...,None]*np.array([.95,.97,1],F)*(.75 if dark else .85)
def fnt(w,s): return ImageFont.truetype(f'package/files/montserrat-latin-{w}-normal.woff',s)
def txt(s,w,size,col,grad=None,sp=0):
    f=fnt(w,size); wd=int(sum(f.getlength(c)+sp for c in s) if sp else f.getlength(s))+40; im=Image.new('L',(wd,int(size*1.6))); d=ImageDraw.Draw(im)
    if sp:
        x=20
        for c in s: d.text((x,size*.1),c,font=f,fill=255); x+=f.getlength(c)+sp
    else: d.text((20,size*.1),s,font=f,fill=255)
    a=np.asarray(im).astype(F)[...,None]/255; c=np.array(col,F)/255
    if grad: g=np.linspace(0,1,a.shape[0])[:,None,None]; c=c*(1-g)+np.array(grad,F)/255*g
    return np.concatenate([np.broadcast_to(c,a.shape[:2]+(3,))*a,a],-1).astype(F)
def shadow(i,s,op): p=cv2.copyMakeBorder(i,40,40,40,40,cv2.BORDER_CONSTANT,value=0); q=np.zeros_like(p); q[...,3]=np.clip(cv2.GaussianBlur(p[...,3],(0,0),s)*op,0,1); return q
WD=[[('This',600),('Christmas,',600)],[('give',600),('your',600),('brand',600),('a',600)],[('RISE!',900)]]
SZ=[82,82,178]; TY=[230,330,425]; TX=[]; k=0
for li,ln in enumerate(WD):
    ims=[txt(s,w,SZ[li],(255,255,255),None) if li<2 else txt(s,w,SZ[li],(110,232,255),(0,150,255)) for s,w in ln]; gap=-14; tot=sum(i.shape[1] for i in ims)+gap*(len(ims)-1); x=(W-tot)//2
    for i in ims: TX.append((i,shadow(i,9,.55),x,TY[li],4.15+k*.13+(.12 if li==2 else 0),li)); x+=i.shape[1]+gap; k+=1
def eo(u): u=max(0,min(1,u)); return 1-(1-u)**3
def scale(i,s): return cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_LINEAR if s>1 else cv2.INTER_AREA)
def cen(fr,i,cx,cy,s=1,op=1):
    if s!=1: i=scale(i,s)
    over(fr,i,round(cx-i.shape[1]/2),round(cy-i.shape[0]/2),op)
VIG=1-.30*np.clip((np.hypot((np.mgrid[0:HH,0:W][1]-540)/760,(np.mgrid[0:HH,0:W][0]-960)/1300))-.45,0,1)[...,None]; VIG=VIG.astype(F)
G={}
def ground(t):
    f=min(120,max(60,round(t*30)))
    def ld(n): 
        g=rd(f'g/{n}.png'); return cv2.resize(g,(W,GH),interpolation=cv2.INTER_CUBIC) if g.shape[1]!=W else g
    if f==120:
        if 'n' not in G: G['n']=ld('0120n'); G['r']=np.clip(ld('0120')[...,:3]/np.maximum(G['n'][...,:3],.02),0,1.15)
        dx=sleighx(t)-sleighx(4.0); s=cv2.warpAffine(G['r'],np.array([[1,0,dx],[0,1,0]],F),(W,GH),borderMode=cv2.BORDER_REPLICATE); g=G['n'].copy(); g[...,:3]*=s; return g
    if f not in G: G[f]=ld(f'{f:04d}'); 
    if len(G)>4: [G.pop(q) for q in list(G) if q not in('n','r',f,60)]
    return G[f]
PK=np.random.default_rng(5).random((160,6))
def kick(fr,t,x,w,y,n):
    if x<-250 or x>W+250: return
    n=n*4; l=np.zeros((260,W),F); yb=y-220
    for i in range(n):
        a,b,c,d,e,g=PK[i%len(PK)]
        for a0 in TUG:
            u=(t-a0-.05-a*.45)/(.45+.4*b)
            if 0<u<1:
                X=x+c*w-(30+90*d)*u; Y=y-(60+150*e)*u+190*u*u; cv2.circle(l,(int(X*8),int((Y-yb)*8)),int((.8+2.4*g**2)*8),float((1-u)**.8*(.45+.5*d)),-1,cv2.LINE_AA,3)
    l=np.clip(cv2.GaussianBlur(l,(0,0),1.1)+cv2.GaussianBlur(l,(0,0),9)*.8,0,1)[...,None]; z=fr[yb:yb+260]; z+=(np.array([.97,.95,.98],F)-z)*l*.9
def world(t):
    c=camx(t); fr=np.zeros((HH,W,3),F); fr[:1300]=SKY; fr[1300:]=SKY[-1]
    x=int(c*.05); fr[:1300]+=np.clip(cl[:,x:x+W],0,2)[...,None]*np.array([.075,.05,.045],F)*np.linspace(.6,1.2,1300)[:,None,None]
    g=ground(t).copy(); g[...,:3]=np.clip(g[...,:3]*np.array([1.24,1.22,1.20],F),0,1); g*=np.clip((np.arange(GH)-4)/150.,0,1).astype(F)[:,None,None]**1.3; over(fr,g,0,HH-GH)
    hz=np.exp(-((np.arange(HH)-985)/75.)**2).astype(F)[:,None,None]; fr+=(1-fr)*hz*np.array([.60,.42,.30],F)*.8   # horizon haze
    o,ox,oy,hx,hy=santa_at(t); sx=sleighx(t)
    ax=sx+66*LS; ay=BASEY-(1482-1075)*LS
    if ox-c+o.shape[1]>0: over(fr,o,round(ox-c),oy)
    if sx-c<W:
        s=sleigh_at(t); jig=math.sin(t*13)*1.0*effort(t); X,Y=sx-c,BASEY-(1482-772)*LS+jig; xi,yi=math.floor(X),math.floor(Y); s=cv2.warpAffine(s,np.array([[1,0,X-xi],[0,1,Y-yi]],F),(s.shape[1]+1,s.shape[0]+1),flags=cv2.INTER_LINEAR); over(fr,s,xi,yi)
    draw_rope(fr,hx-c-2,hy,ax-c,ay)
    # snow banked over soles / runners
    def bank(x0,x1,amp,seed):
        a0,a1=max(0,int(x0)),min(W,int(x1))
        if a1<=a0: return
        xs=np.arange(a0,a1); q=xs-x0; hgt=amp*(.65+.3*np.sin(q*.031+seed)+.16*np.sin(q*.083+seed*2)+.07*np.sin(q*.19))*np.clip(np.minimum(q,x1-x0-q)/40,0,1); Y=np.arange(BASEY-30,BASEY+16)[:,None]
        a=np.clip((Y-(BASEY-hgt[None]))/7,0,1)**1.5*np.clip((BASEY+12-Y)/12,0,1)*np.clip(np.minimum(q,x1-x0-q)/30,0,1)[None]
        col=cv2.GaussianBlur(fr[BASEY+14:BASEY+22,a0:a1].mean(0,keepdims=True),(61,1),0)*1.04; al=(a*.96)[...,None].astype(F); fr[BASEY-30:BASEY+16,a0:a1]=fr[BASEY-30:BASEY+16,a0:a1]*(1-al)+col*al
    bank(SANTAX+190*SS-c,SANTAX+290*SS-c,10,1); bank(SANTAX+775*SS-c,SANTAX+960*SS-c,11,2); bank(sx+60*LS-c,sx+1480*LS-c,9,3)
    if c<1200: kick(fr,t,SANTAX+770*SS-c,90,BASEY-4,26); kick(fr,t,SANTAX+200*SS-c,50,BASEY-4,16)
    if t>2.9: kick(fr,t,sx+50*LS-c,120,BASEY-4,30)
    v=(camx(t+1/60)-camx(t-1/60))*.45
    if v>2: fr=cv2.blur(fr,(int(v)|1,1))
    return fr
def grade(fr): fr=np.clip(fr,0,1); fr=fr*VIG; return fr+(fr*fr*(3-2*fr)-fr)*.35
# ---- end card
yy2=np.mgrid[0:HH,0:W].astype(F); D=np.hypot((yy2[1]-540)/900,(yy2[0]-880)/1000); END=(np.array([5,10,30],F)/255+np.exp(-(D*1.9)**2)[...,None]*np.array([6,44,122],F)/255).astype(F)
L_=logo[215:520,196:1860]; L_=np.clip(L_,0,1); lg=cv2.resize(L_,(930,round(930*L_.shape[0]/L_.shape[1])),interpolation=cv2.INTER_AREA)
GL=cv2.GaussianBlur(cv2.copyMakeBorder(lg,150,150,150,150,cv2.BORDER_CONSTANT,value=0),(0,0),32); GL[...,3]=0; GL[...,:3]*=np.array([.35,.75,1.2],F)
MC=txt('MERRY CHRISTMAS',600,44,(255,255,255),sp=13); TG=[txt('We help brands',500,50,(214,226,250)),txt('RISE.',800,50,(80,215,255),(0,150,255))]
def endcard(t):
    fr=END.copy(); u=t-8.0; s=1.0+.10*(1-eo(u/.6))+.012*u; b=max(0,min(1,u/.3)); cy=860
    g=scale(GL,s*1.0); x,y=round(540-g.shape[1]/2),round(cy-g.shape[0]/2); xa,xb=max(0,-x),min(g.shape[1],W-x); fr[y:y+g.shape[0],x+xa:x+xb]+=g[:,xa:xb,:3]*(.8+.9*math.exp(-u*3)+.12*math.sin(u*3))*b
    cen(fr,lg,540,cy,s,b)
    q=eo((u-.45)/.5); w=TG[0].shape[1]+TG[1].shape[1]-26; x=(W-w)//2; Y=round(1062+24*(1-q)); over(fr,TG[0],x,Y,q); over(fr,TG[1],x+TG[0].shape[1]-26,Y,q)
    q=eo((u-.8)/.5); cen(fr,MC,540,1210+18*(1-q),1,q); return fr
RN=np.random.default_rng(9).random((20,12)); BL=90
def frame(t):
    if t<8.25:
        fr=world(t); ry_=rays(t)[...,None]; fr+=(1-np.clip(fr,0,1))*ry_*np.array([1,.78,.52],F)*.42
        snow(fr,t,camx(t)); z=1+.035*ss(4.0,8.0,t)
        if z>1: fr=cv2.warpAffine(fr,np.array([[z,0,540*(1-z)],[0,z,1150*(1-z)]],F),(W,HH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        fr=grade(fr)
        for i,s,x,y,t0,li in TX:
            u=(t-t0)/.42
            if u>0:
                q=eo(u); k=(1.5-.5*q if li==2 else .9+.1*q); cx,cyy=x+i.shape[1]/2,y+i.shape[0]/2+30*(1-q)*(li<2)
                cen(fr,s,cx,cyy+5,k,q); cen(fr,i,cx,cyy,k,q)
    if t>=7.72:
        e=endcard(max(8.0,t)) if t>=8 else END.copy(); snow(e,t,0,True)
        if t>=8.25: fr=e
        else:                                   # pixel wipe rising from the bottom (brand squares)
            for j in range(22):
                for i in range(12):
                    st=7.72+(21-j)/21*.26+RN[j%20,i]*.14; u=(t-st)/.12
                    if u<=0: continue
                    h=round(BL/2*min(1,u)); cx,cy=i*BL+45,j*BL+45; a,b,c,d=max(0,cy-h),min(HH,cy+h),max(0,cx-h),min(W,cx+h)
                    if b<=a: continue
                    if u<1.0: fr[a:b,c:d]=np.array([0,.45+.4*RN[(j*3)%20,i],1],F)
                    else: k=min(1,(u-1)/.8); fr[a:b,c:d]=e[a:b,c:d]*k+np.array([0,.55,1],F)*(1-k)
    if t>10.35: fr=fr*(1-min(1,(t-10.35)/.4))
    fr=np.clip(fr,0,1)*255+np.random.default_rng(int(t*30)).random((HH,W,1),F)*1.6-.3
    return np.clip(fr,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='s':
        for q in sys.argv[2].split(','): Image.fromarray(frame(float(q))).save(f's{float(q):05.2f}.jpg',quality=93)
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]); p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{HH} -r 30 -i - -c:v libx264 -threads 1 -preset veryfast -crf 12 -pix_fmt yuv420p seg{a:04d}.mp4'.split(),stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(frame(f/30).tobytes())
        p.stdin.close(); p.wait()
