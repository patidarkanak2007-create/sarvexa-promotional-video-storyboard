import sys;sys.path.insert(0,'/tmp/claude-0/s/524887824351/scratchpad/bl')
from lib import *
import numpy as np
from mathutils import Matrix,Quaternion
RB='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/Adults/Male_Adult_17/'
def tex_mat(name,part,skin):
    m=mat(name,(.8,.8,.8),0,.55,sss=.0);t=m.node_tree;p=P(m);L=t.links.new
    def im(n,cs=None):
        x=t.nodes.new('ShaderNodeTexImage');x.image=bpy.data.images.load(ROOT+'k3/tex/body.png' if (part,n)==('body','color') else RB+f'Textures/m022_{part}_{n}.tga');x.image.alpha_mode='NONE'
        if cs:x.image.colorspace_settings.name=cs
        return x
    c=im('color');L(c.outputs[0],p.inputs['Base Color']);n=im('normal','Non-Color');nm=t.nodes.new('ShaderNodeNormalMap');nm.inputs[0].default_value=.8;L(n.outputs[0],nm.inputs[1]);L(nm.outputs[0],p.inputs['Normal'])
    s=im('specular','Non-Color');r=t.nodes.new('ShaderNodeMapRange');L(s.outputs[0],r.inputs[0]);r.inputs[1].default_value=0;r.inputs[2].default_value=.5;r.inputs[3].default_value=.72;r.inputs[4].default_value=.38;L(r.outputs[0],p.inputs['Roughness'])
    if skin:p.inputs['Subsurface Weight'].default_value=.12;p.inputs['Subsurface Radius'].default_value=(.012,.005,.003)
    return m
