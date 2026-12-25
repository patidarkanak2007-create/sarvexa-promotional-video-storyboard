import sys,os,cv2,numpy as np,torch,glob
sys.path.insert(0,'py');from segs import S
from spandrel import ModelLoader
torch.set_num_threads(1);cv2.setNumThreads(1);r=int(sys.argv[1]);NP=4
m=ModelLoader().load_from_file('models/genm.pth').eval().model
def frames(n):
    c,R,A=S[n];t=np.arange(int(np.ceil(A[0][0]*30-1e-6)),int(np.ceil(A[-1][0]*30)))
    s=np.interp(t/30,[a[0] for a in A],[a[1] for a in A])*24;return c,R,t,s
jobs=[]
for n in S:
    c,R,t,s=frames(n);jobs+=[(c,R,i) for i in sorted(set(np.floor(s).astype(int))|set(np.floor(s).astype(int)+1))]
jobs=sorted(set(jobs))[r::NP];V={}
def src(c):
    if c not in V:
        k=cv2.VideoCapture(f'ct/c{c}.mp4');V[c]=[];
        while 1:
            o,f=k.read()
            if not o:break
            V[c].append(f)
    return V[c]
for c,(a,b,x,y),i in jobs:
    p=f'ct/up/{c}_{a}_{b}_{i}.jpg'
    if os.path.exists(p):continue
    F=src(c);q=F[min(i,len(F)-1)][b:y,a:x]
    if c==10:o=cv2.resize(q,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
    else:
        z=cv2.copyMakeBorder(q,8,8,8,8,cv2.BORDER_REFLECT)
        with torch.inference_mode():u=m(torch.from_numpy(z[:,:,::-1].copy()).permute(2,0,1)[None].float()/255)
        o=(u[0].clamp(0,1)*255).byte().permute(1,2,0).numpy()[32:-32,32:-32,::-1]
        o=cv2.addWeighted(o,.8,cv2.resize(q,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC),.2,0) # keep some real texture
    cv2.imwrite(p+'.t.jpg',o,[1,96]);os.replace(p+'.t.jpg',p)
print('UPDONE',r,len(jobs),flush=True)
