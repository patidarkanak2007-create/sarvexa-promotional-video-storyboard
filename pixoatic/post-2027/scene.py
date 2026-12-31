import bpy,bmesh,sys,math,numpy as np
from mathutils import Vector as V,Matrix
W,H,SPP,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(n,c,m=0,r=.5,coat=0,emit=0,bump=0,bs=60,aniso=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;t=M.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');i=b.inputs
    i['Base Color'].default_value=(*c,1);i['Metallic'].default_value=m;i['Roughness'].default_value=r;i['Coat Weight'].default_value=coat
    if emit:i['Emission Color'].default_value=(*c,1);i['Emission Strength'].default_value=emit
    if aniso:i['Anisotropic'].default_value=aniso
    if bump:
        g=t.nodes.new('ShaderNodeTexNoise');g.inputs['Scale'].default_value=bs;g.inputs['Detail'].default_value=6;u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.02
        co=t.nodes.new('ShaderNodeTexCoord');t.links.new(co.outputs['Object'],g.inputs['Vector']);t.links.new(g.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],i['Normal'])
    return M
BLUE=(.018,.022,.36)
K=mat('key',(.018,.018,.026),0,.42,.12,bump=.25,bs=45);KB=mat('keyb',BLUE,0,.34,.3,bump=.2,bs=45);T=mat('txt',(.85,.86,.95),0,.5);G=mat('ground',(.83,.835,.86),0,.75,bump=.55,bs=.9)
ST=mat('steel',(.60,.61,.65),1,.27,bump=.04,bs=30,aniso=.4);DK=mat('dark',(.035,.036,.05),1,.38);PO=mat('polish',(.78,.79,.83),1,.12);LED=mat('led',(.03,.75,.55),0,.4,emit=9);RB=mat('rubber',(.03,.03,.04),0,.6)
def obj(n,vs,fs,m,smooth=True):
    me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);me.update();o=bpy.data.objects.new(n,me);S.collection.objects.link(o);me.materials.append(m)
    if smooth:me.shade_smooth()
    return o
def skin(rings,cap=True):
    n=len(rings[0]);vs=[p for r in rings for p in r];fs=[]
    for k in range(len(rings)-1):
        for i in range(n):j=(i+1)%n;fs.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i))
    if cap:fs+=[tuple(range(n))[::-1],tuple((len(rings)-1)*n+i for i in range(n))]
    return vs,fs
def rr(hx,hy,r,z,q=12):
    o=[]
    for cx,cy,a0 in((hx-r,hy-r,0),(-hx+r,hy-r,90),(-hx+r,-hy+r,180),(hx-r,-hy+r,270)):
        for k in range(q+1):a=math.radians(a0+90*k/q);o.append((cx+r*math.cos(a),cy+r*math.sin(a),z))
    return o
def key(x,y,hx,hy,label,m,size=.95,press=0,dep=.075):
    h=1.05;tp=.27;R=[rr(hx-.03,hy-.03,.13,0),rr(hx,hy,.15,.05)]
    for s in np.linspace(.1,.86,8):R.append(rr(hx-tp*s**1.15,hy-tp*s**1.15,.15+.1*s,h*s))
    e=.13;zx,zy=hx-tp*.86,hy-tp*.86
    for a in np.linspace(.15,1,9)*math.pi/2:R.append(rr(zx-.02-e*(1-math.cos(a)),zy-.02-e*(1-math.cos(a)),.25,h*.86+e*math.sin(a)))
    ax,ay=zx-.02-e,zy-.02-e
    for s in np.linspace(.96,.02,16):R.append([(px,py,h*.86+e-dep*(1-s*s)) for px,py,_ in rr(ax*s,ay*s,.25*s*.9 if s<.9 else .25*s,0)])
    vs,fs=skin(R);o=obj('key',vs,fs,m);o.location=(x,y,-press)
    c=bpy.data.curves.new('t','FONT');c.body=label;c.font=F;c.size=size;c.extrude=.012;c.align_x='CENTER';c.align_y='CENTER';t=bpy.data.objects.new('t',c);S.collection.objects.link(t);c.materials.append(T);t.location=(x if hx<1.2 else x-hx*.42,y,h*.86+e-(.066 if dep>.05 else .004)-press)
