import cv2,numpy as np,onnxruntime as rt,os
U='uploads/'
N={'head':'38bfa8c8','dev':'3858a2ac','biz':'192ea812','pbrain':'4ca049bf','face':'593bf213','office':'d7bd4358','dash':'10fa839c','desk':'1a22d833','assist':'3e01165e','bbrain':'03eaf4f9','studio':'77f02347'}
o=rt.SessionOptions();o.intra_op_num_threads=3
s=rt.InferenceSession('dl/depth.onnx',o); m=rt.InferenceSession('dl/matte.onnx',o)
os.makedirs('web/img',exist_ok=True)
mean=np.array([.485,.456,.406],'f4');std=np.array([.229,.224,.225],'f4')
prep=lambda im,w,h:(((cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)[:,:,::-1]/255).astype('f4')-mean)/std).transpose(2,0,1)[None]
for n,f in N.items():
  im=cv2.imread(U+f+'-image.jpg');h,w=im.shape[:2]
  up=cv2.resize(im,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_LANCZOS4); cv2.imwrite(f'web/img/{n}.jpg',up,[1,93])
  W=round(w*700/max(w,h)/14)*14;H=round(h*700/max(w,h)/14)*14
  d=s.run(None,{s.get_inputs()[0].name:prep(im,W,H)})[0].squeeze()
  d=(d-d.min())/(d.max()-d.min()); d=cv2.dilate(d,np.ones((5,5))); d=cv2.GaussianBlur(d,(0,0),2.2)
  cv2.imwrite(f'web/img/{n}_d.png',(cv2.resize(d,(w,h))*255).astype('u1'))
  if n in('biz','office','assist','dev','face','pbrain','bbrain'):
    a=m.run(None,{m.get_inputs()[0].name:prep(im,1024,1024)})[0].squeeze()
    if a.max()>1.01 or a.min()<-.01:a=1/(1+np.exp(-a))
    a=cv2.resize(a,(up.shape[1],up.shape[0])); cv2.imwrite(f'web/img/{n}_cut.png',np.dstack([up,(a*255).astype('u1')]))
  print(n,w,h,flush=True)
