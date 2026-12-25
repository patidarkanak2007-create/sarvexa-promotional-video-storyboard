import cv2,numpy as np,onnxruntime as rt,glob
U=glob.glob('/root/.claude/uploads/*/')[0]
o=rt.SessionOptions();o.intra_op_num_threads=2;s=rt.InferenceSession('models/bg.onnx',o)
J=dict(man=('685ec508',420,0,1024,764),gownc=('564f728d',780,200,1130,580),)
for n,(f,a,b,c,d) in J.items():
    i=cv2.imread(U+f+'-image.jpg')[b:d,a:c];h,w=i.shape[:2]
    x=(cv2.resize(i,(1024,1024))[:,:,::-1]/255.-[.485,.456,.406])/[.229,.224,.225]
    y=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None].astype('f4')})[0].squeeze()
    if y.min()<0 or y.max()>1:y=1/(1+np.exp(-y))
    m=cv2.resize(y,(w,h));cv2.imwrite(f'www/img/{n}_m.png',(m*255).astype('u1'));cv2.imwrite(f'tmp_{n}.jpg',(i*m[...,None]+255*(1-m[...,None])).astype('u1'))
