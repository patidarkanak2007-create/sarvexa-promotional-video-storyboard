import onnxruntime as ort,cv2,os,time,numpy as np
o=ort.SessionOptions();o.intra_op_num_threads=4;S=ort.InferenceSession('rvm/lite.onnx',o,providers=['CPUExecutionProvider']);nm=S.get_inputs()[0].name
R={'a':('1_full',24),'b':('2_full',42),'g':('5_full',12),'j':('7_full',12)}
K={'a':[*range(0,75,3),*range(80,125,8),125],'g':[*range(0,107,3),107],'j':[*range(0,101,4),101],'b':[*range(0,125,4),125]}
for n in 'agjb':
    r,s=R[n];os.makedirs(f'w11/k/{n}',exist_ok=True)
    for i in K[n]:
        q=f'w11/k/{n}/{i}.png'
        if os.path.exists(q):continue
        f=cv2.imread(f'ct/up/{r}_{s+i}.jpg');x=(cv2.resize(f,(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1]/255.-[.485,.456,.406])/[.229,.224,.225]
        y=S.run(None,{nm:x.transpose(2,0,1)[None].astype('float32')})[-1].squeeze();y=1/(1+np.exp(-y)) if y.min()<-.01 or y.max()>1.01 else y
        cv2.imwrite(q,(cv2.resize(y,(1280,720))*255).clip(0,255).astype('uint8'))
    print(n,'done',flush=True)
