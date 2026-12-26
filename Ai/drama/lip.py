import cv2,mediapipe as mp,numpy as np,sys
from mediapipe.tasks import python as P;from mediapipe.tasks.python import vision as V
for i in sys.argv[1:]:
  o=V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path='fl.task'),running_mode=V.RunningMode.VIDEO,output_face_blendshapes=True))
  c=cv2.VideoCapture(f'tk/{i}.mp4');f=c.get(5);W=c.get(3);H=c.get(4);A=[];n=0
  while 1:
    ok,x=c.read()
    if not ok:break
    x=cv2.resize(x,(1280,int(1280*H/W)) if W>H else (900,int(900*H/W)),interpolation=3)
    r=o.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(x,4).copy()),int(n*1000/f));n+=1
    if r.face_landmarks:
      l=r.face_landmarks[0];h=x.shape[0];w=x.shape[1];q=lambda a,b:np.hypot((l[a].x-l[b].x)*w,(l[a].y-l[b].y)*h)
      fh=q(10,152);A.append([q(13,14)/fh,q(61,291)/fh,l[1].x,l[1].y,fh/h,next(b.score for b in r.face_blendshapes[0] if b.category_name=='jawOpen')])
    else:A.append([np.nan]*6)
  np.save(f'tkp/{i}.npy',np.array(A,'f4'))
