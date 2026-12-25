import sys;sys.path.insert(0,'/tmp/claude-0/s/524887824351/scratchpad/bl')
from shots2 import *
def helmet(parent=None):
    """hero object, ~2 units tall, centred at origin, faces -Y"""
    before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=ROOT+'assets/helmet/FlightHelmet.gltf');new=[o for o in bpy.data.objects if o not in before]
    r=empty('hel',parent=parent);piv=empty('piv',parent=r)
    import bmesh
    for o in list(new):
        if o.name.startswith('Hose'):bpy.data.objects.remove(o);new.remove(o);continue
        if o.type=='MESH':
            bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();seen=set();kill=[];mw=o.matrix_world.copy()
            for v0 in bm.verts:
                if v0.index in seen:continue
                st=[v0];isl=[];seen.add(v0.index)
                while st:
                    v=st.pop();isl.append(v)
                    for e in v.link_edges:
                        w=e.other_vert(v)
                        if w.index not in seen:seen.add(w.index);st.append(w)
                z=[(mw@v.co).z for v in isl]
                if min(z)<(.40 if o.name.startswith('Metal') else .30):kill+=isl
            print(o.name,len(kill),len(bm.verts));bmesh.ops.delete(bm,geom=kill,context='VERTS');bm.to_mesh(o.data);bm.free()
    for o in new:
        if o.parent is None:o.parent=piv
    bpy.context.view_layer.update();P_=[o.matrix_world@Vector(c) for o in new if o.type=='MESH' for c in o.bound_box];lo=[min(p[i] for p in P_) for i in range(3)];hi=[max(p[i] for p in P_) for i in range(3)]
    print('HELM',[o.name for o in new],lo,hi);s=2.0/(hi[2]-lo[2]);piv.scale=(s,)*3;piv.location=[-(lo[i]+hi[i])/2*s for i in range(3)];return r
