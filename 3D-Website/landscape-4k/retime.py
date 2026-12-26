import cv2,numpy as np,sys,os
from multiprocessing import Pool
def job(a):
    n,i,p,N=a;k=int(p);f=p-k;A=cv2.imread(f'out/{n}/{k:04d}.png')
    if f>.02:
        B=cv2.imread(f'out/{n}/{min(k+1,N-1):04d}.png');g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(A,B)];h,w=g[0].shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);u=d.calc(g[0],g[1],None);r=d.calc(g[1],g[0],None)
        a=cv2.remap(A,X-u[...,0]*f,Y-u[...,1]*f,cv2.INTER_CUBIC,borderMode=1).astype(np.float32);b=cv2.remap(B,X-r[...,0]*(1-f),Y-r[...,1]*(1-f),cv2.INTER_CUBIC,borderMode=1).astype(np.float32);A=(a*(1-f)+b*f).clip(0,255).astype(np.uint8)
    cv2.imwrite(f'out/{n}_r/{i:04d}.png',A)
if __name__=='__main__':
    cv2.setNumThreads(1);J=[]
    for q in sys.argv[1:]:
        n,N,M=q.split(':');N=int(N);M=int(M);os.makedirs(f'out/{n}_r',exist_ok=True);J+=[(n,i,i*(N-1)/(M-1),N) for i in range(M)]
    Pool(4).map(job,J)
