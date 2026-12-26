import onnxruntime as rt,numpy as np,cv2,glob
U='/root/.claude/uploads/47e9180c-560b-58db-a2b1-338279c6e801/'
N=dict(presenter='e336d16b',dev='3ebc9e2b',meeting='4ea0d660',classroom='6ef97c39',workflow='47582feb',horizon='4bf6a295',cap='a2baf694')
s=rt.InferenceSession('model.onnx',providers=['CPUExecutionProvider'])
for n,f in N.items():
    im=cv2.imread(U+f+'-image.jpg');cv2.imwrite(f'img/{n}.png',im);h,w=im.shape[:2]
    H=700;W=int(round(w/h*H/14)*14);x=cv2.cvtColor(cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB)/255.
    x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f4')
    d=s.run(None,{s.get_inputs()[0].name:x})[0].squeeze();d=(d-d.min())/(d.max()-d.min())
    cv2.imwrite(f'img/{n}_d.png',(cv2.resize(d,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)*65535).astype('u2'));print(n,im.shape)