def sky(st=1,rot=0,cam_st=1):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;n=w.node_tree;n.nodes.clear();N=n.nodes.new;L=n.links.new
    tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(rot));t=N('ShaderNodeTexEnvironment');t.image=bpy.data.images.load(ROOT+'assets/hdr/belfast_sunset_puresky.png');b=N('ShaderNodeBackground');hs=N('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=1.5;hs.inputs['Hue'].default_value=.51;o=N('ShaderNodeOutputWorld')
    L(tc.outputs['Generated'],mp.inputs[0]);L(mp.outputs[0],t.inputs[0]);L(t.outputs[0],hs.inputs['Color']);L(hs.outputs[0],b.inputs[0]);L(b.outputs[0],o.inputs[0]);b.inputs[1].default_value=st
def sprite(name,path,w,h,st,parent=None):
    p=plane(w,h,emitimg(name,path,st,True),parent=parent);p.name=name;p.rotation_euler=(math.pi/2,0,0);p.visible_shadow=False;p.visible_glossy=False;p.visible_diffuse=False;return p
def flat(m):  # sprites: no fresnel gloss
    for n in list(m.node_tree.nodes):
        if n.type=='FRESNEL':
            for l in list(n.outputs[0].links):sk=l.to_socket;m.node_tree.links.remove(l);sk.default_value=0
def site3d(N=96):
    sky(.9,115);bpy.context.scene.cycles.transparent_max_bounces=40;rnd=random.Random(11)
    H=helmet();key=area((-3.5,-5,3.5),(0,0,0),3,480,(1,.95,.9));area((4,2.5,2),(0,0,0),1.6,520,(1,.62,.3));area((-4,2,1),(0,0,0),2,260,(.6,.4,1))
    big=sprite('big',T+'big.png',7.6,1.995,1.05);big.location=(0,2.4,.35);flat(big.data.materials[0])
    cl=[]
    for i in range(46):
        y=rnd.uniform(-7,16);s=rnd.uniform(3,6.5)*(1+max(0,y)*.08);p=sprite(f'c{i}',T+f'cloud{i%4}.png',s*1.6,s,rnd.uniform(.85,1.1));flat(p.data.materials[0]);x=rnd.uniform(-1,1)*(5+abs(y)*.9);p.location=(x,y,-2.4-rnd.random()*1.2-.05*max(0,y)+(0 if y>1.5 else -.3));cl.append((p,x,y))
    c=cam((0,-9,0),(0,0,0),50,1.6)
    def at(i):
        t=i/24;a=eo((t+.12)/1.5);sc=ez((t-2.35)/1.0)
        H.location=(0,lerp(3.5,0,a),lerp(-4.2,-.08,a)+.05*math.sin(t*1.7));spin=lerp(-150,-18,eo((t+.1)/1.9))+ez((t-1.25)/1.0)*48-sc*62
        H.rotation_euler=(math.radians(4*math.sin(t*1.3)),0,math.radians(spin))
        for p,x,y in cl:p.location.y=y-t*1.1;p.location.x=x+t*.12
        look(c,lerp((0,-9.4+t*.35,.15),(.9,-3.7,.35),sc),lerp((0,0,.05),(.55,0,.12),sc),math.radians(sc*-5));c.data.dof.focus_distance=max(.5,(Vector(c.location)-Vector(H.location)).length-.75);big.location.z=.35+.35*eo((t-.3)/1)-.35
    return at,N
def bgstill(N=2):
    at0,_=site3d()
    def at(i):
        at0(44);bpy.data.objects['big'].scale=(.84,)*3
        for o in bpy.data.objects:
            if o.name.endswith('_low'):o.hide_render=(i==0)
    return at,2
def burst(N=98):   # the helmet leaves the laptop
    world((.004,.005,.022),1,(.035,.03,.085));studio_floor(.12);backdrop(1.6,9,1.5,26);bokeh(8.5,18,5);lights()
    r,lid,p=laptop(T+'av_bg.png');r.location.x=1.5;lid.rotation_euler[0]=math.radians(101);H=helmet();area((-2,-6,4),(1.6,-1.2,1.5),2,260,(1,.94,.9));area((5,-.5,3),(1.6,-1.2,1.5),1.4,380,(1,.6,.28));c=cam((0,-9,2),(0,0,1.2),46,.45);nofloor()
    glow=area((1.5,-.3,1.3),(1.5,-3,1),2.6,22,(.8,.55,.7),1.6);glow.visible_glossy=False
    def at(i):
        t=i/24;e=ez((t+.1)/1.55);k=ez((t+.3)/4);H.scale=(lerp(.42,.98,e),)*3;H.location=lerp((1.5,.02,1.28),(1.72,-1.75,1.55),e);H.location.z+=.04*math.sin(t*2);H.rotation_euler=(0,0,math.radians(lerp(-40,24,ez((t+.1)/2.4))+t*5))
        look(c,lerp((1.9,-7.4,2.2),(-.2,-10.0,1.95),k),lerp((1.35,-.6,1.35),(.5,-.8,1.3),k));c.data.dof.focus_distance=(Vector(c.location)-Vector(H.location)).length-.5
    return at,N
def orbstill(N=1):   # transparent helmet for the page textures
    sky(.9,115);H=helmet();area((-3.5,-5,3.5),(0,0,0),3,480,(1,.95,.9));area((4,2.5,2),(0,0,0),1.6,520,(1,.62,.3));cam((0,-9,.2),(0,0,0),110)
    def at(i):H.rotation_euler=(0,0,math.radians(24))
    return at,N
if __name__=='__main__':
    a=sys.argv[1:];name=a[0];pct=int(a[1]);spp=int(a[2]);fr=a[3]
    if name=='orbstill':reset(1400,1400,spp,pct,transparent=True)
    else:reset(1920,1080,spp,pct)
    at,N=globals()[name]()
    for m in bpy.data.materials:
        if not (m.name.startswith('scr') or m.name=='ms' or m.name.startswith('ps')):m.cycles.emission_sampling='NONE'
    os.makedirs(ROOT+'out/'+name,exist_ok=True);F=[i for i in range(N) if i%2==0 or i==N-1 or int(a[4])<=i<int(a[5])] if fr=='all' else [int(x) for x in fr.split(',')]
    for i in F:
        p=ROOT+f'out/{name}/{"t" if fr!="all" else ""}{i:04d}.png'
        if fr=='all' and os.path.exists(p):continue
        t=time.time();at(i);shoot(p);print('F',name,i,round(time.time()-t,1),flush=True)
