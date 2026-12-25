import sys;sys.path.insert(0,'/tmp/claude-0/s/524887824351/scratchpad/bl')
from shots import *
def certmat():
    m=mat('paper',(.9,.9,.88),0,.5);t=m.node_tree;L=t.links.new;p=P(m)
    a=t.nodes.new('ShaderNodeTexImage');a.image=bpy.data.images.load(T+'cert.png');k=t.nodes.new('ShaderNodeTexImage');k.image=bpy.data.images.load(T+'certm.png');k.image.colorspace_settings.name='Non-Color'
    mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';L(k.outputs[0],mx.inputs[0]);L(a.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.95,.60,.17,1);L(mx.outputs[2],p.inputs['Base Color']);mm=t.nodes.new('ShaderNodeMath');mm.operation='MULTIPLY';mm.inputs[1].default_value=.72;L(k.outputs[0],mm.inputs[0]);L(mm.outputs[0],p.inputs['Metallic'])
    r=t.nodes.new('ShaderNodeMapRange');L(k.outputs[0],r.inputs[0]);r.inputs[3].default_value=.5;r.inputs[4].default_value=.24;L(r.outputs[0],p.inputs['Roughness'])
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=420;b=t.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.05;b.inputs['Distance'].default_value=.004;L(n.outputs[0],b.inputs['Height']);b2=t.nodes.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.5;b2.inputs['Distance'].default_value=.006;L(k.outputs[0],b2.inputs['Height']);L(b.outputs[0],b2.inputs['Normal']);L(b2.outputs[0],p.inputs['Normal'])
    return m
def certificate(parent=None):
    """framed certificate, stands upright facing -Y, centre at origin"""
    r=empty('cf',parent=parent);f=empty('ff',parent=r);f.rotation_euler=(math.pi/2,0,0)
    W,H=4.0,2.825;nv=mat('fr',(.006,.008,.06),0,.16,coat=1);gd=mat('gd',(.95,.60,.17),1,.2)
    s=slab(W+.5,H+.5,.16,.04,nv,.03,parent=f);s.location=(0,0,-.09)
    s=slab(W+.10,H+.10,.05,.02,gd,.012,parent=f);s.location=(0,0,-.012)
    p=plane(W,H,certmat(),parent=f);p.location=(0,0,.0155);return r
def cert(N=150):
    world((.16,.15,.2),1,(.012,.012,.045));studio_floor(.16);backdrop(.9,9,1,44);bokeh(8.5,18,9)
    c0=certificate();c0.location=(0,0,1.78);c0.rotation_euler=(math.radians(-5),0,0)
    area((-4,-6,5),(0,0,1.8),3.2,360,(1,.985,.965));area((5,-4,3),(0,0,1.6),2.2,150,(.92,.92,1));area((0,3,4),(0,0,2.5),3,260,(.45,.3,1),.5)
    sw=area((-5,-3.2,2.4),(0,0,1.8),1,62,(1,.88,.66),4);c=cam((0,-7,2),(0,0,1.8),62,1.2);nofloor()
    def at(i):
        t=i/24;k=ez(t/4.6);k2=t/(N/24)
        sw.location=(lerp(-6,6,ez((t-.2)/5)),-3.4,2.6);sw.rotation_euler=(Vector((0,0,1.8))-Vector(sw.location)).to_track_quat('-Z','Y').to_euler()
        look(c,lerp((-1.75,-2.35,1.15),(-1.5,-13.2,2.1),k),lerp((-.55,0,2.0),(-1.0,0,1.74),k),math.radians(lerp(4,0,k)));c.location.x-=k2*.5;c.data.dof.focus_distance=(Vector(c.location)-Vector((lerp(-.55,0,k),0,1.8))).length
    return at,N
def certf(N=1):
    at0,_=cert();c=bpy.context.scene.camera
    def at(i):
        at0(149);look(c,(0,-12.2,1.95),(0,0,1.76),0);c.data.dof.focus_distance=12.2;bpy.context.view_layer.update()
        from bpy_extras.object_utils import world_to_camera_view as wv
        q=[wv(bpy.context.scene,c,Vector((x,.0,1.78+z))) for x in(-2.0,2.0) for z in(-1.4125,1.4125)];print('F RECT',[(round(v.x*1920),round(1080-v.y*1080)) for v in q])
    return at,N
