import soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly,lfilter
from scipy.linalg import solve_toeplitz
def F(x,sr=10000):
  x=lfilter([1,-.95],1,x)*np.hamming(len(x));r=np.correlate(x,x,'full')[len(x)-1:][:13];r[0]*=1.0001
  a=np.r_[1,-solve_toeplitz(r[:12],r[1:13])];z=np.roots(a);z=z[z.imag>0];f=np.angle(z)*sr/2/np.pi;b=-np.log(abs(z))*sr/np.pi
  return [int(v) for v in sorted(f[(b<500)&(f>200)])[:3]]
for s in sys.argv[1:]:
  f,a,b=s.split(',');x,sr=sf.read(f);x=resample_poly(x,10000,sr);a=float(a);b=float(b);o=[]
  for t in np.arange(a,b,.03):
    w=x[int(t*1e4):int(t*1e4)+300];e=20*np.log10(np.sqrt((w**2).mean())+1e-6);o.append(f'{t:.2f}:'+('-' if e<-38 else '/'.join(map(str,F(w)[:2]))))
  print(f,' '.join(o))
