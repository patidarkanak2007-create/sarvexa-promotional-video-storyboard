import json,math
T={};VO=[];CP=[];B=.48
FS,MS=1.09,1.06
F=lambda n:(f'v4/vo/{n}.wav',FS);M=lambda n:(f'v7/v2/{n}.wav',MS)
def ln(src,a,b,t,g=1):
    f,k=src;VO.append([f,k,a,b,round(t,3),g]);return (lambda w:round(t+(w-a)/k,2)),t+(b-a)/k
def cap(w,x,ts,end):CP.append([round(w(ts[0])-.06,2),w(end),x,[w(q)-.04 for q in ts]]);assert len(ts)==len(x.split()),x
A,BB=M('A1'),M('B1')
w,e=ln(A,1.0,1.45,.03,1.1);T['ye']=round(e+.05,2);w,e=ln(A,1.95,2.78,T['ye'],1.1)
T['s2']=round(e+.05,2);w,e=ln(F('1_6'),3.17,6.6,T['s2']+.03);T['baje']=w(4.0);T['laal']=w(5.75);cap(w,'Rohan ka phone achanak *laal *ho *gaya!',[4.5,4.9,5.1,5.4,5.8,6.1,6.3],6.85)
w,e=ln(F('1_6'),6.85,8.42,e+.03);T['login']=w(6.9);w,e=ln(F('1_6'),8.64,9.92,e+.03);T['scan']=w(8.68)
T['s4']=round(e+.05,2);w,e=ln(A,3.45,4.9,T['s4']+.25,1.05);T['m1']=w(3.45);w,e=ln(A,5.3,6.24,e+.02,1.05);T['m1b']=w(5.3)
w,e=ln(F('3_6'),6.18,9.12,e+.35);T['m2']=w(6.2);T['m3']=w(7.7);T['s5']=round(T['m2']-.3,2)
T['s6']=round(e+.3,2);w,e=ln(F('4_6'),2.0,8.0,T['s6']+.05);T['ds']=w(2.05)+.25;T['k70']=w(5.28);T['off']=w(6.88)
g=lambda t:round(T['s6']+math.ceil((t-T['s6'])/B-.05)*B,2)   # next beat of the track
T['s7']=round(e+.12,2);w,e=ln(BB,1.0,3.25,T['s7']+.05,1.05);T['q7']=w(1.15)
T['s8']=g(e+.05);w,e=ln(F('5_6'),4.36,9.2,T['s8']);T['th']=w(5.35);T['nd']=w(6.64);T['hl']=w(7.95)
T['s9']=g(e+.05);w,e=ln(F('6_5'),.6,3.5,T['s9']);T['dr']=w(1.84);T['at']=w(2.7)
T['bl']=g(max(e+.45,T['at']+1.5));w,e=ln(BB,3.93,4.85,T['bl'],1.12)
T['s10']=g(e+.2);w,e=ln(BB,5.3,6.25,T['s10'],1.08);T['ks']=round(e+.1,2);w,e=ln(BB,6.6,7.9,T['ks']+.03,1.05)
T['lg']=g(e+.15);w,e=ln(F('7_6'),3.2,6.1,T['lg'],1.05);T['cs']=w(4.45)
w,e=ln(F('7_6'),6.14,9.44,e+.12);T['s11']=w(6.0);T['cy']=w(8.88);cap(w,'Tum bhi *seekhna chahte ho?',[6.2,6.4,6.5,6.85,7.1],7.55);cap(w,'To comment mein likho *CYBER',[7.6,7.8,8.2,8.4,8.88],11.0)
T['end']=round((T['cy']+3.0)*25)/25
for k in('s3','wo','av','tr','kk'):T[k]=T['s4']
json.dump(T,open('v7/tl.json','w'));json.dump(VO,open('v7/vo.json','w'));json.dump(CP,open('v7/cap.json','w'));print(T)
