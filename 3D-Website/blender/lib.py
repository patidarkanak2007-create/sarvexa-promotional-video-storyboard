import bpy,math,random,sys,os
from mathutils import Vector,noise
ROOT='/tmp/claude-0/s/524887824351/scratchpad/'
C=bpy.context
def reset(w=1080,h=1920,spp=40,pct=75,transparent=False,threads=0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles
    c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.04
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST'
    c.max_bounces=6;c.transparent_max_bounces=8;c.transmission_bounces=5;c.glossy_bounces=3;c.diffuse_bounces=1
    c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=6
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=pct
    s.render.film_transparent=transparent;s.render.use_persistent_data=True;s.render.fps=24
    if threads:s.render.threads_mode='FIXED';s.render.threads=threads
    s.view_settings.view_transform='Khronos PBR Neutral'
    try:s.view_settings.look='None'
    except Exception as e:print(e)
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'
    return s
def world(col=(.004,.006,.02),st=1,env=None):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True
    b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    if not any(n.type=='OUTPUT_WORLD' for n in w.node_tree.nodes):w.node_tree.links.new(b.outputs[0],w.node_tree.nodes.new('ShaderNodeOutputWorld').inputs[0])
    b.inputs[0].default_value=(*col,1);b.inputs[1].default_value=st
    if env:
        t=w.node_tree;N=t.nodes.new;L=t.links.new;lp=N('ShaderNodeLightPath');b2=N('ShaderNodeBackground');b2.inputs[0].default_value=(*env,1);mx=N('ShaderNodeMixShader')
        L(lp.outputs['Is Camera Ray'],mx.inputs[0]);L(b2.outputs[0],mx.inputs[1]);L(b.outputs[0],mx.inputs[2]);L(mx.outputs[0],next(n for n in t.nodes if n.type=='OUTPUT_WORLD').inputs[0])
def mat(name,base=(.8,.8,.8),metal=0,rough=.4,trans=0,ior=1.45,coat=0,emit=None,es=0,sheen=0,alpha=1,aniso=0,sss=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');i=p.inputs
    i['Base Color'].default_value=(*base,1);i['Metallic'].default_value=metal;i['Roughness'].default_value=rough
    i['Transmission Weight'].default_value=trans;i['IOR'].default_value=ior;i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=.05
    i['Sheen Weight'].default_value=sheen;i['Alpha'].default_value=alpha;i['Subsurface Weight'].default_value=sss
    if emit:i['Emission Color'].default_value=(*emit,1);i['Emission Strength'].default_value=es
    m['p']=p.name;return m
def P(m):return m.node_tree.nodes[m['p']]
def emitimg(name,path,st=1,alpha=False,movie=None):
    """screen: emission image + thin gloss"""
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;n.nodes.clear();L=n.links.new
    t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(path);t.extension='EXTEND'
    e=n.nodes.new('ShaderNodeEmission');e.inputs[1].default_value=st;L(t.outputs[0],e.inputs[0])
    o=n.nodes.new('ShaderNodeOutputMaterial');out=e.outputs[0]
    g=n.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.08;g.inputs[0].default_value=(.6,.6,.7,1)
    f=n.nodes.new('ShaderNodeFresnel');f.inputs[0].default_value=1.35
    mx=n.nodes.new('ShaderNodeMixShader');L(f.outputs[0],mx.inputs[0]);L(out,mx.inputs[1]);L(g.outputs[0],mx.inputs[2]);out=mx.outputs[0]
    if alpha:
        tr=n.nodes.new('ShaderNodeBsdfTransparent');m2=n.nodes.new('ShaderNodeMixShader');L(t.outputs[1],m2.inputs[0]);L(tr.outputs[0],m2.inputs[1]);L(out,m2.inputs[2]);out=m2.outputs[0]
    L(out,o.inputs[0]);return m
def obj(me,name,m=None,parent=None,smooth=True):
    o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o)
    if m:me.materials.append(m)
    if parent:o.parent=parent
    if smooth and hasattr(me,'polygons'):me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def empty(name='e',loc=(0,0,0),parent=None):
    o=bpy.data.objects.new(name,None);bpy.context.scene.collection.objects.link(o);o.location=loc;o.parent=parent;return o
def rrect(w,h,r,n=10):
    pts=[]
    for cx,cy,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(n+1):
            t=math.radians(a+90*k/n);pts.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return pts
def slab(w,h,d,r,m,bev=.01,name='slab',parent=None,segs=4):
    """rounded slab in XY, thickness along Z, centred"""
    pts=rrect(w,h,r);N=len(pts);v=[(x,y,-d/2) for x,y in pts]+[(x,y,d/2) for x,y in pts]
    f=[tuple(range(N))[::-1],tuple(range(N,2*N))]+[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)]
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);o=obj(me,name,m,parent,False)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=segs;b.limit_method='ANGLE';b.angle_limit=math.radians(50)
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        w_=o.modifiers.new('wn','WEIGHTED_NORMAL');w_.keep_sharp=False
    return o
