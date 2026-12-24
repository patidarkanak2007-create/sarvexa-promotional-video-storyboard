import bpy,math,sys,os,numpy as np
from mathutils import noise,Vector as V
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from tl import *
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=S.collection
def lin(h): h=h.lstrip('#'); return tuple((int(h[i:i+2],16)/255)**2.2 for i in(0,2,4))+(1,)
nx,ny=1100,520; X=np.linspace(-8,22,nx); Y=-8+np.linspace(0,1,ny)**2.2*90; vs=[]
for y in Y:
  for x0 in X:
    x=x0*(1+max(0,y)*.05); d=max(0,min(1,(abs(y)-.3)/1.5))
    z=.05*noise.noise((x*.5,y*.8,0))+.03*noise.noise((x*2.2,y*3.2,3))+.014*noise.noise((x*7,y*9,5))+.006*noise.noise((x*18,y*22,7))
    vs.append((x,y,z*(.45+.55*d)+(.9*noise.noise((x*.05,y*.05,2))*min(1,max(0,(y-12)/20)))))
me=bpy.data.meshes.new('g'); me.from_pydata(vs,[],[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); g=bpy.data.objects.new('g',me); C.objects.link(g)
m=bpy.data.materials.new('s'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.86,.88,.93,1); b.inputs['Roughness'].default_value=.6; b.inputs['Sheen Weight'].default_value=.3
L=nt.links.new; tc=nt.nodes.new('ShaderNodeTexCoord'); t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=45; t.inputs['Detail'].default_value=8; bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.55; bu.inputs['Distance'].default_value=.02; L(tc.outputs['Object'],t.inputs['Vector']); L(t.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
cd=nt.nodes.new('ShaderNodeCameraData'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=15; mr.inputs[2].default_value=55; tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); L(cd.outputs['View Z Depth'],mr.inputs[0]); L(mr.outputs[0],mx.inputs[0]); L(b.outputs[0],mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); L(mx.outputs[0],nt.nodes['Material Output'].inputs[0]); me.materials.append(m)
def card(f,hpx,wpx,sc,basepx):
    img=bpy.data.images.load(f'{H}/{f}'); W_,H_=img.size; u=sc/PPU
    me=bpy.data.meshes.new('c'); z0=-(H_-basepx)*u; me.from_pydata([(0,0,z0),(W_*u,0,z0),(W_*u,0,z0+H_*u),(0,0,z0+H_*u)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); 
    for i,q in enumerate([(0,0),(1,0),(1,1),(0,1)]): uv.data[i].uv=q
    m=bpy.data.materials.new('c'); m.use_nodes=True; n=m.node_tree; t=n.nodes.new('ShaderNodeTexImage'); t.image=img; b=n.nodes['Principled BSDF']; n.links.new(t.outputs[0],b.inputs['Base Color']); n.links.new(t.outputs[1],b.inputs['Alpha']); me.materials.append(m); o=bpy.data.objects.new('c',me); C.objects.link(o); o.visible_camera=False; return o
A=card('santa.png',0,0,SS,S_BASE); B=card('sleigh.png',0,0,LS,L_BASE); B2=card('sleigh.png',0,0,LS,L_BASE); B2.location.y=.55
def sun(d,e,c,an): l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=lin(c)[:3]; l.angle=an; o=bpy.data.objects.new('s',l); C.objects.link(o); o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler()
sun((.75,-.42,-.42),3.6,'#ffc38a',.09)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=lin('#86a0e6'); W.node_tree.nodes['Background'].inputs[1].default_value=.62
c=bpy.data.cameras.new('c'); O=bpy.data.objects.new('c',c); C.objects.link(O); S.camera=O; c.sensor_fit='HORIZONTAL'; c.lens=36*14/(1080/PPU); O.rotation_euler=(math.pi/2,0,0)
CZ=2.7; c.shift_y=(BASEY-960)/1080-CZ/(1080/PPU)   # ground z=0,y=0 lands on BASEY
S.render.engine='CYCLES'; cy=S.cycles; cy.device='CPU'; cy.samples=20; cy.use_adaptive_sampling=True; cy.use_denoising=True; cy.max_bounces=3; cy.diffuse_bounces=2; S.render.film_transparent=True; S.render.use_persistent_data=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'
S.render.resolution_x=1080; S.render.resolution_y=1920; S.render.use_border=S.render.use_crop_to_border=True; S.render.border_min_x=0; S.render.border_max_x=1; S.render.border_min_y=0; S.render.border_max_y=GH/1920; S.render.image_settings.color_mode='RGBA'
import time
for a in sys.argv[1:]:
    f,pc,nb=(a.split(':')+['100','0'])[:3] if ':' in a else (a,'100','0'); f=int(f); nb=nb=='1'; S.render.resolution_percentage=int(pc); B.hide_render=B2.hide_render=nb
    p=f'{H}/g/{f:04d}{"n" if nb else ""}.png'
    if os.path.exists(p): continue
    q=f/30; O.location=((camx(q)+540)/PPU,-14,CZ); A.location.x=SANTAX/PPU; x=sleighx(q)/PPU; B.location.x=B2.location.x=x
    t0=time.time(); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('T',f,time.time()-t0,flush=True)