F=bpy.data.fonts.load(sys.argv[5])
for i,(l,m) in enumerate(zip('2027',(K,K,K,KB))):key(i*2.32,0,1,1,l,m)
EX,EY=6.35,-2.75;key(EX,EY,2.05,1,'Enter',K,.82,press=.2,dep=.02)
bpy.ops.mesh.primitive_plane_add(size=400);g=bpy.context.object;g.data.materials.append(G)
# camera frame
ph=math.radians(40);el=math.radians(47);f=V((math.sin(ph),math.cos(ph),0));r=V((math.cos(ph),-math.sin(ph),0));z=V((0,0,1))
# ---- hand
def sup(c,u,v,w,h,n=40,e=2.7):
    o=[]
    for i in range(n):
        a=2*math.pi*i/n;x,y=math.cos(a),math.sin(a);o.append(c+u*(w*math.copysign(abs(x)**(2/e),x))+v*(h*math.copysign(abs(y)**(2/e),y)))
    return o
def loft(a,b,side,prof,m,e=2.7):
    d=(b-a);up=d.cross(side).normalized();sd=up.cross(d).normalized();R=[sup(a+d*s,sd,up,w,h,e=e) for s,w,h in prof];vs,fs=skin(R);return obj('l',vs,fs,m)
def cyl(c,ax,rad,wid,m,bev=.05):
    ax=ax.normalized();u=ax.orthogonal().normalized();v=ax.cross(u);R=[]
    pr=[(-wid,0.02),(-wid,rad-bev)]+[(-wid+bev*(1-math.cos(a)),rad-bev+bev*math.sin(a)) for a in np.linspace(.2,1.5,5)]
    pr=pr+[(-x,q) for x,q in pr[::-1]]
    for x,q in pr:R.append(sup(c+ax*x,u,v,q,q,48,2))
    vs,fs=skin(R);return obj('c',vs,fs,m)
def seg(a,b,side,w,h,w2,h2):   # a = near palm, b = towards the tip
    L=(b-a).length;g=.62*w/L
    s0,s1=g*1.0,1-g*.95;q=[]
    def pf(k):t=(k-s0)/(s1-s0);return w+(w2-w)*t,h+(h2-h)*t
    b_=.07/L*1.6
    q=[(s0,pf(s0)[0]*.80,pf(s0)[1]*.78),(s0+b_*.35,pf(s0)[0]*.93,pf(s0)[1]*.92),(s0+b_,*pf(s0)),]
    for k in np.linspace(s0+b_*2,s1-b_*2,8):x,y=pf(k);u=1+.045*math.sin(math.pi*(k-s0)/(s1-s0));q.append((k,x*u,y*u))
    q+=[(s1-b_,*pf(s1)),(s1-b_*.35,pf(s1)[0]*.93,pf(s1)[1]*.92),(s1,pf(s1)[0]*.8,pf(s1)[1]*.78)]
    loft(a,b,side,q,ST)
    loft(a,b,side,[(0.0,w*.55,h*.55),(1,w2*.55,h2*.55)],DK)
    # panel groove + led strip
    for k in(s0+(s1-s0)*.17,):
        x,y=pf(k);u=1.012+.045*math.sin(math.pi*(k-s0)/(s1-s0));loft(a,b,side,[(k-.012/L*2,x*u,y*u),(k+.012/L*2,x*u,y*u)],DK)
def joint(c,side,w,rad):
    side=side.normalized()
    cyl(c,side,rad,w*.62,DK);
    for s in(-1,1):
        cyl(c+side*s*w*.80,side,rad*1.02,w*.17,ST,.06);cyl(c+side*s*w*.98,side,rad*.62,w*.05,DK,.03);cyl(c+side*s*w*1.02,side,rad*.45,w*.07,PO,.04)
    for s in(-1,1):cyl(c+side*s*w*.62,side,rad*.97,.022,LED,.008)
