import cv2,numpy as np,onnxruntime as rt,sys,os
s=rt.InferenceSession('models/depth.onnx')
def depth(i,S=518):
    h,w=i.shape[:2];k=S/min(h,w);H,Wd=[int(round(v*k/14))*14 for v in(h,w)]
    x=cv2.resize(i,(Wd,H),interpolation=cv2.INTER_AREA)[:,:,::-1].astype('f4')/255
    x=((x-[.485,.456,.406])/[.229,.224,.225]).astype('f4').transpose(2,0,1)[None]
    d=s.run(None,{s.get_inputs()[0].name:x})[0].squeeze();d=(d-d.min())/(d.max()-d.min()+1e-6)
    return cv2.resize(d,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1).astype('f4')
