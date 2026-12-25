import torch,cv2,numpy as np,glob,sys,time,os
from spandrel import ModelLoader
torch.set_num_threads(4)
m=ModelLoader().load_from_file('models/esr.pth').eval().model
U=glob.glob('/root/.claude/uploads/*/')[0]
def up(i,T=192,P=12):
    h,w=i.shape[:2];x=torch.from_numpy(i[:,:,::-1].copy()).permute(2,0,1)[None].float()/255;o=np.zeros((h*4,w*4,3),'u1')
    x=torch.nn.functional.pad(x,(P,P,P,P),mode='reflect')
    for y in range(0,h,T):
        for z in range(0,w,T):
            a,b=min(T,h-y),min(T,w-z)
            with torch.inference_mode():r=m(x[:,:,y:y+a+2*P,z:z+b+2*P])[0,:,P*4:(P+a)*4,P*4:(P+b)*4]
            o[y*4:(y+a)*4,z*4:(z+b)*4]=(r.clamp(0,1)*255).byte().permute(1,2,0).numpy()[:,:,::-1]
    return o
# name: (file, x0,y0,x1,y1)
J=dict(man=('685ec508',440,0,1024,764),gownc=('564f728d',780,200,1130,580),desk=('cfe8a1d4',380,0,1400,860),edit=('6a0c5f2d',300,0,1024,700),wave=('50e95611',330,130,1290,620),art=('cfe8a1d4',441,282,841,586),hero=('69e2fe31',984,96,1500,398),por=('07db04f5',884,146,1272,684),por2=('07db04f5',1298,145,1494,409),por3=('07db04f5',1298,434,1494,686),src=('07db04f5',206,212,430,578),
 prism=('b1a8fdf9',0,0,640,360),gown=('564f728d',675,0,1130,768),sil=('50e95611',945,205,1205,478),galaxy=('feff04fa',508,8,772,262),shades=('feff04fa',364,82,486,250),flame=('1ad1d429',348,192,482,328),
 mount=('abf95852',1100,125,1216,236),canyon=('abf95852',1233,92,1384,216),flower=('abf95852',1405,62,1529,196),neb=('abf95852',1233,222,1384,334),lake=('abf95852',1405,206,1529,330),smoke=('abf95852',1233,352,1384,462),f5=('abf95852',1320,585,1518,790),sketch=('69e2fe31',178,28,538,270))
for n in (sys.argv[1:] or J):
    f,a,b,c,d=J[n];t=time.time();i=cv2.imread(U+f+'-image.jpg')[b:d,a:c];cv2.imwrite(f'www/img/{n}.png',up(i));print(n,i.shape,round(time.time()-t),flush=True)
