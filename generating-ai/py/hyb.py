import sys,os,cv2,numpy as np
sys.path.insert(0,'py');from segs import S
src=open('py/interp.py').read().split('\nk=0')[0].replace("if y.min()<0","if y.min()<0")
sys.argv=['x','0'];exec(src)
have=lambda:sorted(int(f[3:-4]) for f in os.listdir('ct/up') if f.startswith('m5_') and cv2.imread('ct/up/'+f,0) is not None)
c,R,A=S['g'];hi=int(A[-1][1]*24)+1;h=have();print('have',h[0],h[-1],len(h),flush=True)
os.makedirs('ct/hv',exist_ok=True)
for i in list(range(max(h)+8,hi,8))+[hi]:
    q=src_(c)[i][R[1]:R[3],R[0]:R[2]] if 'src_' in globals() else None
    if q is None:
        k=cv2.VideoCapture('ct/c5.mp4');k.set(1,i);q=k.read()[1][R[1]:R[3],R[0]:R[2]]
    matte(c,R,i,q);print(i,flush=True)
from mod import mt
h=have()
for i in range(int(A[0][1]*24),hi+1):
    if i in h:continue
    n=min(h,key=lambda z:abs(z-i));g=cv2.imread(f'ct/up/m5_{n}.png',0);g=cv2.GaussianBlur(cv2.dilate(g,np.ones((9,9),'u1'),iterations=1+min(12,abs(n-i)*2)),(0,0),6)/255.
    cv2.imwrite(f'ct/up/m5_{i}.png',(mt(i)*g).astype('u1'))
print('HYB',flush=True)
