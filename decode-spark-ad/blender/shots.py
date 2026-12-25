import sys;sys.path.insert(0,'/tmp/claude-0/s/524887824351/scratchpad/bl')
from lib import *
import time
T=ROOT+'tex/'
def laptop(tex,parent=None,st=1.1,open_=104,scale=1):
    """16:10 laptop. screen 3.2x2.0; returns root, lid empty (origin hinge; lid local +Y up along screen, +Z facing viewer)"""
    r=empty('lap',parent=parent);al=mat('alu',(.34,.33,.42),.55,.42);blk=mat('blk',(.004,.004,.008),0,.12,coat=1);key=mat('key',(.012,.012,.02),0,.5);kl=mat('kl',(.35,.25,1),emit=(.42,.3,1),es=.5)
    b=slab(3.5,2.35,.11,.14,al,.03,parent=r);b.location=(0,-1.17,-.055)
    w=slab(3.06,1.02,.02,.03,blk,.0,parent=r);w.location=(0,-.72,-.006)
    # keys: single mesh
    v=[];f=[];gx=.206
    def box(cx,cy,sx,sy,z=.02):
        n=len(v);q=.012
        v.extend([(cx-sx,cy-sy,0),(cx+sx,cy-sy,0),(cx+sx,cy+sy,0),(cx-sx,cy+sy,0),(cx-sx+q,cy-sy+q,z),(cx+sx-q,cy-sy+q,z),(cx+sx-q,cy+sy-q,z),(cx-sx+q,cy+sy-q,z)])
        f.extend([(n+4,n+5,n+6,n+7),(n,n+1,n+5,n+4),(n+1,n+2,n+6,n+5),(n+2,n+3,n+7,n+6),(n+3,n,n+4,n+7)])
    for row in range(6):
        y=-.29-row*.163
        if row==5:
            for x,sx in((-1.32,.088),(-1.114,.088),(-.908,.088),(-.64,.16),(.02,.47),(.7,.16),(.97,.088),(1.176,.088),(1.38,.088)):box(x,y,sx,.068)
        else:
            for c in range(14):box(-1.34+c*gx,y,.088,.068 if row else .045)
    me=bpy.data.meshes.new('keys');me.from_pydata(v,[],f);k=obj(me,'keys',key,r,False);k.location=(0,0,.006)
    tp=slab(1.3,.82,.012,.05,mat('tp',(.2,.2,.26),1,.24),.002,parent=r);tp.location=(0,-1.8,.0005)
    lid=empty('lid',(0,0,.02),r);lid.rotation_euler=(math.radians(open_-0),0,0)
    # lid in XY plane from y=0..2.3, facing +Z when open_=90 -> faces -Y
    s=slab(3.5,2.3,.06,.14,al,.02,parent=lid);s.location=(0,1.15,-.034)
    s=slab(3.44,2.24,.01,.12,blk,.0,parent=lid);s.location=(0,1.15,0.0)
    p=plane(3.28,2.05,emitimg('scr',tex,st),parent=lid,r=.05);p.location=(0,1.17,.0062)
    r.scale=(scale,)*3;r.location=(0,0,.113)
    return r,lid,p
def studio_floor(rough=.18,col=(.012,.012,.035)):
    m=mat('floor',col,.0,rough,coat=.5);t=m.node_tree;n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=3;mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=rough*.7;mr.inputs[4].default_value=rough*1.5
    t.links.new(n.outputs[0],mr.inputs[0]);t.links.new(mr.outputs[0],P(m).inputs['Roughness'])
    return plane(60,60,m,'floor')
def nofloor():
    fl=bpy.data.objects['floor'];c=bpy.data.collections.new('recv');c.objects.link(fl);c.collection_objects[0].light_linking.link_state='EXCLUDE'
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.light_linking.receiver_collection=c
    n=1
    for o in bpy.data.objects:
        if o.name.startswith('gpanel'):
            c.objects.link(o);c.collection_objects[n].light_linking.link_state='EXCLUDE';n+=1
def backdrop(st=1.6,y=9,z=2.0,w=17):
    m=emitimg('back',T+'back.png',st);p=plane(w,w*.53,m,'back');p.rotation_euler=(math.pi/2,0,0);p.location=(0,y,z+w*.2)
def bokeh(y=9,n=26,seed=3):
    rnd=random.Random(seed);ms=[mat('bk%d'%i,c,emit=c,es=e) for i,(c,e) in enumerate((((.35,.16,1),7),((.12,.2,1),7),((.75,.5,1),4),((1,.35,.08),5)))]
    for i in range(n):sphere(rnd.uniform(.03,.075),ms[rnd.choice((0,0,1,1,2,3))],(rnd.uniform(-6,6),y+rnd.uniform(-1,4),rnd.uniform(.1,5.5)),seg=16)
def lights():
    area((-4,-2,4.5),(0,0,.8),3,520,(.55,.4,1));area((4.5,1.5,3),(0,0,1),2.4,600,(.25,.3,1));area((0,3.4,3.4),(0,0,1),3,260,(.6,.35,1),.4);area((0,-5,7),(0,-.8,0),4,330,(.9,.9,1))