def plane(w,h,m,name='pl',parent=None,r=0):
    """UV-mapped (rounded) plane in XY facing +Z"""
    pts=rrect(w,h,max(r,1e-4),8 if r else 1);me=bpy.data.meshes.new(name);me.from_pydata([(x,y,0) for x,y in pts],[],[tuple(range(len(pts)))])
    uv=me.uv_layers.new();
    for l in me.loops:
        x,y=pts[l.vertex_index];uv.data[l.index].uv=(x/w+.5,y/h+.5)
    return obj(me,name,m,parent,False)
def lathe(prof,m,name='lathe',seg=96,parent=None):
    v=[];f=[];n=len(prof)
    for s in range(seg):
        a=2*math.pi*s/seg;v+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
    for s in range(seg):
        t=(s+1)%seg;f+=[(s*n+k,t*n+k,t*n+k+1,s*n+k+1) for k in range(n-1)]
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);o=obj(me,name,m,parent);
    w=o.modifiers.new('w','WELD');w.merge_threshold=1e-5
    e=o.modifiers.new('es','EDGE_SPLIT');e.split_angle=math.radians(40);return o
def sphere(r,m,loc=(0,0,0),parent=None,seg=64,name='sp'):
    n=seg//2;prof=[(max(1e-6,r*math.sin(math.pi*k/n)),-r*math.cos(math.pi*k/n)) for k in range(n+1)]
    o=lathe(prof,m,name,seg,parent);o.modifiers.remove(o.modifiers['es']);o.location=loc;return o
def curve(pts,r,m,name='cv',cyc=False,parent=None,res=6):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=res
    s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_cyclic_u=cyc;c.materials.append(m);o=bpy.data.objects.new(name,c);bpy.context.scene.collection.objects.link(o);o.parent=parent;return o
def area(loc,to,size,power,col=(1,1,1),sy=None,name='a',vis=True):
    l=bpy.data.lights.new(name,'AREA');l.energy=power;l.color=col;l.size=size
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new(name,l);bpy.context.scene.collection.objects.link(o);o.location=loc
    o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
def cam(loc,to,lens=50,fstop=None,focus=None):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='HORIZONTAL';o=bpy.data.objects.new('c',c);bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o
    look(o,loc,to)
    if fstop:c.dof.use_dof=True;c.dof.aperture_fstop=fstop;c.dof.focus_distance=focus or (Vector(to)-Vector(loc)).length
    return o
def look(o,loc,to,roll=0):
    o.location=loc;q=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y')
    from mathutils import Quaternion
    o.rotation_euler=(q@Quaternion((0,0,1),roll)).to_euler()
def ez(t):t=max(0,min(1,t));return t*t*t*(t*(6*t-15)+10)
def eo(t):t=max(0,min(1,t));return 1-(1-t)**4
def lerp(a,b,t):
    return tuple(x+(y-x)*t for x,y in zip(a,b)) if hasattr(a,'__len__') else a+(b-a)*t
