import cv2,glob,numpy as np,json
i=cv2.imread(glob.glob('/root/.claude/uploads/*/ca8ba608-image.png')[0],-1)
n,l,s,c=cv2.connectedComponentsWithStats((i[...,3]>40).astype('u1'))
N={1:'star',2:'arc',3:'D',4:'d',5:'e1',6:'c',7:'o',8:'e2',9:'tri',10:'S',11:'k',12:'p',13:'a',14:'r'}
X0,Y0=60,350;out={}
for k,nm in N.items():
    m=cv2.dilate((l==k).astype('u1'),np.ones((5,5)));oth=((l!=k)&(l>0)).astype('u1');m[oth>0]=0
    x,y,w,h=s[k][:4];x-=3;y-=3;w+=6;h+=6
    p=i.copy();p[...,3]=(p[...,3]*m);cv2.imwrite(f'www/img/logo_{nm}.png',p[y:y+h,x:x+w]);out[nm]=[int(v) for v in(x-X0,y-Y0,w,h)]
json.dump(out,open('www/logo.json','w'));print(out)
# reassembly check
b=np.full((600,870,3),255.,'f4')
for nm,(x,y,w,h) in out.items():
    p=cv2.imread(f'www/img/logo_{nm}.png',-1).astype('f4');a=p[...,3:]/255;b[y:y+h,x:x+w]=b[y:y+h,x:x+w]*(1-a)+p[...,:3]*a
q=i[Y0:Y0+600,X0:X0+870].astype('f4');qa=q[...,3:]/255;q=q[...,:3]*qa+255*(1-qa);print('max diff',abs(q-b).mean())
