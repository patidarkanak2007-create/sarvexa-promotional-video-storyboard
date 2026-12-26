import json,os,subprocess,numpy as np
src=open('mix.py').read();src2=open('mix2.py').read();KK=[1.06]*6+[1.0,1.06]
L=['AI seekhna hai? Toh Decode Spark aao!','Seekho AI Agents, RAG, aur Evals!','Sirf theory nahi, practical projects banao!','Classroom mein seekho, ya live online!','Saath mein certificate, aur 100% job support!','Fees ₹35,000, aur uspar 90% OFF!','Final price jaanna hai? Comment karo “A I”!','Ya abhi call karo! Decode Spark! AI seekho, aage badho!']
R=[[.1,.36,.8,1.52,1.66,2.02,2.4],[.02,.86,1.1,2.0,2.74,2.92],[.06,.54,.92,1.6,2.1,2.6],[.1,.6,.78,1.36,1.52,2.08],[.1,.42,.62,1.6,1.8,2.6,2.88],[.18,.5,1.72,1.92,2.46,3.05],[.16,.64,.96,1.4,2.2,2.55,3.04,3.35],[.1,.3,.72,1.0,1.54,1.92,2.74,3.08,3.64,3.95]]
R[1]=[.02,.86,1.1,2.0,2.74,2.92]
E=[2.85,3.6,3.12,2.66,3.45,3.55,3.88,4.45];txt=[l.split() for l in L]
for i in range(8):assert len(R[i])==len(txt[i]),(i,len(R[i]),len(txt[i]))
L[6]=L[6].replace('A I','AI')
t=.08;ln=[];w=[]
for i in range(8):
  K=KK[i];o=t-R[i][0]/K;w.append([round(o+x/K,3) for x in R[i]]);e=o+E[i]/K;ln.append(dict(i=i,t=round(t,3),o=o,e=round(e,3),txt=L[i]));t=e+(.1 if i<7 else 0)
# page expects fixed word slots
W=json.loads(json.dumps(w));W[1]=[w[1][0],w[1][1],0,w[1][3],0,w[1][4]];W[5]=[w[5][0],w[5][1],0,w[5][1]+.75/1.06,w[5][2],w[5][3],w[5][4]]
c0=[0,w[0][3],w[1][0],w[2][0],w[2][3],w[3][0],w[3][3],w[4][0],w[4][3]+.12,w[5][0],w[6][0],w[6][4],w[7][0],w[7][4]]
nm='think p1 type write man class online p3 yes wow clap thumb phone end'.split();N_=int((t+2.1)*30);c=[max(0,round((x-.07)*30)) for x in c0]+[N_]
sh=[dict(n=n,a=c[i],b=c[i+1]) for i,n in enumerate(nm)];T={s['n']:s['a']/30 for s in sh};D=N_/30
cnt={n:len(os.listdir(f'w5/v/{n}')) for n in nm};print(D,cnt);print({s['n']:round((s['b']-s['a'])/30,2) for s in sh})
exec(src[:src.index("m=rd(")].replace("D=70",f"D={D}"));N=N_*1600;exec(src[src.index("X=np.zeros"):src.index("boom(.1,.35)")]);V=np.zeros((N,2),'f4')
for l in ln:
  i=l['i'];K=KK[i];o=subprocess.run(['ffmpeg','-v','error','-i',f'tts/a0_{i}.wav','-af',f'atrim=0:{E[i]},afade=t=out:st={E[i]-.06}:d=0.06,rubberband=tempo={K},highpass=f=90,equalizer=f=3500:t=q:w=1:g=3,equalizer=f=9000:t=q:w=.8:g=2,acompressor=threshold=-20dB:ratio=3:attack=6:release=110:makeup=2,loudnorm=I=-15:TP=-2:LRA=7','-ar','48000','-ac','2','-f','f32le','-'],capture_output=True);assert len(o.stdout)>9e4,o.stderr
  put(V,np.frombuffer(o.stdout,'f4').reshape(-1,2),l['o'])
tm=np.arange(N)/SR;m=rd('aud/mus/33.mp3');mo=m.mean(1);hh=240;en=np.sqrt(np.array([(mo[i:i+hh]**2).mean() for i in range(0,len(mo)-hh,hh)]));on=np.maximum(0,np.diff(np.log(en+1e-3)));pr=60/120.3;ph=np.arange(0,pr,.005);sc=[sum(on[int((p+k*pr)*200)-1:int((p+k*pr)*200)+2].max() for k in range(30,140)) for p in ph];bt=ph[int(np.argmax(sc))]
q0=bt+round((38-bt)/(pr*4))*pr*4;t0=T['p1'];st=q0-t0;M=m[int(st*SR):int(st*SR)+N].astype('f4').copy();M*=np.interp(tm,[0,t0,t0+.01,D-.8,D],[.8,.8,1,1,0])[:,None]
boom(.03,.5);s(1489,.2,.3)
for x in sh[1:]:s(1490,x['a']/30-.05,.38)
for n in('p1','man','yes','thumb','end'):boom(T[n]+.05,.5)
for z in(W[1][1],W[1][3],W[1][5],w[2][4],w[4][5],w[6][6],w[6][7]):s(3109,z,.4)
s(3005,w[2][2],.45);s(3005,W[5][3],.45);boom(W[5][6]+.05,.8);s(3005,W[5][6]+.05,.6);s(1486,W[5][6],.3);shimmer(w[4][2],.22);shimmer(w[7][6],.25);riser(W[5][6]-.8,W[5][6],.22);riser(T['end']-.7,T['end'],.22);s(1492,T['clap'],.35)
json.dump(dict(sh=sh,ln=ln,w=W,cw=w,n=cnt,beat=t0,D=D),open('w5/c.json','w'));open('w5/cfg.js','w').write('const CFG='+open('w5/c.json').read()+';')
fm=lambda x:'%02d:%02d:%02d,%03d'%(0,x//60,x%60,round(x%1*1000)%1000)
open('q5.srt','w').write('\n'.join(f"{k+1}\n{fm(l['t'])} --> {fm(l['e'])}\n{l['txt']}\n" for k,l in enumerate(ln)))
env=sosfilt(butter(1,5,fs=SR,output='sos'),abs(V).max(1));u=np.clip(env/.1,0,1);M*=(1/(1+u*4.2))[:,None];X*=(1/(1+u*1.4))[:,None];O=V*1.6+M*.55+X*.6
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=-1.5dB,alimiter=limit=.8:level=0','-ar','48000','aud/mix5.wav'],input=O.astype('f4').tobytes(),check=True)
