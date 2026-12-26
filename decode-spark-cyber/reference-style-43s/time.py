import json
T={};VO=[];K=1.09
def ln(n,a,b,t,g=1):
    VO.append([f'v10/vo/{n}.wav',K,a,b,round(t,3),g]);return (lambda w:round(t+(w-a)/K,2)),t+(b-a)/K
w,e=ln('1_1',.24,.84,.04,1.15);T['hk']=round(e+.03,2);w,e=ln('1_1',1.12,5.42,T['hk']+.03);T['sk']=w(3.8)
T['s2']=round(e+.05,2);w,e=ln('2_1',.3,5.6,T['s2']+.03);T['cs']=w(2.15);T['nb']=w(3.75)
T['s3']=round(e+.06,2);w,e=ln('3_2',.52,5.42,T['s3']+.03);T['k']=[w(1.5),w(2.53),w(3.84),w(4.62)]
T['s4']=round(e+.05,2);w,e=ln('4_1',.4,5.9,T['s4']+.03);T['th']=w(.7);T['lab']=w(2.05);T['lp']=w(3.0);T['kh']=w(4.5)
T['s5']=round(e+.05,2);w,e=ln('5_1',.14,4.88,T['s5']+.03);T['ct']=w(1.65);T['job']=w(3.15)
T['s6']=round(e+.08,2);w,e=ln('6_2',.1,7.0,T['s6']+.03,1.03);T['k0']=w(1.95);T['k7']=w(3.24);T['st']=w(4.5);T['of']=w(5.84)
e+=.35;T['s7']=round(e,2);w,e=ln('7_1',.1,4.32,T['s7']+.03);T['nh']=w(2.82)
T['s8']=round(e+.1,2);w,e=ln('8_1',.72,7.62,T['s8']+.03,1.03);T['ap']=w(2.3);T['cm']=w(3.78);T['cy']=w(4.95);T['web']=w(5.6);T['end']=round((e+1.8)*25)/25
json.dump(T,open('v10/tl.json','w'));json.dump(VO,open('v10/vo.json','w'));print(T)