def shoot(path):
    s=bpy.context.scene;s.render.filepath=path;bpy.ops.render.render(write_still=True)

# ---------- hero planet ----------
def planet(parent=None,seg=360,scale=1):
    n=seg//2;v=[];f=[]
    def bump(d):
        x,y,z=d;p=Vector(d)
        # organic bulk + creases radiating from the +Y-ish pole facing camera (-Y)
        a=math.atan2(z,x);r=math.sqrt(x*x+z*z)
        w=noise.noise(p*1.5+Vector((3,1,7)))*1.6
        rid=abs(math.sin(a*9+w*2.4+noise.noise(p*3)*1.1+r*1.2))**.55
        rid2=abs(math.sin(a*23+w*4+r*2.5))**.6
        k=min(1,r*1.7)*(1 if y<.9 else .3)
        return 1+.10*noise.noise(p*1.05+Vector((9,2,4)))+.055*k*(rid-.6)+.016*k*(rid2-.6)
    for i in range(n+1):
        th=math.pi*i/n
        for j in range(seg):
            ph=2*math.pi*j/seg;d=(math.sin(th)*math.cos(ph),-math.cos(th),math.sin(th)*math.sin(ph));b=bump(d);v.append(tuple(c*b*scale for c in d))
    for i in range(n):
        for j in range(seg):
            q=(j+1)%seg;f.append((i*seg+j,(i+1)*seg+j,(i+1)*seg+q,i*seg+q))
    me=bpy.data.meshes.new('planet');me.from_pydata(v,[],f)
    m=mat('planet',(.23,.05,.78),0,.27,coat=.9,sheen=.4);t=m.node_tree;N=t.nodes.new;L=t.links.new;p=P(m)
    geo=N('ShaderNodeNewGeometry');ramp=N('ShaderNodeValToRGB');mr=N('ShaderNodeMapRange')
    # colour from radius: valleys navy, ridges violet/lilac
    tc=N('ShaderNodeTexCoord');vl=N('ShaderNodeVectorMath');vl.operation='LENGTH';L(tc.outputs['Object'],vl.inputs[0]);L(vl.outputs['Value'],mr.inputs[0])
    mr.inputs[1].default_value=.93*scale;mr.inputs[2].default_value=1.055*scale;L(mr.outputs[0],ramp.inputs[0])
    e=ramp.color_ramp.elements;e[0].color=(.012,.012,.16,1);e[0].position=0;e[1].color=(.80,.55,1,1);e[1].position=1
    x=e.new(.4);x.color=(.13,.03,.62,1);x=e.new(.72);x.color=(.42,.12,.95,1)
    L(ramp.outputs[0],p.inputs['Base Color'])
    lw=N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;er=N('ShaderNodeValToRGB');L(lw.outputs['Facing'],er.inputs[0])
    er.color_ramp.elements[0].color=(.02,.005,.07,1);er.color_ramp.elements[1].color=(.5,.35,1,1);er.color_ramp.elements[0].position=.35
    L(er.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=.9
    return obj(me,'planet',m,parent)
class Orbit:
    """planet + rings + chrome/glass balls"""
    def __init__(s,parent=None,seg=360,nring=7,nball=15):
        s.root=empty('orbit',parent=parent);s.pl=planet(s.root,seg)
        s.tilt=empty('tilt',parent=s.root);s.tilt.rotation_euler=(math.radians(13),math.radians(-17),0)
        thread=mat('thread',(.75,.6,1),.9,.18,emit=(.42,.22,1),es=.9)
        chrome=mat('chrome',(.92,.9,1),1,.03);glass=mat('glass',(.93,.9,1),0,.0,trans=1,ior=1.47)
        violet=mat('violetm',(.28,.08,.85),1,.12);spark=mat('spark',(1,.24,.0),0,.3,emit=(1,.2,.0),es=5)
        rnd=random.Random(5);s.b=[]
        for k in range(nring):
            r=1.62+.105*k
            curve([(r*math.cos(a),r*math.sin(a),.03*math.sin(a*2+k)) for a in [2*math.pi*i/200 for i in range(200)]],.0045,thread,'ring',True,s.tilt,2)
        ms=[glass,chrome,glass,violet,chrome]
        for k in range(nball):
            R=1.62+.105*(k*3%nring);z=.075+.05*rnd.random()
            if k==7:m=spark;z=.06
            else:m=ms[k%5]
            s.b.append((sphere(z,m,parent=s.tilt,seg=40),R,2*math.pi*k/nball+rnd.random()*.3,.75+.35*rnd.random(),k%nring))
    def at(s,t,spread=1):
        s.pl.rotation_euler=(.1*math.sin(t*.7),t*.35,0)
        for o,R,a,sp,k in s.b:
            q=a+t*sp;r=R*spread;o.location=(r*math.cos(q),r*math.sin(q),.03*math.sin(q*2+k))

# ---------- products ----------
def headphones(parent=None,body=(.035,.03,.10),accent=(.36,.16,.95)):
    root=empty('hp',parent=parent)
    shell=mat('shell',body,.0,.32,coat=.6);metal=mat('hm',(.72,.70,.80),1,.2);cush=mat('cush',(.02,.018,.035),0,.75,sheen=.5);acc=mat('acc',accent,.85,.2)
    N=60;arc=[(1.0*math.sin(a)*1.0,0,.28+1.02*math.cos(a)) for a in [math.radians(-88+176*i/N) for i in range(N+1)]]
    c=curve(arc,.02,metal,'band',parent=root);
    # padded band as swept slab
    v=[];f=[];sec=[(.13*math.cos(t),.045*math.sin(t)) for t in [2*math.pi*k/20 for k in range(20)]]
    A=[math.radians(-62+124*i/N) for i in range(N+1)]
    for i,a in enumerate(A):
        q=min(1,min(i,N-i)/5+.05)**.5
        for y,rr in sec:
            R=1.02+rr*q;v.append((R*math.sin(a),y*q,.28+R*math.cos(a)))
    M=20
    for i in range(N):
        for k in range(M):f.append((i*M+k,i*M+(k+1)%M,(i+1)*M+(k+1)%M,(i+1)*M+k))
    me=bpy.data.meshes.new('pad');me.from_pydata(v,[],f);obj(me,'pad',shell,root)
    for sx in(-1,1):
        cup=empty('cup',(sx*1.0,0,.02),root);cup.rotation_euler=(0,sx*math.radians(90),0)
        # lathe z axis -> outward
        lathe([(0.0001,.20),(.30,.20),(.355,.185),(.40,.14),(.415,.08),(.415,-.0),(.40,-.03),(0.0001,-.03)],shell,'c',parent=cup)
        lathe([(.302,.196),(.302,.207),(.325,.207),(.335,.194)],metal,'rg',parent=cup)
        lathe([(0.0001,.203),(.16,.203),(.17,.198)],acc,'d',parent=cup)
        cu=lathe([(.24+.0,-.03)]+[(.315+.105*math.cos(t),-.12+.10*math.sin(t)) for t in [math.pi*k/16*2 for k in range(17)]],cush,'cu',parent=cup)
        for o in cup.children:o.scale=(1.18,.94,1)
        curve([(sx*1.03,-.0,.55),(sx*1.055,0,.42),(sx*1.06,0,.3)],.035,metal,'arm',parent=root)
    return root
def bottle(parent=None):
    r=empty('bt',parent=parent);g=mat('bg',(.62,.45,1),0,.02,trans=1,ior=1.45);liq=mat('lq',(.30,.08,.85),0,.05,trans=.75,ior=1.33);cap=mat('cap',(.05,.04,.12),1,.22);gold=mat('gd',(.75,.72,.85),1,.15)
    slab(.9,1.15,.5,.12,g,.05,parent=r).rotation_euler=(math.pi/2,0,0);s=slab(.74,.8,.34,.08,liq,.03,parent=r);s.rotation_euler=(math.pi/2,0,0);s.location=(0,0,-.1)
    lathe([(.0001,.57),(.15,.57),(.15,.68),(.0001,.68)],gold,parent=r);lathe([(.0001,.68),(.235,.68),(.24,.7),(.24,1.03),(.22,1.06),(.0001,1.06)],cap,parent=r);return r
def speaker(parent=None):
    r=empty('sk',parent=parent);fab=mat('fab',(.10,.05,.32),0,.9,sheen=1);top=mat('tp',(.03,.03,.06),0,.08,coat=1);led=mat('led',(.4,.2,1),emit=(.45,.2,1),es=8)
    t=fab.node_tree;w=t.nodes.new('ShaderNodeTexVoronoi');w.inputs['Scale'].default_value=70;b=t.nodes.new('ShaderNodeBump');b.inputs[0].default_value=.5;t.links.new(w.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],P(fab).inputs['Normal'])
    lathe([(.0001,-.6),(.46,-.6),(.56,-.55),(.62,-.4),(.62,.35),(.57,.5),(.5,.55)],fab,parent=r);lathe([(.5,.55),(.49,.565),(.0001,.565)],top,parent=r);lathe([(.50,.553),(.515,.565),(.525,.548)],led,parent=r);return r
