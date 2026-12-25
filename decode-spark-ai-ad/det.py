import cv2,numpy as np,onnxruntime as rt,json
o=rt.SessionOptions();o.intra_op_num_threads=2
s=rt.InferenceSession('dl/dfine_s_coco-ONNX.onnx',o);print([(i.name,i.shape) for i in s.get_inputs()],[(i.name,i.shape) for i in s.get_outputs()])
C={0:'PERSON',1:'BICYCLE',2:'CAR',3:'MOTORBIKE',5:'BUS',6:'TRAM',7:'TRUCK',9:'SIGNAL'}
F=[]
for f in range(1,121,2):
  im=cv2.imread(f'web/v/traffic/{f:04d}.jpg')
  # top/bottom square crops
  R=[]
  for oy in (420,840):
    c=im[oy:oy+1080];x=cv2.resize(c,(640,640))[:,:,::-1].transpose(2,0,1)[None].astype('f4')/255
    l,b=s.run(None,{'pixel_values':x})[:2];p=1/(1+np.exp(-l[0]))
    for q in range(len(p)):
      k=int(p[q].argmax());v=float(p[q,k])
      if v>.45 and k in C:
        cx,cy,w,h=b[0,q]*1080;R.append([C[k],v,cx-w/2,oy+cy-h/2,w,h])
  R.sort(key=lambda r:-r[1]);K=[]
  for r in R:
    if all((lambda ix,iy:ix<=0 or iy<=0 or ix*iy/(r[4]*r[5]+k[4]*k[5]-ix*iy)<.4)(min(r[2]+r[4],k[2]+k[4])-max(r[2],k[2]),min(r[3]+r[5],k[3]+k[5])-max(r[3],k[3])) for k in K):K.append(r)
  F.append(K)
# track greedy
T=[]
for i,K in enumerate(F):
  used=set()
  for t in T:
    if i-t['l']>4: continue
    b=None
    for j,r in enumerate(K):
      if j in used: continue
      d=np.hypot(r[2]+r[4]/2-t['p'][2]-t['p'][4]/2,r[3]+r[5]/2-t['p'][3]-t['p'][5]/2)
      if d<45 and (b is None or d<b[0]): b=(d,j)
    if b: j=b[1];used.add(j);t['p']=K[j];t['l']=i;t['f'][i*2]=[round(float(v),1) for v in K[j][2:]]+[round(K[j][1],2)]
  for j,r in enumerate(K):
    if j not in used:T.append(dict(c=r[0],p=r,l=i,f={i*2:[round(float(v),1) for v in r[2:]]+[round(r[1],2)]}))
T=[dict(c=t['c'],f=t['f']) for t in T if len(t['f'])>14];T.sort(key=lambda t:-len(t['f']))
json.dump(T,open('web/det.json','w'));print([(t['c'],len(t['f']),list(t['f'].values())[0]) for t in T])
