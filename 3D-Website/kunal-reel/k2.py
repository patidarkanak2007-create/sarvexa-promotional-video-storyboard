import sys;sys.path.insert(0,'/tmp/claude-0/s/524887824351/scratchpad/bl')
from lib import *
sys.path.insert(0,'/tmp/claude-0/s/524887824351/scratchpad/k3')
from char import Kunal,Matrix
import json
K=ROOT+'k3/';A=sys.argv[1:]
Q=dict(D=30,snap=8,p40=11.5,off=12.8,lock=14.2,ai=16.6,cy=19.6,work=23,end=24.6)
if os.path.exists(K+'cues.json'):Q.update(json.load(open(K+'cues.json')))
s=reset(1080,1920,int(A[1]),int(A[0]));s.cycles.adaptive_threshold=.05
BLUE=(.05,.22,1);CY=(.06,.72,.95)
world((.003,.006,.013),1)
def hm(n,b,r,**k):return mat(n,b,1,r,coat=.5,**k)
def cu(name,polys,d,bev,m,parent):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=d/2;c.bevel_depth=bev;c.bevel_resolution=4
    for P_ in polys:
        q=c.splines.new('POLY');q.points.add(len(P_)-1)
        for a,(x,y) in zip(q.points,P_):a.co=(x,y,0,1)
        q.use_cyclic_u=True
    c.materials.append(m);o=bpy.data.objects.new(name,c);bpy.context.scene.collection.objects.link(o);o.parent=parent;return o
def qb(p0,p1,p2,n=36):return[((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]) for t in [i/n for i in range(n)]]
def shp(k):
    r=qb((0,1.75),(.75,1.42),(1.45,1.3))+qb((1.45,1.3),(1.45,.7),(1.45,.1),4)+qb((1.45,.1),(1.38,-1.2),(0,-1.95));l=[(-x,y) for x,y in r[1:]][::-1]
    return[(x*k,y*k) for x,y in r+[(0,-1.95)]+l]
def spark(r):
    k=r*.11;return qb((0,r),(k,k),(r*.82,0))+qb((r*.82,0),(k,-k),(0,-r))+qb((0,-r),(-k,-k),(-r*.82,0))+qb((-r*.82,0),(-k,k),(0,r))
# ---- shield
sh=empty('sh');up=empty('up',parent=sh);up.rotation_euler=(math.pi/2,0,0)
cu('frame',[shp(1),shp(.87)],.3,.05,hm('fr',(.33,.40,.50),.2),up);cu('body',[shp(.85)],.14,.03,hm('bd',(.022,.05,.105),.3),up)
glow=mat('gl',(.02,.1,.5),0,.4,emit=(.05,.30,1),es=3.2);st=mat('st',(.85,.93,1),1,.16,emit=(.6,.8,1),es=.16)
for sg in(1,-1):
    o=cu('in',[shp(.665),shp(.635)],.03,.006,glow,up);o.location.z=sg*.115
    o=cu('sp',[spark(.8)],.09,.03,st,up);o.location.z=sg*.17
ringm=hm('rg',(.45,.6,.8),.16);rings=[]
for i,r in enumerate((2.3,2.62)):
    e=empty('r',parent=None);rings.append(e)
    for k in range(3):curve([(r*math.cos(a),r*math.sin(a),0) for a in [k*2.094+1.5*j/60 for j in range(61)]],.017,ringm,parent=e)
# ---- price pieces
def alphaplane(img,w,h,st=1.0,parent=None):return plane(w,h,emitimg('a'+img,K+f'tex/{img}.png',st,True),parent=parent)
def piece(img,w,h,base,st,edge=None):
    r=empty(img);f=empty('f',parent=r);f.rotation_euler=(math.pi/2,0,0);slab(w,h,.16,.2,base,.035,parent=f);p=alphaplane(img,w*.94,w*.94*{'tag':1/3,'off':300/640,'mask':.3}[img],st,f);p.location.z=.086;return r
