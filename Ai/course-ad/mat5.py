import torch,sys,os,cv2,numpy as np
from PIL import Image
torch.set_num_threads(1);m=torch.jit.load('rvm.pth').eval()
S={'hat':('10515014',9.8,12.6,.2,.8),'wow2':('10149031',9.4,12.4,.2,.8),'think':('10149026',1,4,.18,.75),'p1':('10149028',.7,5,0,.64),'man':('10149177',4.5,8.8,.22,.85),'write':('11194546',8,10.4,.15,.8),'clap':('10149187',8,10.6,.15,.8),'thumb':('10149189',6.2,9,.15,.75),'wow':('10149031',.3,3.4,.2,.8),'yes':('10149025',12.5,15.4,.2,.8),'p3':('10149028',10,14.2,0,.64),'phone':('10149030',4,8,.15,.85),'end':('10149023',14,18.2,.2,.8)}
if __name__=='__main__':
 for k in sys.argv[1:]:
  c,a,b,x0,x1=S[k];os.makedirs(f'w5/v/{k}',exist_ok=True);v=cv2.VideoCapture(f'tk/{c}.mp4');v.set(1,int(a*24));r=[None]*4;W=v.get(3);F=[]
  for n in range(int((b-a)*24)):
    ok,x=v.read()
    if not ok:break
    x=x[:,int(x0*W):int(x1*W)];h=1440;x=cv2.resize(x,(int(x.shape[1]*h/x.shape[0])//2*2,h),interpolation=3);F.append(cv2.cvtColor(x,4))
  with torch.no_grad():
    for n,x in [(i,F[i]) for i in(3,2,1)]+list(enumerate(F)):
      t=torch.from_numpy(x).permute(2,0,1)[None].float()/255;fg,al,*r=m(t,*r,.28)
      im=torch.cat([fg,((al-.05)/.9).clamp(0,1)],1)[0].permute(1,2,0).clamp(0,1).mul(255).byte().numpy();Image.fromarray(im,'RGBA').save(f'w5/v/{k}/{n+1:04d}.webp',quality=90,method=1)
  print(k,len(F),x.shape,flush=True)