def watch(parent=None):
    r=empty('wt',parent=parent);case=mat('cs',(.62,.60,.70),1,.18);gl=mat('gl',(.005,.005,.02),0,.03,coat=1);band=mat('bd',(.17,.07,.55),0,.55);dial=emitimg('dl',ROOT+'tex/dial.png',1.3)
    q=empty('q',parent=r);q.rotation_euler=(math.pi/2,0,0)
    slab(.86,1.0,.2,.24,case,.05,parent=q);s=slab(.80,.94,.05,.21,gl,.02,parent=q);s.location=(0,0,.1);p=plane(.70,.84,dial,parent=q,r=.17);p.location=(0,0,.1275)
    lathe([(.0001,0),(.07,0),(.075,.02),(.075,.07),(.0001,.08)],case,parent=q).matrix_local=__import__('mathutils').Matrix.Translation((.43,.18,0))@__import__('mathutils').Matrix.Rotation(math.pi/2,4,'Y')
    for sg in(1,-1):
        v=[];f=[];n=24
        for i in range(n+1):
            a=i/n;y=sg*(.47+.62*math.sin(a*1.25));z=-.02-.85*(1-math.cos(a*1.6));w=.33-.05*a
            for x,dz in((-w,0),(-w+.03,.04),(w-.03,.04),(w,0),(w-.03,-.04),(-w+.03,-.04)):v.append((x,y,z+dz))
        for i in range(n):
            for k in range(6):f.append((i*6+k,i*6+(k+1)%6,i*6+6+(k+1)%6,i*6+6+k))
        me=bpy.data.meshes.new('b');me.from_pydata(v,[],f);obj(me,'b',band,q)
    return r
def lamp(parent=None):
    r=empty('lp',parent=parent);m=mat('lm',(.05,.035,.14),.3,.35,coat=.4);gl=mat('lg',(1,.85,.7),emit=(1,.62,.35),es=9);br=mat('br',(.7,.68,.78),1,.2)
    lathe([(.0001,-.7),(.36,-.7),(.38,-.68),(.38,-.64),(.36,-.62),(.0001,-.62)],m,parent=r);lathe([(.02,-.62),(.02,.35)],br,parent=r)
    lathe([(.0001,.62),(.1,.62),(.3,.54),(.48,.36),(.56,.12),(.545,.12),(.46,.34),(.28,.52),(.0001,.59)],m,parent=r);sphere(.15,gl,(0,0,.24),r);return r
