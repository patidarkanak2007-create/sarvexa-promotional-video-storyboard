import sys,os,cv2,numpy as np
sys.path.insert(0,'py');from segs import S
cv2.setNumThreads(1);r=int(sys.argv[1]);only=sys.argv[2:]
V={};sess=None
def src(c):
    if c not in V:
        k=cv2.VideoCapture(f'ct/c{c}.mp4');V[c]=[]
        while 1:
            o,f=k.read()
            if not o:break
            V[c].append(f)
    return V[c]
def matte(c,R,i,q):
    global sess
    p=f'ct/up/m{c}_{i}.png'
    if os.path.exists(p):return cv2.imread(p,0)
    if sess is None:
        import onnxruntime as rt;o=rt.SessionOptions();o.intra_op_num_threads=4;o.enable_cpu_mem_arena=False;o.enable_mem_pattern=False;sess=rt.InferenceSession('models/bg.onnx',o)
    h,w=q.shape[:2];x=(cv2.resize(q,(1024,1024),interpolation=2)[:,:,::-1]/255.-[.485,.456,.406])/[.229,.224,.225]
    y=sess.run(None,{'input_image':x.transpose(2,0,1)[None].astype('f4')})[-1].squeeze()
    if y.min()<0 or y.max()>1:y=1/(1+np.exp(-y))
    y=(cv2.resize(y,(w*4,h*4),interpolation=2).clip(0,1)*255).astype('u1');cv2.imwrite(p,y);return y
k=0
for n,(c,R,A) in S.items():
    os.makedirs(f'w5/clip/{n}',exist_ok=True);a,b,x,y=R
    for t in range(int(np.ceil(A[0][0]*30-1e-6)),int(np.ceil(A[-1][0]*30))):
        k+=1
        if k%4!=r or (only and n not in only):continue
        out=f'w5/clip/{n}/{t}.jpg'
        if os.path.exists(out) and (n!='g' or os.path.exists(f'w5/clip/g/{t}.webp')):continue
        s=float(np.interp(t/30,[q[0] for q in A],[q[1] for q in A]))*24;i=int(s);f=s-i;F=src(c);L=len(F)-1
        g=lambda j:cv2.imread(f'ct/up/{c}_{a}_{b}_{j}.jpg');q0=F[min(i,L)][b:y,a:x];q1=F[min(i+1,L)][b:y,a:x]
        g0=cv2.cvtColor(q0,6);g1=cv2.cvtColor(q1,6);cut=np.abs(g0.astype(int)-g1).mean()>18;mk=n=='g'
        def al(j,I,q):return np.dstack([I,matte(c,R,j,q)]) if mk else I
        if f<.08 or f>.92 or cut:
            j=i+(f>.5);o=al(j,g(j),q1 if f>.5 else q0)
        else:
            D=cv2.DISOpticalFlow_create(1);fl=D.calc(g0,g1,None);bl=D.calc(g1,g0,None);h,w=g0.shape;H,Wd=h*4,w*4
            fl=cv2.resize(cv2.GaussianBlur(fl,(0,0),1.5),(Wd,H))*4;bl=cv2.resize(cv2.GaussianBlur(bl,(0,0),1.5),(Wd,H))*4
            X,Y=np.meshgrid(np.arange(Wd,dtype='f4'),np.arange(H,dtype='f4'))
            wp=lambda I,v,z:cv2.remap(I,X-v[...,0]*z,Y-v[...,1]*z,1,borderMode=cv2.BORDER_REPLICATE)
            # warped halves: use the nearer frame alone unless both agree
            I0=wp(al(i,g(i),q0),fl,f).astype('f4');I1=wp(al(i+1,g(i+1),q1),bl,1-f).astype('f4');o=(I0*(1-f)+I1*f).clip(0,255).astype('u1')
        cv2.imwrite(out,o[:,:,:3],[1,95])
        if mk:cv2.imwrite(f'w5/clip/g/{t}.webp',o,[64,92])
print('INTDONE',r,flush=True)
