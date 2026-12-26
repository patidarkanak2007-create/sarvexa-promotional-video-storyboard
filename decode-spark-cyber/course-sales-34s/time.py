import json,math
T={};VO=[];H=.24;K=1.08
def ln(f,a,b,t,g=1,k=K):
    VO.append([f,k,a,b,round(t,3),g]);return (lambda w:round(t+(w-a)/k,2)),t+(b-a)/k
F=lambda n:f'v9/vo/{n}.wav'
w,e=ln('v7/v2/A1.wav',1.0,1.45,.03,1.15,1.06);T['atk']=round(e+.04,2)
w,e=ln(F('a_3'),.17,1.66,T['atk'],1.05);T['rok']=round(e+.05,2);w,e=ln(F('a_3'),1.84,2.9,T['rok']+.02)
T['rev']=round(e+.14,2);g=lambda t:round(T['rev']+math.ceil((t-T['rev'])/H-.12)*H,2)   # half-beat grid from the reveal
w,e=ln(F('a_3'),3.17,4.57,T['rev']+.04,1.08);T['cs']=g(e+.02);w,e=ln(F('a_3'),4.72,6.2,T['cs'],1.05)
T['mil']=g(e+.05);w,e=ln(F('b_2'),.3,1.52,T['mil']);T['it']=[T['mil']]
S=[(1.84,2.85),(3.08,4.34),(4.59,5.5),(5.68,6.72),(6.99,8.05),(8.27,10.08)]
for i,(a,b) in enumerate(S):
    t=g(e+.03)
    if i:T['it'].append(t)
    else:T['it1']=t
    w,e=ln(F('b_2'),a,b,t,1.06 if i==5 else 1)
T['off0']=g(e+.05);w,e=ln(F('c_3'),.36,2.13,T['off0']+.03);T['k70']=w(1.28);T['st']=w(2.5);e+=.1
w,e=ln(F('c_3'),2.48,3.18,e);T['st']=w(2.75);T['off']=round(g(e+.04)-.17,2);w,e=ln(F('c_3'),3.4,4.62,T['off']+.17,1.1)
w,e=ln(F('c_3'),4.62,7.68,e+.12);T['nb']=w(4.68);T['lim']=w(6.15)
T['roh']=g(e+.05);w,e=ln(F('m_1'),.97,2.92,T['roh']+.04,1.05,1.06);T['r1']=w(1.0);w,e=ln(F('m_1'),3.72,4.96,e+.1,1.08,1.06);T['r2']=w(3.74)
T['cta']=g(e+.08);w,e=ln(F('d_3'),.49,1.48,T['cta']+.02,1.08)
w,e=ln(F('d_3'),1.74,3.24,e+.12);T['cm']=w(1.76);T['cy']=w(2.62);w,e=ln(F('d_3'),3.4,8.1,e+.12);T['cl']=w(3.42)
T['dg']=[w(x) for x in(4.54,4.9,5.3,5.6,5.95,6.4,6.62,7.08,7.4,7.65)];T['end']=round((e+1.9)*25)/25
json.dump(T,open('v9/tl.json','w'));json.dump(VO,open('v9/vo.json','w'));print(T)