class Kunal:
    def __init__(s,parent=None):
        b=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=RB+'Export/Male_Adult_17_facial.fbx');new=set(bpy.data.objects)-b
        s.arm=next(o for o in new if o.type=='ARMATURE');s.mesh=next(o for o in new if o.type=='MESH')
        for a in list(bpy.data.actions):bpy.data.actions.remove(a)
        s.mesh.data.materials[0]=tex_mat('kb','body',False);s.mesh.data.materials[1]=tex_mat('kh','head',True)
        s.mesh.data.polygons.foreach_set('use_smooth',[True]*len(s.mesh.data.polygons))
        sd=s.mesh.modifiers.new('sd','SUBSURF');sd.levels=0;sd.render_levels=1
        if s.mesh.data.shape_keys.animation_data:s.mesh.data.shape_keys.animation_data_clear()
        s.root=empty('kunal',parent=parent)
        for o in new:
            if o.parent is None:o.parent=s.root
        bpy.context.view_layer.update()
        z=np.load(ROOT+'k3/anim.npz');s.clip={};A=s.arm.matrix_world.copy();s.A=A;s.bones=list(s.arm.pose.bones);idx={b.name:i for i,b in enumerate(s.bones)};s.idx=idx
        s.rest=[(b.bone.parent.matrix_local.inverted()@b.bone.matrix_local if b.parent else b.bone.matrix_local.copy()) for b in s.bones]
        s.z=z;Ai=A.inverted();sc=A.to_scale()[0];s.sc=sc
        s.keys=s.mesh.data.shape_keys.key_blocks;s.Ai=Ai
    def load(s,n):
        if n in s.clip:return s.clip[n]
        M=s.z[n];nm=[x.rstrip() for x in s.z[n+'__names']];ix={x:i for i,x in enumerate(nm)};F=len(M);Q=np.zeros((F,len(s.bones),4),np.float32);T=np.zeros((F,3),np.float32)
        Ar=s.A.to_quaternion().inverted()
        for j,b in enumerate(s.bones):
            k=ix.get(b.name)
            if k is None:Q[:,j]=(1,0,0,0);continue
            pk=ix.get(b.parent.name) if b.parent else None;rr=s.rest[j].to_quaternion().inverted()
            for f in range(F):
                g=Matrix(M[f,k].tolist()).to_quaternion();l=(Matrix(M[f,pk].tolist()).to_quaternion().inverted()@g) if pk is not None else Ar@g
                q=rr@l;Q[f,j]=q if f==0 or np.dot(tuple(q),Q[f-1,j])>=0 else -q
        for f in range(F):T[f]=M[f,ix['Bip01 Pelvis'],:3,3]
        s.clip[n]=(Q,T);return s.clip[n]
    def sample(s,n,t):
        Q,T=s.load(n);x=max(0,min(len(Q)-1.001,t*30));i=int(x);f=x-i;return Q[i]*(1-f)+Q[i+1]*f,T[i]*(1-f)+T[i+1]*f
    def pose(s,layers,extra={}):
        """layers: [(clip, seconds, weight)]"""
        q=None;w0=0
        for n,t,w in layers:
            if w<=0:continue
            a,b=s.sample(n,t)
            if q is None:q=a*w;p=b*w
            else:
                sg=np.where((q*a).sum(1)<0,-1,1)[:,None];q=q+a*sg*w;p=p+b*w
            w0+=w
        q/=np.linalg.norm(q,axis=1,keepdims=True);p/=w0
        for j,b in enumerate(s.bones):
            b.rotation_mode='QUATERNION';r=Quaternion(q[j].tolist())
            if b.name in extra:r=r@extra[b.name]
            b.rotation_quaternion=r
            if not b.parent:
                loc=s.Ai@Vector(p.tolist());m=s.rest[j];b.location=m.inverted()@loc
    def aim(s,yaw,pitch,w=1):
        """turn neck+head by world-like angles in the character's own frame (yaw to his left, pitch up), radians"""
        Z=s.root.matrix_world.to_quaternion().to_matrix().to_4x4()
        for n,k in(('Neck',.4),('Head',.6)):
            bpy.context.view_layer.update();b=s.arm.pose.bones['Bip01 '+n];A=s.arm.matrix_world;W=A@b.matrix;R=Z@(Matrix.Rotation(yaw*k*w,4,'Z')@Matrix.Rotation(-pitch*k*w,4,'X'))@Z.inverted()
            q=(R@W).to_quaternion();loc=b.matrix.to_translation();b.matrix=Matrix.LocRotScale(loc,A.to_quaternion().inverted()@q,None)
    def face(s,**k):
        for b in s.keys:b.value=0
        for n,v in k.items():
            for b in s.keys:
                if b.name.split('_',2)[-1]==n or b.name.split('_',2)[-1] in(n+'Left',n+'Right'):
                    if b.name.startswith('AK'):b.value=max(0,min(1,v))
    def bone(s,n):bpy.context.view_layer.update();return s.arm.matrix_world@s.arm.pose.bones['Bip01 '+n].matrix
if __name__=='__main__':
    reset(420,760,14,100);world((.02,.03,.05),1);k=Kunal()
    area((-2.2,-1.5,2.2),(0,0,1.2),1,90,(.2,.45,1));area((2,1.2,2),(0,0,1.2),1,90,(.3,.85,1));area((.8,-3,2.2),(0,0,1.3),1.2,70)
    fl=plane(20,20,mat('f',(.03,.04,.06),0,.4));c=cam((0,-4.6,1.35),(0,0,.95),62)
    import itertools
    J=[('m_cell_phone_textmessage',3),('m_cell_phone_textmessage',9),('m_idle_angry_01',4),('m_idle_angry_01',9),('m_idle_yawn_01',3.5),('m_gestic_shrug_01',.9),('m_idle_look_around_01',2),('m_gestic_presentation_right_01',3),('m_gestic_presentation_right_01',7),('m_gestic_presentation_left_01',3),('m_gestic_presentation_left_01',7),('m_gestic_listen_excited_01',3),('m_gestic_talk_excited_01',4),('m_cheer_01',2),('m_gestic_thoughtful_01',5),('m_gestic_presentation_left_02',8)]
    for i,(n,t) in enumerate(J):
        k.pose([(n,t,1)]);k.face();shoot(f'{ROOT}k3/out/ch/{i:02d}.png');print('F',i,n,flush=True)
    print({n:tuple(round(x,2) for x in k.bone(n).translation) for n in('Head','R Hand','L Hand','Pelvis')})
