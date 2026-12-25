import cv2,numpy as np,time,sys,os,onnxruntime as rt
o=rt.SessionOptions();o.intra_op_num_threads=2;s=rt.InferenceSession('models/modnet.onnx',o);nm=s.get_inputs()[0].name
def mt(i):
    I=cv2.imread(f'ct/up/5_198_0_{i}.jpg');h,w=I.shape[:2];H=768;Wd=int(round(w*H/h/32))*32
    x=cv2.resize(I,(Wd,H),interpolation=3)[:,:,::-1].astype('f4')/127.5-1
    y=s.run(None,{nm:x.transpose(2,0,1)[None]})[0].squeeze();return (cv2.resize(y,(w,h),interpolation=2).clip(0,1)*255).astype('u1')
if __name__=='__main__':
    c=[int(f[3:-4]) for f in os.listdir('ct/up') if f.startswith('m5_')];t=time.time()
    out=[]
    for i in sorted(c)[::12][:3]:
        a=mt(i);b=cv2.imread(f'ct/up/m5_{i}.png',0);I=cv2.imread(f'ct/up/5_198_0_{i}.jpg')
        g=lambda m:cv2.resize((I*(m/255.)[...,None]+np.array([0,200,0])*(1-(m/255.)[...,None])).astype('u1'),None,fx=.45,fy=.45);out+=[g(b),g(a)]
        print(i,np.abs(a.astype(int)-b).mean())
    print(time.time()-t);cv2.imwrite('s.jpg',np.hstack(out))
