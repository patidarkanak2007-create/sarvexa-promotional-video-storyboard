import json
T={};VO=[];CP=[]
def ln(f,a,b,t,g=1):
    VO.append([f,a,b,round(t,2),g]);return (lambda w:round(t+w-a,2)),t+b-a
def cap(w,x,ts,end):CP.append([round(w(ts[0])-.08,2),w(end),x,[w(q)-.04 for q in ts]]);assert len(ts)==len(x.split()),x
w,e=ln('1_6',.84,1.42,.03,1.1);w,e=ln('1_6',2.05,2.95,.74,1.1);T['ye']=.72;T['s2']=round(e+.2,2)
w,e=ln('1_6',3.17,6.64,T['s2']+.06);T['baje']=w(4.15);T['laal']=w(5.8);cap(w,'Rohan ka phone achanak *laal *ho *gaya!',[4.5,4.9,5.1,5.4,5.8,6.1,6.3],7.0)
w,e=ln('1_6',6.85,8.42,e+.1);T['login']=w(6.9);w,e=ln('1_6',8.64,9.92,e+.08);T['scan']=w(8.68)
T['s3']=round(e+.2,2);w,e=ln('2_6',.45,6.35,T['s3']+.05);T['wo']=w(1.62);T['av']=w(2.7);T['tr']=w(3.84);T['kk']=w(5.2);cap(w,'Usne turant *Wi-Fi *band kiya',[.5,.9,1.2,1.65,1.9],2.5)
T['s4']=round(e+.2,2);w,e=ln('3_6',.42,9.12,T['s4']+.05);T['m1']=w(2.28);T['m1b']=w(3.75);T['s5']=w(4.8);T['m2']=w(6.2);T['m3']=w(7.7)
cap(w,'Rohan ne senior ko message kiya',[.5,.8,.95,1.3,1.4,1.7],2.25);cap(w,'Senior ka jawab aaya',[4.85,5.2,5.3,5.7],6.15)
w,e=ln('4_6',.42,8.0,e+.25);T['s6']=w(2.0);T['ds']=w(2.36);T['k70']=w(5.28);T['off']=w(6.88);cap(w,'Saath mein ek *reel thi',[.5,.8,.92,1.05,1.35],1.95)
T['s7']=round(e+.35,2);w,e=ln('5_6',.55,9.2,T['s7']+.05);T['q7']=w(1.9);T['s8']=w(4.36);T['th']=w(5.35);T['nd']=w(6.64);T['hl']=w(7.95);cap(w,'Rohan ne poocha',[.6,1.05,1.2],1.88)
T['s9']=round(e+.4,2);w,e=ln('6_5',.6,7.32,T['s9']+.05);T['dr']=w(1.84);T['at']=w(2.7);T['bl']=w(6.42)
cap(w,'Par is baar, Rohan ki team ne',[4.03,4.2,4.35,4.86,5.2,5.3,5.5],5.62);cap(w,'use *seconds mein *block *kar *diya!',[5.7,5.9,6.3,6.42,6.7,6.85],7.7)
T['s10']=round(e+.45,2);w,e=ln('7_6',.64,6.1,T['s10']+.05,1.03);T['ks']=w(2.0);T['lg']=w(3.24);T['cs']=w(4.45)
w,e=ln('7_6',6.14,9.44,e+.3);T['s11']=w(6.0);T['cy']=w(8.88);cap(w,'Tum bhi *seekhna chahte ho?',[6.2,6.4,6.5,6.85,7.1],7.55);cap(w,'To comment mein likho *CYBER',[7.6,7.8,8.2,8.4,8.88],11.0)
T['end']=round((T['cy']+3.5)*25)/25
json.dump(T,open('v4/tl.json','w'));json.dump(VO,open('v4/vo.json','w'));json.dump(CP,open('v4/cap.json','w'));print(T)