dk=hm('dk',(.03,.06,.12),.28);tag=piece('tag',3.0,1.0,dk,.9)
off=empty('off');ff=empty('f',parent=off);ff.rotation_euler=(math.pi/2,0,0);slab(2.15,1.02,.16,.18,mat('cy',(.05,.60,.75),.2,.3,coat=.5,emit=(.05,.6,.8),es=.25),.035,parent=ff);p=alphaplane('off',2.0,.9375,.95,ff);p.location.z=.086
maskb=piece('mask',4.4,1.36,dk,1.1);mf=empty('mf',parent=maskb);mf.rotation_euler=(math.pi/2,0,0)
gm=mat('gm',(.02,.1,.5),0,.4,emit=(.06,.38,1),es=2)
cu('mb',[rrect(4.56,1.52,.27),rrect(4.48,1.44,.24)],.1,.01,gm,mf).location.z=.03
# ---- tilt cards (stacked for 9:16)
def card(i):
    r=empty('card');f=empty('f',parent=r);f.rotation_euler=(math.pi/2,0,0);slab(5.5,4.1,.16,.3,hm('cd',(.028,.055,.11),.33),.04,parent=f)
    p=alphaplane(f't{i}',5.2,5.2*340/1400,1.0,f);p.location=(0,-1.32,.09);return r,f
ca,fa=card(0);cb,fb=card(1)
N=[(-2.1,1.35,.2),(-2.1,.05,.2),(-.95,.9,.26),(.35,.45,.45),(1.75,1.2,.28),(1.9,-.05,.22)];E=[(0,2),(2,3),(1,3),(3,4),(3,5),(4,5)]
nm=hm('nm',(.30,.42,.60),.18);nc=mat('nc',(.03,.2,.9),.6,.2,coat=1,emit=(.03,.22,1),es=.7);tb=hm('tb',(.25,.45,.75),.25);pm=mat('pm',(.1,.8,1),0,.3,emit=(.1,.75,1),es=7)
for k,(x,y,r) in enumerate(N):sphere(r,nc if k==3 else nm,(x,y,.42),fa,40)
pl=[]
for a,b in E:
    A_,B_=Vector((*N[a][:2],.42)),Vector((*N[b][:2],.42));curve([A_,B_],.022,tb,parent=fa);pl.append((A_,B_,sphere(.065,pm,parent=fa,seg=16)))
# firewall
cubes=[];wm=[mat(f'wm{j}',(.10,.17,.30),1,.24,coat=.5,emit=(.05,.35,1),es=0) for j in range(7)]
for j in range(6):
    for k in range(3):
        o=slab(.35,.35,.42,.05,wm[j],.025,parent=fb);o.location=(.25+k*.41,1.75-j*.40,.36);cubes.append((o,j,k))
bad=mat('bad',(.5,.55,.6),.8,.3,emit=(.5,.6,.7),es=.35);dr=[]
for i in range(9):
    b=i%3!=2;j=(i*5+1)%6;o=curve([(0,0,0),(.5,0,0)],.035,bad if b else pm,parent=fb);dr.append((o,b,j,(i*.37)%1,1.15+.2*(i%3)))

# ---- Kunal
import random
R=random.Random(4);FZ=-6.3;KS=2.7
ku=Kunal();ku.root.scale=(KS,)*3
ph=empty('ph');pb=mat('pb',(.02,.025,.035),.6,.25,coat=1);slab(.074,.155,.008,.011,pb,.002,parent=ph);ps=plane(.068,.147,emitimg('ps',K+'tex/p0.png',1.6),parent=ph,r=.008);ps.location.z=.0046
# ---- clutter: floating tabs around him, and three that arrive on their own word
def dim(img,w,h,st=.5):return plane(w,h,emitimg('c'+img+str(R.random()),K+f'tex/{img}.png',st))
cl=[];imgs=['w0','p0','w2','w3','p1','w1','p2','w4']
S0=[(-2.6,1.2,1.3),(2.5,1.6,1.5),(-1.0,2.4,2.2),(1.7,2.0,.1),(-2.9,1.8,-.9),(2.9,1.1,-1.3),(.6,3.0,3.0),(-2.2,.4,-3.0),(2.4,.5,-3.4),(-3.6,2.8,3.3),(3.7,2.6,3.0),(-.2,3.4,.9),(-1.6,2.9,.2),(1.0,3.2,-1.0),(-3.4,2.4,-2.6),(3.6,2.5,-2.6),(0,2.6,4.2),(-1.9,-1.9,-4.3),(2.0,-2.3,-4.6),(-1.55,-3.0,-1.15),(1.75,-3.2,-3.4)]
for i,(x,y,z) in enumerate(S0):
    im=imgs[i%8];w,h=(2.3,1.673) if im[0]=='w' else (1.25,1.734);near=y<-1.5;q=.5 if near else R.uniform(.95,1.2)
    cl.append(dict(o=dim(im,w*q,h*q,.22 if near else .42),x=x,y=y,z=z-2.2+.6,a=math.atan2(z,x)+R.uniform(-.3,.3),sp=R.uniform(.8,1.5),sx=R.uniform(-1,1),rz=R.uniform(-.12,.12)-x*.09,ry=R.uniform(-.1,.1),ph=R.random()*6,t0=-9))