def hero2(N=120):
    world((.004,.005,.022),1,(.035,.03,.085));studio_floor(.12);backdrop(1.6,9,1.5,26);bokeh(8.5,18,5);lights()
    r,lid,p=laptop(T+'site.png');r.location.x=1.5;o=Orbit(seg=260,nring=6,nball=13);c=cam((0,-9,2),(0,0,1.2),46,.45);nofloor()
    glow=area((1.5,-.3,1.3),(1.5,-3,1),2.6,1,(.45,.3,1),1.6);glow.visible_glossy=False
    def at(i):
        t=i/24;k=ez(t/5.2);lid.rotation_euler[0]=math.radians(lerp(38,101,eo((t+.25)/1.7)));glow.data.energy=26*eo(t/1.6)
        e=ez((t-1.7)/2.0);s=lerp(.0001,.40,ez((t-.6)/1.1)) if e<=0 else lerp(.40,.60,e)
        o.root.scale=(s,)*3;o.root.location=lerp((1.92,.20,1.20),(1.95,-1.5,1.5),e);o.at(t*1.35+1,1)
        look(c,lerp((1.6,-10.6,2.8),(-.2,-10.0,1.95),k),lerp((.5,-.6,1.1),(.5,-.8,1.22),k));c.data.dof.focus_distance=(Vector(c.location)-Vector(o.root.location)).length if t>1.4 else 8.8
    return at,N
def devices2(N=80):
    world((.004,.005,.022),1,(.035,.03,.085));studio_floor(.12);backdrop(1.6,9,1.5,26);bokeh(8.5,18,5);lights();monitor(T+'av_full.png').location=(1.75,.5,0);ph_=phone(T+'av_ph.png');c=cam((0,-9,2),(0,0,2),44,.6);nofloor()
    def at(i):
        k=i/N;e=eo((i/24+.1)/1.3);ph_.location=lerp((5.4,-2.6,1.2),(3.15,-1.7,1.06),e);ph_.rotation_euler=(math.radians(86),0,math.radians(lerp(-70,-16,e)))
        look(c,lerp((-1.6,-9.6,2.6),(.5,-9.8,2.1),ez(k*.85+.08)),(.35,-.4,1.85));c.data.dof.focus_distance=9.2
    return at,N
def pay2(N=66):
    world((.004,.005,.022),1,(.035,.03,.085));studio_floor(.12);backdrop(1.6,9,1.5,26);bokeh(8.5,18,21);lights();area((1.6,-5,5),(1.6,0,1),3,120,(.8,.75,1))
    A=[phone(T+n+'.png',w=1.15) for n in('phstore','phpay','phok')];c=cam((0,-8,2),(0,0,1.4),44,.6);nofloor();X=[(.35,.1),(1.8,-.55),(3.38,.1)]
    def at(i):
        k=i/N;t=i/24
        for q,(p,(x,y)) in enumerate(zip(A,X)):
            e=eo((t-.28*q+.2)/.95);p.location=(x,y,lerp(-2.3,1.55,e)+.03*math.sin(t*1.8+q));p.rotation_euler=(math.radians(88),0,math.radians([14,0,-14][q]+lerp(50,0,e)))
        look(c,lerp((1.0,-9.2,2.2),(-.5,-8.8,1.8),ez(k*.85+.08)),(.4,-.2,1.6));c.data.dof.focus_distance=8.4
    return at,N
if __name__=='__main__':
    a=sys.argv[1:];name=a[0];pct=int(a[1]);spp=int(a[2]);fr=a[3]
    reset(1920,1080,spp,pct);at,N=globals()[name]()
    for m in bpy.data.materials:
        if not (m.name.startswith('scr') or m.name=='ms' or m.name.startswith('ps')):m.cycles.emission_sampling='NONE'
    os.makedirs(ROOT+'out/'+name,exist_ok=True);F=[i for i in range(N) if i%2==0 or i==N-1 or int(a[4])<=i<int(a[5])] if fr=='all' else [int(x) for x in fr.split(',')]
    for i in F:
        p=ROOT+f'out/{name}/{"t" if fr!="all" else ""}{i:04d}.png'
        if fr=='all' and os.path.exists(p):continue
        t=time.time();at(i);shoot(p);print('F',name,i,round(time.time()-t,1),flush=True)
