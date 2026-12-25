# full-frame upscale of the presenter shots, exact source frames only
import sys,os,cv2,torch,numpy as np
from spandrel import ModelLoader
torch.set_num_threads(1);cv2.setNumThreads(1);r=int(sys.argv[1]);m=ModelLoader().load_from_file('models/genm.pth').eval().model
J=[(c,i) for c,a,b in((1,1.0,6.25),(2,1.75,7.0),(5,.5,5.0),(7,.5,4.75)) for i in range(round(a*24),round(b*24)+1)][r::4]
V={}
for c,i in J:
    p=f'ct/up/{c}_full_{i}.jpg'
    if os.path.exists(p):continue
    if c not in V:
        k=cv2.VideoCapture(f'ct/c{c}.mp4');V[c]=[]
        while 1:
            o,f=k.read()
            if not o:break
            V[c].append(f)
    q=V[c][i];z=cv2.copyMakeBorder(q,8,8,8,8,cv2.BORDER_REFLECT)
    with torch.inference_mode():u=m(torch.from_numpy(z[:,:,::-1].copy()).permute(2,0,1)[None].float()/255)
    o=(u[0].clamp(0,1)*255).byte().permute(1,2,0).numpy()[32:-32,32:-32,::-1];o=cv2.addWeighted(o,.8,cv2.resize(q,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC),.2,0)
    cv2.imwrite(p+'.t.jpg',o,[1,95]);os.replace(p+'.t.jpg',p)
print('UP16',r,len(J),flush=True)
