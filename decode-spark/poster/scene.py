"""scene.py photo.png upscaled-x4.png out.jpg : poster 34 scene, 3240 x 4536 (with "low" as 4th argument: poster 39, photo higher and a deeper desk). The whole untouched photo, nothing cut out; only the plain wall above it is pulled up to make room for the headline."""
import sys,cv2,numpy as np
W,H=3240,3585;T=990
c=cv2.resize(cv2.imread(sys.argv[1]),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32);u=cv2.resize(cv2.imread(sys.argv[2]),(W,H),interpolation=cv2.INTER_AREA)
i=(c*.6+u*.4+np.random.default_rng(3).normal(0,2,(H,W,1))).clip(0,255).astype(np.uint8)
i=np.vstack([cv2.resize(i[:250],(W,T+250),interpolation=cv2.INTER_CUBIC),i[250:]])
if len(sys.argv)>4:
    i=i[300:];y=int(1226/1319*H)+T-300;z=int(1284/1319*H)+T-300
    i=np.vstack([i[:y],cv2.resize(i[y:z],(W,(z-y)*2),interpolation=cv2.INTER_CUBIC),i[z:]])
cv2.imwrite(sys.argv[3],i[:4536],[1,95])