def hero(N=146):          # 7 s : hook + scene 1
    world((.004,.005,.022),1,(.035,.03,.085));studio_floor(.12);backdrop();bokeh(8.5,12,5);lights()
    r,lid,p=laptop(T+'site.png');o=Orbit(seg=260,nring=6,nball=13);c=cam((0,-9,2),(0,0,1.2),70,.45);nofloor()
    glow=area((0,-.3,1.3),(0,-3,1),2.6,1,(.45,.3,1),1.6);glow.visible_glossy=False
    def at(i):
        t=i/24;k=ez(t/6.6)
        # lid opens at the start
        lid.rotation_euler[0]=math.radians(lerp(38,101,eo((t+.25)/1.9)));glow.data.energy=26*eo(t/1.6)
        # planet leaves the screen
        e=ez((t-2.0)/2.2);s=lerp(.0001,.40,ez((t-.7)/1.2)) if e<=0 else lerp(.40,.62,e)
        o.root.scale=(s,)*3;o.root.location=lerp((.42,.20,1.20),(.25,-1.75,1.42),e);o.at(t*1.35+1,1)
        look(c,lerp((1.3,-9.4,2.7),(-.55,-8.1,1.75),k),lerp((.1,-.6,.95),(.05,-1.2,1.15),k));c.data.dof.focus_distance=(Vector(c.location)-Vector(o.root.location)).length if t>1.6 else 8.6
    return at,N
def orbit(N=62):          # close orbit, full frame
    world((.004,.005,.022),1,(.03,.025,.08));backdrop(.5,10,-6.8,34)
    o=Orbit(seg=360,nring=7,nball=17);area((-4,-4,4),(0,0,0),3,420,(.75,.6,1));area((4,1,3),(0,0,0),3,700,(.35,.3,1));area((0,-5,-3),(0,0,0),3,80,(1,.8,1));area((0,3,.5),(0,0,0),2,300,(.8,.3,1))
    c=cam((0,-6,0),(0,0,0),60,.3)
    def at(i):
        k=i/N;o.at(4+i/24*1.5);o.tilt.rotation_euler=(math.radians(16),math.radians(-40),0)
        look(c,lerp((2.4,-6.3,.9),(-1.0,-6.9,.5),ez(k*.8+.1)),(0,0,.05),math.radians(lerp(6,-3,k)));c.data.dof.focus_distance=5.9
    return at,N
def glass(N=77):          # glass widgets exploding off a laptop
    world((.004,.005,.022),1,(.035,.03,.085));studio_floor(.12);backdrop();bokeh(8.5,12,5);lights();r,lid,p=laptop(T+'deskorbit.png');lid.rotation_euler[0]=math.radians(100)
    W=[]
    for n,w,h,a,b,d in(('w2',1.12,1.12,(-.95,.05,1.35),(-1.0,-1.45,1.0),0),('w1',1.5,1.033,(.7,.05,1.7),(.72,-1.0,2.62),.12),('w3',1.55,.723,(.5,.05,1.0),(.62,-1.9,.62),.24),('w4',1.15,.454,(-.6,.05,2.0),(-.95,-.75,2.75),.34)):
        e=empty('w',a);g=slab(w,h,.05,.08,mat('gl'+n,(.72,.62,1),0,.12,trans=.92,ior=1.35,coat=0),.014,'gpanel',parent=e);x=plane(w,h,emitimg('i'+n,T+n+'.png',1.0,True),parent=e,r=.08);x.location=(0,0,.031);W.append((e,a,b,d))
    c=cam((0,-8,2),(0,0,1.3),62,.6);nofloor()
    def at(i):
        k=i/N;t=i/24
        for q,(e,a,b,d) in enumerate(W):
            z=ez((t-d+.35)/1.5);l=lerp(a,b,z);e.location=(l[0],l[1],l[2]+.035*math.sin(t*1.7+q*1.6)*z);e.scale=(max(.001,.35+.65*z),)*3
            e.rotation_euler=(math.radians(90-3*math.sin(t+q)),0,math.radians((8 if b[0]<0 else -8)*z+2.5*math.sin(t*1.2+q)))
        look(c,lerp((2.3,-8.0,2.5),(-1.5,-8.2,2.0),ez(k*.85+.08)),(0,-.7,1.55));c.data.dof.focus_distance=6.9
    return at,N
def monitor(tex,parent=None,w=4.6,h=2.875,st=1.1):
    r=empty('mon',parent=parent);al=mat('al',(.3,.3,.36),1,.28);blk=mat('bk',(.004,.004,.008),0,.12,coat=1)
    f=empty('f',(0,0,2.25),r);f.rotation_euler=(math.pi/2,0,0);s=slab(w+.12,h+.12,.09,.08,al,.02,parent=f);s.location=(0,0,-.05);slab(w+.09,h+.09,.012,.07,blk,0,parent=f)
    p=plane(w,h,emitimg('ms',tex,st),parent=f);p.location=(0,0,.0075)
    s=slab(.5,1.4,.05,.03,al,.01,parent=r);s.rotation_euler=(math.pi/2,0,0);s.location=(0,.22,.6);s=slab(1.5,1.05,.05,.1,al,.015,parent=r);s.location=(0,.1,.025);return r
