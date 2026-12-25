import cv2,numpy as np,sys
def mid(a,b):
    g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(a,b)];h,w=g[0].shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);f=d.calc(g[0],g[1],None);r=d.calc(g[1],g[0],None)
    A=cv2.remap(a,X-f[...,0]*.5,Y-f[...,1]*.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);B=cv2.remap(b,X-r[...,0]*.5,Y-r[...,1]*.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return ((A+B)/2).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    import os,glob
    n=sys.argv[1];N=int(sys.argv[2])
    for i in range(1,N):
        p=f'out/{n}/{i:04d}.png'
        if not os.path.exists(p):
            a,b=[cv2.imread(f'out/{n}/{j:04d}.png') for j in(i-1,min(i+1,N-1))]
            cv2.imwrite(p,mid(a,b if b is not None else a))
