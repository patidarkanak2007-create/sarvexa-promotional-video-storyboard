import sys;sys.path.insert(0,'/tmp/claude-0/s/524887824351/scratchpad/bl')
from lib import *
import time
which=sys.argv[1]
if which=='orbit':
    s=reset(1080,1080,48,60);world((.006,.007,.03));o=Orbit(seg=360);o.at(1)
    area((-4,-4,4),(0,0,0),3,420,(.75,.6,1));area((4,1,3),(0,0,0),3,650,(.35,.3,1));area((0,-5,-3),(0,0,0),3,90,(1,.8,1));area((0,3,.5),(0,0,0),2,300,(.8,.3,1))
    cam((0,-8.6,.7),(0,0,0),66);t=time.time();shoot(ROOT+'tex/orb.png');print('T',time.time()-t)
else:
    fn=globals()[which];s=reset(800,800,64,100 if which!='x' else 50);world((.35,.33,.5),.55)
    r=fn();bg=mat('bg',(.62,.58,.80),0,.6)
    v=[];f=[]
    zf={'headphones':-.48,'bottle':-.58,'speaker':-.6,'watch':-1.02,'lamp':-.7}[which]
    n=20;pr=[(-6,zf)]+[(1.6+1.4*math.sin(a),zf+1.4-1.4*math.cos(a)) for a in [math.pi/2*k/n for k in range(n+1)]]+[(3,7)]
    for y,z in pr:v+=[(-8,y,z),(8,y,z)]
    f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pr)-1)];me=bpy.data.meshes.new('cyc');me.from_pydata(v,[],f);obj(me,'cyc',bg)
    r.rotation_euler=(0,0,math.radians({'headphones':38,'bottle':24,'speaker':0,'watch':28,'lamp':0}[which]))
    area((-3,-3,4),(0,0,0),2.5,260,(1,.97,1));area((3.5,-1,2),(0,0,0),2,120,(.7,.6,1));area((0,1.4,3.5),(0,0,0),1.2,90)
    cz={'headphones':.36,'bottle':.24,'speaker':0,'watch':-.1,'lamp':0}[which];cam((0,-6.4,cz+1.3),(0,0,cz),{'headphones':72,'bottle':80,'speaker':92,'watch':84,'lamp':88}[which])
    t=time.time();shoot(ROOT+f'tex/p_{which}.png');print('T',time.time()-t)
