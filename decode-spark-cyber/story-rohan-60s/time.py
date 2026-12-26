import json,sys
# L2/L8: take, trim start, trim end, word times
L2=json.load(open('v3/l2.json'));L8=json.load(open('v3/l8.json'))
T={};VO=[];CP=[]
def ln(f,a,b,t,g=1):VO.append([f,a,round(b,2),round(t,2),g]);return (lambda w:round(t+w-a,2)),t+b-a
def cap(x,w,ts,end):CP.append([round(ts[0]-.05,2),round(end,2),x,[round(q,2) for q in (ts if len(ts)==len(x.split()) else [ts[0]+(ts[-1]-ts[0])*i/(len(x.split())-1) for i in range(len(x.split()))])]])
w,e=ln('01_5',0,1.62,.05,1.12);T['s2']=round(e+.2,2)
w,e=ln(L2['f'],L2['a'],L2['b'],T['s2']+.08,1.06)
T['laal']=w(L2['laal']);T['login']=w(L2['login']);T['scan']=w(L2['scan']);cap('Rohan ka phone achanak *laal *ho *gaya!',0,[w(L2['rohan']),w(L2['laal'])+.4],w(L2['login'])+.0)
T['s3']=round(e+.35,2);w,e=ln('03_5',0,5.56,T['s3']+.08);T['av']=w(2.0);T['tr']=w(3.2);T['kk']=w(4.42);cap('Usne turant *Wi-Fi *band kiya',0,[w(.05),w(1.4)],w(1.8))
T['s4']=round(e+.35,2);w,e=ln('04_6',0,4.28,T['s4']+.1);T['m1']=w(1.65);T['m1b']=w(3.3);cap('Rohan ne senior se poocha',0,[w(.05),w(1.0)],w(1.6))
T['s5']=round(e+.25,2);w,e=ln('05_5',0,3.84,T['s5']);T['m2']=w(1.12);T['m3']=w(2.5)
b=e+.35;w,e=ln('06_6',0,6.88,b);T['s6']=w(1.36);T['ds']=w(1.75);T['k70']=w(4.12);T['off']=w(5.95)
T['s7']=round(e+.45,2);w,e=ln('07_5',0,3.45,T['s7']+.08);T['q7']=w(1.35);cap('Rohan ne poocha',0,[w(.05),w(.6)],w(1.3))
T['s8']=round(e+.2,2);w,e=ln(L8['f'],L8['a'],L8['b'],T['s8']+.02,1.06)
for k in('th','nd','hl'):T[k]=w(L8[k])
T['s9']=round(e+.5,2);w,e=ln('09_5',0,6.38,T['s9']+.08);T['dr']=w(.88);T['at']=w(2.0);T['bl']=w(5.6);cap('Rohan ki team ne seconds mein *block *kar *diya!',0,[w(4.05),w(4.4),w(4.6),w(4.8),w(5.1),w(5.45),w(5.6),w(5.9),w(6.0)],w(6.9))
T['s10']=round(e+.6,2);w,e=ln('10_6',0,6.54,T['s10']+.08,1.05);T['ks']=w(1.62);T['lg']=w(3.33);T['cs']=w(4.6)
T['s11']=round(e+.45,2);w,e=ln('11_6',0,3.78,T['s11']+.1);T['cy']=w(3.2);cap('Tum bhi *seekhna chahte ho?',0,[w(.05),w(1.1)],w(1.8))
T['end']=round((T['cy']+3.5)*25)/25
json.dump(T,open('v3/tl.json','w'));json.dump(VO,open('v3/vo.json','w'));json.dump(CP,open('v3/cap.json','w'));print(T)
