import cv2,numpy as np,onnxruntime as rt,glob
U='/root/.claude/uploads/eb54e464-b9c8-5ea2-8d62-036db2d04f2b/'
o=rt.SessionOptions();o.intra_op_num_threads=2
s=rt.InferenceSession('dl/isnet.onnx',o)
for n,f in {'w1':'16654464','w2':'bcc8a873','m1':'eb86fc76','m2':'fe1a9d9a','m3':'2d8f15b6','shield':'de0c413d'}.items():
    im=cv2.imread(U+f+'-image.jpg');h,w=im.shape[:2]
    x=(cv2.resize(im,(1024,1024))[:,:,::-1]/255.-.5).astype('f4').transpose(2,0,1)[None]
    a=s.run(None,{s.get_inputs()[0].name:x})[0].squeeze();a=(a-a.min())/(a.max()-a.min());a=cv2.resize(a,(w,h))
    cv2.imwrite(f'web/{n}_cut.png',np.dstack([im,(a*255).astype('u1')]))
    g=np.dstack([im*a[...,None]+230*(1-a[...,None])]).astype('u1');cv2.imwrite(f'pv/{n}_g.jpg',cv2.resize(g,(480,320)))
