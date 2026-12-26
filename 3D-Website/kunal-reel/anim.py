# bake every motion clip to per-frame world-space bone matrices (rest-relative), shared by all scenes
import sys;sys.path.insert(0,'/tmp/claude-0/s/524887824351/scratchpad/bl')
from lib import *
import numpy as np
out={};reset()
for f in sys.argv[1:]:
    b=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=f);new=set(bpy.data.objects)-b
    a=next(o for o in new if o.type=='ARMATURE' and 'Pelvis' in ' '.join(x.name for x in o.data.bones));n=f.split('/')[-1][:-8]
    r=a.animation_data.action.frame_range;N=int(r[1]-r[0])+1;names=[x.name for x in a.pose.bones];M=np.zeros((min(N,420),len(names),4,4),np.float32)
    for i in range(len(M)):
        bpy.context.scene.frame_set(int(r[0])+i)
        for j,p in enumerate(a.pose.bones):M[i,j]=a.matrix_world@p.matrix
    out[n]=M;out[n+'__names']=np.array(names);print('B',n,N,'root travel',np.ptp(M[:,0,:3,3],0).round(2),flush=True)
    for o in new:bpy.data.objects.remove(o)
np.savez(ROOT+'k3/anim.npz',**out)