def finger(P,side,w,tip=True):
    n=len(P)-1;ws=[w*(1-.09*i) for i in range(n+1)]
    for i in range(n-1):seg(P[i],P[i+1],side,ws[i],ws[i]*.92,ws[i+1],ws[i+1]*.92)
    for i in range(0,n):joint(P[i],side,ws[i],ws[i]*.80)
    a,b=P[-2],P[-1];x=ws[n-1];L=(b-a).length;g=.6*x/L
    q=[(g,x*.78,x*.7),(g+.03,x*.95,x*.86),(g+.08,x,x*.9),(.6,x*.97,x*.86)]
    loft(a,b,side,q+[(.63,x*.9,x*.8)],ST);loft(a,b,side,[(0,x*.5,x*.5),(.7,x*.6,x*.6)],DK)
    q=[(.65,x*.86,x*.76)]+[(.66+.34*math.sin(t),x*.93*max(.02,math.cos(t))**.62,x*.82*max(.02,math.cos(t))**.62) for t in np.linspace(.05,1.55,16)]
    loft(a,b,side,q,ST if tip else ST,2.3)
h=(r*.95+f*.30).normalized();sd=z.cross(h).normalized()  # sd: away from the viewer
tipz=1.05*.86+.13-.02-.2
A=V((EX+.75,EY,tipz+.02));tw=.62
D=A+h*.85+z*1.75;Pp=D+h*1.75+z*2.15;M=Pp+h*3.7+z*.75
finger([M,Pp,D,A],sd,tw*1.12)
def curl(off,bk,a1,a2,a3,l=(3.5,2.3,1.75),w=.68):
    m=M-sd*off+h*bk;d=lambda a:(-h*math.cos(math.radians(a))-z*math.sin(math.radians(a)))
    p=m+d(a1)*l[0];q=p+d(a2)*l[1];s=q+d(a3)*l[2];finger([m,p,q,s],sd,w)
curl(1.62,.15,8,78,150);curl(3.2,.5,18,95,165,(3.2,2.1,1.6),.65);curl(4.7,1.1,28,105,170,(2.7,1.8,1.4),.58)
# palm / back of hand
pa=M+h*.55-sd*2.25+z*.05;pb=M+h*9-sd*2.6+z*2.4
loft(pa,pb,sd,[(0,2.7,.75),(.01,2.95,.95),(.03,3.1,1.08),(.2,3.2,1.25),(.45,3.0,1.35),(.7,2.5,1.4),(1,2.3,1.4)],ST,3.4)
loft(pa,pb,sd,[(-.03,2.75,.6),(.05,2.8,.7)],DK,3.4)
for k in(.055,.40):
    t=(k-.03)/.17 if k<.2 else 0
    a,b=(3.12,1.12) if k<.2 else(3.06,1.345);loft(pa,pb,sd,[(k,a,b),(k+.006,a,b)],DK,3.4)
# thumb, pointing to the left under the hand, nearest the viewer
m=pa-sd*1.7+h*1.2-z*1.3;p=m-h*2.2-sd*1.5-z*1.0;q=p-h*2.4-sd*.5-z*.15;s=q-h*2.1+sd*.15+z*.05
finger([m,p,q,s],(sd*.35+z*.9).normalized(),.80)
# ---- light, camera
def area(loc,to,size,e,c=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=e;l.color=c
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
c0=V((4.4,-1.2,0))+f*3.1+r*0.9
area(c0-r*17+f*12+z*20,c0,9,5200,(1,.985,.96));area(c0+r*14-f*12+z*14,c0,12,900,(.86,.9,1));area(c0+f*20+z*13,c0+z*3,16,2000,(.93,.95,1),5)
area(c0-r*12-f*8+z*7,c0+r*5+z*4,3,420,(1,1,1),14)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(x for x in w.node_tree.nodes if x.type=='BACKGROUND');bg.inputs[0].default_value=(.86,.88,.93,1);bg.inputs[1].default_value=.55
cam=bpy.data.cameras.new('c');cam.lens=85;cam.sensor_fit='VERTICAL';cam.sensor_height=36;co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co
CD=float(sys.argv[6]) if len(sys.argv)>6 else 46
co.location=c0-f*CD*math.cos(el)+z*CD*math.sin(el);co.rotation_euler=(c0-co.location).to_track_quat('-Z','Y').to_euler();cam.shift_y=.128;cam.shift_x=.009
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=8;S.render.resolution_x=W;S.render.resolution_y=H;S.render.filepath=OUT;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.55
S.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
