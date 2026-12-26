import numpy as np,soundfile as sf,subprocess,json,sys
from scipy.signal import butter,sosfiltfilt
from concurrent.futures import ProcessPoolExecutor
TP={'c':1.12,'e':1.14,'b':1.12,'t':1.12};W='cbecbetetet'
def aud(i,k=0):
  a,r=sf.read(f'tts/d{k}_{i}.wav');h=240;e=np.array([np.sqrt((a[j:j+h]**2).mean()) for j in range(0,len(a),h)]);q=np.where(e>.015)[0];a=a[max(0,q[0]*h-480):q[-1]*h+1200]
  o=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(r),'-ac','1','-i','-','-af',f'rubberband=tempo={TP[W[i]]}:formant=preserved','-f','f32le','-ar','48000','-'],input=a.astype('f4').tobytes(),capture_output=True).stdout
  return np.frombuffer(o,'f4')
def openn(x,fps=30):
  y=sosfiltfilt(butter(2,[350,1100],'band',fs=48000,output='sos'),x);n=int(len(x)/48000*fps)+1;s=48000//fps
  e=np.array([np.sqrt((y[max(0,int((j-.6)*s)):int((j+.8)*s)+1]**2).mean()+1e-9) for j in range(n)]);e=np.clip(20*np.log10(e/e.max())+28,0,28)/28;return e
def lip(c):
  a=np.load(f'tkp/{c}.npy')[:,0];i=np.arange(len(a));g=~np.isnan(a);a=np.interp(i,i[g],a[g]) if g.any() else a*0;b=np.array([1,2,1])/4;return np.convolve(a,b,'same'),g
def al(arg):
  i,c,lo,hi=arg;e=openn(aud(i));L,g=lip(c);T=len(e);v0=int(lo*24);v1=min(len(L)-3,int(hi*24));V=L[v0:v1];n=len(V)
  s=(V-np.percentile(V,8))/(np.percentile(V,95)-np.percentile(V,8)+.012);s=np.clip(s,0,1.1);G=np.where(g[v0:v1],0,.5)
  cost=(e[:,None]-s[None])**2+G # T x n
  # half-frame-free DP: step 0,1,2 (avg .8..), state step history penalised for freeze
  D=np.full((T,n,3),1e9);B=np.zeros((T,n,3),int);D[0,:,1]=cost[0];pen=[.05,0,.05];P=np.array([[9,.02,.3],[.0,0,.0],[.3,.02,.10]])
  for t in range(1,T):
    for st in range(3):
      pr=np.full((n,3),1e9);pr[st:]=D[t-1,:n-st];q=pr+P[:,st];k=q.argmin(1);D[t,:,st]=q[np.arange(n),k]+pen[st]+cost[t];B[t,:,st]=k
  en,st=np.unravel_index(D[-1].argmin(),(n,3));sc=D[-1].min()/T;path=[en]
  for t in range(T-1,0,-1):
    k=B[t,en,st];en-=st;st=k;path.append(en)
  p=np.array(path[::-1]);r=np.corrcoef(e,s[p])[0,1];return i,c,round(float(sc),3),round(float(r),2),round((p[0]+v0)/24,2),round((p[-1]+v0)/24,2),round(T/30,2),(p+v0).tolist()
C={0:[('10149181',2,31),('11194551',0,6)],2:[('10515023',2,16.3),('10515020',9,15),('10515026',9,15.5)],3:[('11194551',0,24)],5:[('10515020',9.2,15),('10515026',9,15.5),('10515023',2,16)],7:[('10515022',2,12.5),('10515013',0,9),('10515026',0,8),('10515020',9.2,15)],9:[('10515022',2,12.5),('10515013',0,9),('10515020',9.2,15),('10515023',2,16)],6:[('10271743',0,31),('10271738',0,20)],8:[('10271743',0,31),('10271738',0,20)],10:[('10271743',0,31),('10271738',0,20)]}
if __name__=='__main__':
  R=list(ProcessPoolExecutor(4).map(al,[(i,)+x for i in C for x in C[i]]));json.dump(R,open('al.json','w'))
  for r in sorted(R):print(*r[:7])
