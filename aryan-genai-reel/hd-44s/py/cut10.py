import json,subprocess as sp,os
from concurrent.futures import ThreadPoolExecutor
D=json.load(open('w10/data.json'));P=D['P'];al=sum(P,[])+[D['end']]
# (clip, start s, focus x 0-1); every source frame becomes one output frame (24 -> 30 fps), so motion stays smooth
C={(0,0):(41650,3.0,0.31),(0,1):(41642,.2,.45),(0,2):(41637,8.2,0.55),(0,3):(41650,2.3,0.33),
(1,0):(41642,2.4,0.5),(1,1):(41637,6.5,.6),(1,2):(41641,.2,.35),(1,3):(1728,3,.3),(1,4):(41641,4.6,0.5),(1,5):(41650,1.8,0.27),
(2,0):(153,0.3,0.24),(2,1):(41165,1,0.35),(2,3):(153,9.4,0.7),
(3,0):(153,8.6,0.22),(3,1):(153,1.6,.62),(3,2):(41642,6.2,0.45),(3,3):(41650,6.4,0.38),
(4,0):(4916,3,0.2),(4,1):(41641,2.8,0.5),(4,2):(261,5.2,0.5),
(5,0):(41637,1.9,0.6),(5,1):(41642,4.8,.35),(5,2):(28321,8,.35),(5,3):(28321,10.5,.35),(5,4):(28321,14,.35),(5,5):(1728,12.5,0.1),(5,6):(41645,4.5,.5),(5,7):(41650,4.2,0.3),
(6,0):(28321,17.5,0.45),(6,1):(41637,3,0.6),(6,2):(153,7.6,0.68),(6,3):(153,3.2,.62),(6,4):(153,10.0,0.22),
(7,0):(4916,0.1,0.18),(7,1):(41641,4,.5),(7,2):(1728,9,.3),
(8,0):(41641,1.6,.35),(8,1):(153,8.5,0.7),(8,2):(41165,9,0.35),(8,3):(261,4.6,.6)}
NIGHT={41650,41642,41645,41643,41637,41641,41640,41651,41647,41638}
ONLY=None
def job(it):
    (n,k),(c,t,x)=it
    if ONLY and (n,k) not in ONLY:return f'{n}_{k}',D['nf'][f'{n}_{k}']
    i=sum(len(p) for p in P[:n])+k;nf=int((al[i+1]-al[i])*30)+3;d=f'w10/clip/{n}_{k}';os.makedirs(d,exist_ok=True)
    g='curves=all=0/0 0.1/0.17 0.3/0.46 0.6/0.8 1/1,eq=saturation=1.12' if c in NIGHT else 'eq=contrast=1.07:saturation=1.14:brightness=0.015'
    if c==1728:g='eq=contrast=1.15:saturation=1.3:brightness=0.03'
    sp.run(['ffmpeg','-v','error','-y','-threads','2','-ss',str(t),'-i',f'hd/src/{c}.mp4','-frames:v',str(nf),'-fps_mode','passthrough','-vf',f'crop=1215:2160:{int((3840-1215)*x)}:0,{g},unsharp=5:5:0.5:5:5:0','-q:v','2',f'{d}/%d.jpg'],check=True)
    return f'{n}_{k}',len([f for f in os.listdir(d)]) if len(os.listdir(d))<=nf else nf
with ThreadPoolExecutor(3) as e:D['nf']=dict(e.map(job,C.items()))
json.dump(D,open('w10/data.json','w'),ensure_ascii=False);print(D['nf'])