k_=1/.918
for im,x,y,z,t0,w,h in(('w1',-1.0,-2.9,-.55,3.7*k_,1.3,.945),('w4',1.0,-2.8,-1.05,4.66*k_,1.25,.909),('p0',-.95,-3.0,-3.0,5.42*k_,.85,1.18)):
    cl.append(dict(o=dim(im,w,h,.55),x=x,y=y,z=z,a=math.atan2(z+2.2,x),sp=1.2,sx=.6*(1 if x>0 else -1),rz=-.22*(1 if x>0 else -1),ry=.05,ph=0,t0=t0))
fl=plane(60,60,mat('fl',(.008,.014,.026),.0,.24,coat=.3));fl.location=(0,0,FZ)
L1=area((-5.5,2.6,1.5),(0,0,0),1.1,0,(.13,.38,1),9);L2=area((5.2,2.8,.5),(0,0,0),.9,0,(.2,.82,1),9);L3=area((0,-3,8),(0,0,0),4,0,(.85,.93,1),1);L4=area((-4,-10,4),(0,0,0),3,0,(.55,.72,1),5);L5=area((3.5,-9,-2),(0,0,-1),2,0,(.4,.7,1),4)
PW=[(L1,1500),(L2,1100),(L3,420),(L4,240),(L5,110)]
KL=area((-3.0,-7.5,1.2),(0,-2,-2.6),2.2,0,(1,.93,.86));KL.visible_glossy=False;R1=area((-3.6,1.2,-1),(0,-2,-3),.8,0,(.12,.36,1),5);R2=area((3.4,1.0,-1),(0,-2,-3),.8,0,(.2,.8,1),5)
PL=area((0,0,0),(0,0,1),.5,0,(.72,.85,1));PL.visible_glossy=False
dm=mat('du',(.5,.7,1),emit=(.35,.6,1),es=1.2);du=[sphere(R.uniform(.008,.022),dm,(R.uniform(-6,6),R.uniform(-1,5),R.uniform(-6,7)),seg=8) for _ in range(46)]
c=cam((0,-12,0),(0,0,0),55,2.0,12)
def pop(t,a,d=.55):
    u=(t-a)/d
    if u<=0:return .0001
    if u>=1:return 1
    return 1+2.2*(u-1)**3+1.2*(u-1)**2
def hide(o,h):
    for q in [o]+list(o.children_recursive):q.hide_render=h
D=30;sn=Q['snap'];a_,ai,cy,wk,e_=Q['p40'],Q['ai'],Q['cy'],Q['work'],Q['end'];BK=28.1    # BK: he picks the phone up again for the loop
def win(t,a,b,f=.45):return ez((t-a+f/2)/f)*(1-ez((t-b+f/2)/f))
def kpose(t):
    tt=t if t<BK-1 else t-D
    W=[('m_cell_phone_textmessage',tt+3.4,win(t,-9,7.35,.7)+ez((t-BK)/.9)),('m_idle_yawn_01',(t-7.15)*1.55+1.2,win(t,7.35,sn-.05,.6)),
       ('m_gestic_listen_excited_01',t-sn+1,win(t,sn-.05,a_-.35,.5)),('m_gestic_presentation_right_01',(t-a_)*1.0+2.0,win(t,a_-.35,ai-.1,.7)),
       ('m_gestic_presentation_right_01',(t-ai)+2.2,win(t,ai-.1,cy-.15,.6)),('m_gestic_presentation_left_01',(t-cy)+2.2,win(t,cy-.15,wk-.1,.6)),
       ('m_gestic_talk_excited_01',(t-wk)+3,win(t,wk-.1,e_+.1,.6)),('m_cheer_01',(t-e_)*.9+1.2,win(t,e_+.1,e_+2.0,.6)),('m_gestic_listen_accept_01',(t-e_-1.7),win(t,e_+2.0,BK+.45,.6)*1.0)]
    ku.pose([w for w in W if w[2]>.001])
    # looks: up at the shield, across to the price, to each card, to camera
    g=lambda a,b,f=.5:win(t,a,b,f)
    yaw=-.35*g(sn+.15,a_-.2)-.25*g(a_-.2,ai-.1)-.2*g(ai-.1,cy-.1)+.2*g(cy-.1,wk-.1);pit=.5*g(sn+.15,a_-.2)+.1*g(a_-.2,ai-.1)+.42*g(ai-.1,cy-.1)+.25*g(cy-.1,wk-.1)+.1*g(e_,e_+2)
    if abs(yaw)+abs(pit)>.01:ku.aim(yaw,pit)
    bl=max(max(0,1-abs(t-b)/.09) for b in(1.1,3.2,5.0,6.6,9.9,11.7,13.5,16.2,18.6,21.2,23.6,25.6,27.3,29.2));bore=win(t,-9,7.2,.6)+ez((t-BK-.3)/.8);yw=win(t,7.7,8.75,.5);wow=win(t,sn,sn+1.5,.35);hp=win(t,sn+1.2,BK+.5,.7)
    ku.face(EyeBlink=max(bl,.75*yw,.22*bore),BrowDown=.75*bore,MouthFrown=.55*bore,MouthPress=.35*bore,JawOpen=.75*yw+.32*wow,EyeWide=.8*wow,BrowInnerUp=.7*wow+.3*yw+.15*hp,MouthSmile=.55*hp+.2*wow,CheekSquint=.3*hp,EyeLookDown=.45*bore)
