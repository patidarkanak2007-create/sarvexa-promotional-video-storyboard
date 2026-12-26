import json,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
SR=48000;N=45*SR;W=json.load(open('words.json'))
CUTS=[0,1.5,3,4.5,6.5,8,11,14,17,19.5,21,22.5,24,25.5,27.5,30,32.5,35,38.5,45]
open('cuts.txt','w').write(' '.join(map(str,CUTS)))
def load(f):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2);return a.copy()
db=lambda x:10**(x/20)
def put(b,a,t,g=1.):
    i=int(t*SR);j=0
    if i<0:j=-i;i=0
    n=min(len(a)-j,N-i);b[i:i+n]+=a[j:j+n]*g
# --- voice
P={'01':(2,.08),'02':(1,3.05),'03':(1,6.55),'04':(1,8.1),'05':(1,14.22),'06':(1,17.1),'08':(1,30.1),'09':(2,32.55),'10':(1,35.15),'11':(2,39.0)}
TX={'01':('hook','AI is changing the future of engineering.',[6]),'02':('cap','But one role sits right where AI meets the real world.',[]),'03':('hook','Do you know its name?',[]),
'04':('cap','These engineers work side by side with customers, and turn AI into working solutions.',[]),'05':('rev','Forward Deployed Engineer',[]),'06':('cap','Learn it with Decode Spark Coaching.',[]),
'08':('hook','Don’t just learn technology.',[]),'09':('hook','Learn to build solutions.',[2,3]),'10':('hook','So… are you ready to be part of it?',[]),'11':('none','Enquire now and start your FDE journey today',[])}
END={'09':2.0}
vo=np.zeros((N,2),'f4');lines=[]
def voice(a,sr,t,rms):
    a=resample_poly(a,SR,sr).astype('f4');k=int(.006*SR);a[:k]*=np.linspace(0,1,k);a[-k*2:]*=np.linspace(1,0,k*2)
    loud=np.sqrt(np.mean(a[abs(a)>.02]**2));put(vo,np.stack([a,a],1),t,db(rms)/loud)
R={'01':-17,'02':-19,'03':-18.5,'04':-18,'05':-15.5,'06':-17.5,'08':-18,'09':-16,'10':-17.5,'11':-15.5} # emotion arc kept in level too
for k,(tk,t) in P.items():
    f=f'vo/{tk}/{k}.wav';a,sr=sf.read(f);a=a[:int(END.get(k,99)*sr)];w=[q for q in W[f] if q[1]<END.get(k,99)];voice(a,sr,t,R[k])
    st,tx,hi=TX[k];tw=tx.split()
    if len(w)!=len(tw):print('MISMATCH',k,len(w),len(tw),w)
    ws=[{'w':x,'t':round(t+w[i][1],2)} for i,x in enumerate(tw)];e=t+w[-1][2];x=min([c for c in CUTS if c>=e-.05]+[45])
    L=dict(st=st,s=t,e=e,x=x,w=ws,hi=hi)
    if k=='04':
        L2=dict(L,w=ws[8:],s=ws[8]['t']);L.update(w=ws[:8],e=ws[8]['t'],x=ws[8]['t']-.05);lines+=[L,L2]
    else:lines.append(L)
# skills: split one energetic read at its pauses, each on its own cut
a,sr=sf.read('vo/1/07.wav');h=int(.01*sr);e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);q=e<.012
g=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        g.append((j-i,i,j));i=j
    i+=1
print('pauses',[(round(b/100,2),round(c/100,2)) for n,b,c in g if n>=6])
import os
SP=json.load(open('skills.json')) if os.path.exists('skills.json') else []
for n,((b,c),z,tx) in enumerate(zip(SP,[190,170,220,150,142,132],['Python','AI Agents','APIs','Automation','Cloud<br>Deployment','Real-World<br>Project Skills'])):
    t=CUTS[9+n]+.06;voice(a[int(b*sr):int(c*sr)],sr,t,-15.5);lines.append(dict(st='sk',s=t,e=t+c-b,x=CUTS[10+n],z=z,txt=tx,w=[]))
json.dump(dict(cuts=CUTS[:-1],lines=lines),open('timeline.json','w'),ensure_ascii=False)
hp=butter(2,85,'hp',fs=SR,output='sos');pr=butter(2,[2500,6500],'bp',fs=SR,output='sos');vo=sosfilt(hp,vo,axis=0);vo=vo+.22*sosfilt(pr,vo,axis=0)
env=lambda x,at,rl:x
def follow(x,at,rl):
    m=np.abs(x).max(1)[::48];o=np.zeros_like(m);v=0
    for i,s in enumerate(m):c=at if s>v else rl;v+=(s-v)*(1-np.exp(-1/c));o[i]=v
    return np.repeat(o,48)[:N]
ev=follow(vo,4,120);vo*=np.minimum(1,(db(-13)/np.maximum(ev,1e-5))**.45)[:,None]*db(3)
# --- music: restrained intro, full section enters exactly on the course reveal (14.0 s)
m=load('aud/m634.mp3');mu=np.zeros((N,2),'f4');f=int(.012*SR);A=m[int(2.24*SR):int(16.24*SR)+f].copy();A[-f:]*=np.linspace(1,0,f)[:,None];B=m[int(32.24*SR):int(63.3*SR)].copy();B[:f]*=np.linspace(0,1,f)[:,None]
put(mu,A,0,1.25);put(mu,B,14,.92);t=np.arange(N)/SR
swell=np.interp(t,[0,6.4,6.5,7.9,8,13.4,13.55,13.98,14,38.4,38.5,44.5,45],[1,1,.45,.45,.95,1.25,.5,.35,1,1,1.05,1.05,.0]);mu*=swell[:,None]
duck=1-.52*np.clip(follow(vo,25,260)/db(-17),0,1);mu*=duck[:,None]*db(-7.5)
# --- effects
fx=np.zeros((N,2),'f4');S=lambda i,t,v,al=None:None
def S(i,t,v,peak=False,maxd=None):
    a=load(f'aud/s{i}.mp3');a/=max(1e-3,abs(a).max())
    if maxd:n=int(maxd*SR);a=a[:n];k=min(len(a),int(.25*SR));a[-k:]*=np.linspace(1,0,k)[:,None]
    p=np.argmax(abs(a).max(1))/SR if peak else 0;put(fx,a,t-p,v)
S(1143,.02,.40,True,2);
for c in(1.5,4.5,11,32.5):S(1492,c,.16,True)
for c in(3,8,30,35):S(1490,c,.17,True)
S(2595,6.5,.10,False,.8);S(790,13.95,.34,True);S(788,13.99,.50,True,3);S(2350,17.05,.24,False,2)
for k in range(6):S(1489,CUTS[9+k],.14,True);S(3005,CUTS[9+k]+.05,.20)
S(1143,38.5,.42,True,2.5)
for k in range(3):S(3005,38.72+k*.12,.24)
S(788,39.12,.26,True,2);S(1486,44.95,.20,True)
x=vo+mu+fx;sf.write('mix_raw.wav',x,SR);sf.write('vo_only.wav',vo,SR);sf.write('bed_only.wav',mu+fx,SR)
def lufs(f):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr;return float(r[r.rindex('I:'):].split()[1])
g=-14-lufs('mix_raw.wav')
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','mix_raw.wav','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=0,aresample=48000,atrim=0:45,apad=whole_dur=45','-c:a','pcm_s16le','mix.wav'],check=True);l=lufs('mix.wav');g+=-14-l
print('LUFS',l,'gain',round(g,2))