def phone(tex,parent=None,w=.86,st=1.1):
    h=w*2.1667;r=empty('ph',parent=parent);slab(w+.07,h+.07,.085,.135,mat('ti',(.33,.28,.5),1,.25),.022,parent=r);s=slab(w+.045,h+.045,.012,.125,mat('pb',(.003,.003,.006),0,.05,coat=1),.003,parent=r);s.location=(0,0,.041)
    p=plane(w,h,emitimg('ps'+tex[-8:],tex,st),parent=r,r=.105);p.location=(0,0,.0482);i=slab(.24,.065,.004,.032,mat('isl',(0,0,0),0,.2),0,parent=r);i.location=(0,h/2-.085,.05);return r
def devices(N=69):        # finished site on desktop + mobile
    world((.004,.005,.022),1,(.035,.03,.085));studio_floor(.12);backdrop();bokeh(8.5,12,5);lights();monitor(T+'deskorbit.png').location=(0,.5,0);ph_=phone(T+'phorbit.png');c=cam((0,-9,2),(0,0,2),70,.6);nofloor()
    def at(i):
        k=i/N;e=eo((i/24+.1)/1.3);ph_.location=lerp((2.6,-2.6,1.2),(1.02,-2.0,1.06),e);ph_.rotation_euler=(math.radians(86),0,math.radians(lerp(-70,-13,e)))
        look(c,lerp((-2.4,-10.2,2.7),(.7,-10.6,2.1),ez(k*.85+.08)),(0,-.4,1.72));c.data.dof.focus_distance=9
    return at,N
def pay(N=45):            # three phones: product, checkout, success
    world((.004,.005,.022),1,(.035,.03,.085));studio_floor(.12);backdrop();bokeh(8.5,12,21);lights();area((0,-5,5),(0,0,1),3,120,(.8,.75,1))
    A=[phone(T+n+'.png',w=1.02) for n in('phstore','phpay','phok')];hp=headphones();hp.scale=(.54,)*3;c=cam((0,-8,2),(0,0,1.4),70,.6);nofloor()
    X=[(-1.22,.1),(0,-.55),(1.22,.1)]
    def at(i):
        k=i/N;t=i/24
        for q,(p,(x,y)) in enumerate(zip(A,X)):
            e=eo((t-.2*q+.3)/.85);p.location=(x*1.0,y,lerp(-2.3,1.5,e)+.03*math.sin(t*1.8+q));p.rotation_euler=(math.radians(88),0,math.radians([14,0,-14][q]+lerp(50,0,e)))
        hp.location=(-.1,-1.0,lerp(3.8,2.98,eo(t/1.0))+.04*math.sin(t*2));hp.rotation_euler=(math.radians(8),0,t*1.5+.4)
        look(c,lerp((1.5,-9.0,2.3),(-.9,-8.7,1.9),ez(k*.85+.08)),(0,-.2,1.75));c.data.dof.focus_distance=8
    return at,N
def spin(N=40):           # transparent headphones for the store hero
    world((.3,.28,.5),.7);hp=headphones();area((-3,-3,4),(0,0,0),2.5,300,(1,.97,1));area((3.5,-1,2),(0,0,0),2,180,(.7,.6,1));area((0,3,3),(0,0,0),2,260,(.7,.5,1));cam((0,-6.4,1.2),(0,0,.36),70)
    def at(i):hp.rotation_euler=(math.radians(6),0,math.radians(20+i*4.2))
    return at,N
def balls(N=1):           # still ingredients for the end card
    world((.75,.72,.95),1);ms=[mat('g',(.85,.78,1),0,0,trans=1,ior=1.47),mat('c',(.9,.88,1),1,.04),mat('v',(.28,.08,.85),1,.12),mat('n',(.01,.015,.12),0,.12,coat=1)]
    area((-3,-3,4),(0,0,0),1.5,300);area((3,-1,-2),(0,0,0),1.5,200,(.6,.4,1));S=sphere(1,ms[0],seg=128);cam((0,-8,0),(0,0,0),110)
    def at(i):S.data.materials[0]=ms[i]
    return at,4
if __name__=='__main__':
    a=sys.argv[1:];name=a[0];pct=int(a[1]);spp=int(a[2]);fr=a[3]
    wh={'spin':(900,900),'balls':(500,500)}.get(name,(1080,1920))
    reset(*wh,spp,pct,transparent=name in('spin','balls'));at,N=globals()[name]()
    for m in bpy.data.materials:
        if not (m.name.startswith('scr') or m.name=='ms' or m.name.startswith('ps')):m.cycles.emission_sampling='NONE'
    os.makedirs(ROOT+'out/'+name,exist_ok=True)
    F=range(N) if fr=='all' else [int(x) for x in fr.split(',')]
    for i in F:
        p=ROOT+f'out/{name}/{"t" if fr!="all" else ""}{i:04d}.png'
        if fr=='all' and os.path.exists(p):continue
        t=time.time();at(i);shoot(p);print('F',name,i,round(time.time()-t,1),flush=True)
