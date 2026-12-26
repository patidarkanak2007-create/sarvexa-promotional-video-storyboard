import sys,soundfile as sf,numpy as np
def f0(a,sr):
    r=[]
    for i in range(0,len(a)-2048,480):
        x=a[i:i+2048]-a[i:i+2048].mean()
        if np.sqrt((x**2).mean())<.02:continue
        c=np.correlate(x,x,'full')[2047:];lo,hi=int(sr/300),int(sr/60);k=lo+np.argmax(c[lo:hi])
        if c[k]>.45*c[0]:r.append(sr/k)
    return np.median(r) if r else 0
if __name__=='__main__':
    for f in sys.argv[1:]:print(f,round(f0(*sf.read(f))),'Hz')