def at(t):
    tc=t if t<sn+2 else t-D
    on=ez((t-sn+.1)/.45)*(1-ez((t-(D-.8))/.65));A=1-ez((t-sn+.05)/.95) if t<15 else ez((t-(D-1.15))/1.1)      # A: 1 = close on Kunal in the noise
    for l,p in PW:l.data.energy=p*on
    KL.data.energy=lerp(300,1050,on);R1.data.energy=lerp(110,560,on);R2.data.energy=lerp(80,480,on)
    # Kunal
    x=0;rz=0
    p1=ez((t-a_+.75)/.8)*(1-ez((t-ai+.55)/.75));x=2.0*p1;rz=-.42*p1-.25*win(t,sn+.2,a_-.4,.5)
    ks=lerp(3.15,KS,A);ku.root.scale=(ks,)*3;ku.root.location=(x,-2,FZ);ku.root.rotation_euler=(0,0,rz);kpose(t)
    H=ku.bone('R Hand');shp_=t<sn+.1 or t>BK+.35;hide(ph,not shp_)
    if shp_:
        F2=ku.bone('R Finger2').translation;TH=ku.bone('R Finger0').translation;hd=ku.bone('Head').translation+Vector((0,-.25,.1));m=(F2+TH)*.5;n=(hd-m).normalized();up_=Vector((0,0,1));xax=up_.cross(n).normalized();yax=n.cross(xax)
        M=Matrix((xax,yax,n)).transposed().to_4x4();M.translation=m+yax*.10+n*.05;ph.matrix_world=M@Matrix.Scale(KS,4)
        PL.location=m+n*.3+yax*.1;PL.rotation_euler=(hd-PL.location).to_track_quat('-Z','Y').to_euler()
    PL.data.energy=13*(1-on)*(1-.65*win(t,7.5,sn,.6)) if shp_ else 0
    # noise
    showc=(tc<sn+.95) and tc>-.8
    for i,k in enumerate(cl):
        o=k['o'];h=not showc or (tc<k['t0']) ;o.hide_render=h
        if h:continue
        u=max(0,(tc-sn+.12)/.8);v=u*u*(1.4+u);w=1-eo((tc+.78-.008*i)/.74) if tc<0 else 0;q=max(v,w*1.3);arr=1-eo((tc-k['t0'])/.45) if k['t0']>0 else 0
        o.location=(k['x']*(1+.35*arr)+math.cos(k['a'])*(q*6*k['sp']+arr*1.6)+.06*math.sin(tc*.8+k['ph'])*min(1,abs(tc)*2),k['y']-q*1.2*k['sp']-(.05*max(0,min(tc,sn)) if k['y']>-1.5 else 0),k['z']+math.sin(k['a'])*q*9*k['sp']+.05*math.sin(tc*1.1+k['ph']*2)*min(1,abs(tc)*2))
        o.rotation_euler=(math.pi/2+q*2*k['sx'],k['rz']*.0+q*1.5*k['sx'],k['rz']+q*2.2);o.scale=(1+.12*max(0,1-abs(tc-k['t0']-.3)/.2) if k['t0']>0 else 1,)*3
    # shield
    g=ez((t-a_+.7)/1.0);h=ez((t-ai+.55)/.75);r=ez((t-e_+.1)/.9);vis=t>sn-.2 and t<D-.02
    pos=lerp((0,0,1.7),(-.3,0,2.95),g);pos=lerp(pos,(0,5,10.5),h);pos=lerp((0,2,9.5),(0,0,4.35),r) if r>0 else pos
    scl=lerp(lerp(1.4,1.08,g),.74,r);sh.location=pos;sh.scale=(scl,)*3
    sh.rotation_euler=(0,0,-1.5+(t-sn)*1.02+2.6*(1-eo((t-sn)/1.3))) if t<e_-.2 else (0,0,.42*math.sin((t-e_)*.9)-1.2*(1-eo((t-e_+.2)/1.2)))
    gone=not vis or(h>=1 and r<=0);hide(sh,gone)
    for i,q in enumerate(rings):q.location=pos;q.scale=(scl*(1+.6*(1-eo((t-sn)/.9))),)*3;q.rotation_euler=(.42+.12*i,.14*(1-2*i),t*(.5 if i else -.7));hide(q,gone)
    # price, on the side he points to
    for o,ti,p,ro,z0 in((tag,a_,(-2.05,-.9,-.35),(.05,-.035,.16),.88),(off,Q['off'],(-1.5,-1.2,-1.45),(.04,.1,.12),.95),(maskb,Q['lock'],(-1.45,-1.2,-3.0),(.05,0,.14),.76)):
        kk=pop(t,ti);hide(o,t<ti or h>=1)
        if o is off:kk=1+1.4*(1-ez((t-ti)/.2))
        o.scale=(max(kk,.0001)*z0,)*3;o.location=(p[0]-9*h,p[1],p[2]+.04*math.sin(t*1.7+p[0]));o.rotation_euler=(ro[0],ro[1],ro[2]+.07*math.sin(t*1.2+p[0])-1.0*h)
    P(gm).inputs['Emission Strength'].default_value=1.6+1.5*(.5+.5*math.sin((t-Q['lock'])*5))
    # cards above him
    m1=eo((t-ai+.25)/.8);m0=eo((t-ai-.05)/.8);o1=ez((t-e_+.25)/.6);foc=ez((t-cy+.1)/.6);both=ez((t-wk+.2)/.6)
    hide(ca,t<ai-.25 or o1>=1);hide(cb,t<ai-.1 or o1>=1);ca.scale=cb.scale=(.74,)*3
    ca.location=(lerp(-7,0,m1)-8*o1,lerp(-.6,.3,foc)-both*.4,4.12);ca.rotation_euler=(.08,0,lerp(-1.2,0,m1)+.15*math.sin((t-ai)*1.1+.5)*(1-.4*foc)-1*o1)
    cb.location=(lerp(7,0,m0)+8*o1,lerp(.4,-.5,foc)+both*.4,.74);cb.rotation_euler=(.03,0,lerp(1.2,0,m0)+.15*math.sin((t-ai)*1.1+2.4)+1*o1)
    for i,(p,q,o) in enumerate(pl):o.location=p.lerp(q,(t*.9+i*.31)%1)
    lit=[0]*6
    for o,bd,j,phs,sp in dr:
        u=(t*sp*.55+phs)%1;y=1.75-j*.40
        if bd:
            X=-2.7+u*3.1;o.location=(min(X,-.45),y,.4);o.scale=(max(.001,1-max(0,(X+.45)/.35)),1,1)
            if X>-.45:lit[j]=max(lit[j],1-(X+.45)/.85)
        else:X=-2.7+u*4.9;o.location=(X,y,.75);o.scale=(1,1,1)
    for j in range(6):P(wm[j]).inputs['Emission Strength'].default_value=2.2*lit[j]
    s1=math.sin(t*.45)*(1-A);zoom=.55*ez(tc/sn) if 0<=tc<=sn+1 else 0
    look(c,lerp((.35*s1,-12+.3*math.sin(t*.3),-.1),(.12,-7.55+zoom,-2.05),A),lerp((0,0,0),(.05,-2,-2.32),A));c.data.dof.focus_distance=lerp(11.2,5.5-zoom,A)
if __name__=='__main__':
    out=A[3];os.makedirs(out,exist_ok=True)
    fr=[float(x) for x in A[2].split(',')] if ',' in A[2] else None
    if fr:
        for t in fr:at(t);shoot(f'{out}/{t}.png');print('F',t,flush=True)
    else:
        FU=[(8.9,10.6),(16.6,17.9),(24.4,25.6),(28.8,30.1)];w,n=map(int,A[2].split('/'))
        L_=[i for i in range(720) if i%2==0 or i==719 or any(a<=i/24<=b for a,b in FU)]
        for i in L_[w::n]:
            f=f'{out}/{i:04d}.png'
            if not os.path.exists(f):at(i/24);shoot(f);print('F',i,flush=True)
        print('KDONE')
