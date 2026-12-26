import cv2,glob,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
def s(f):
    g=cv2.resize(cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2GRAY),(1080,1920),interpolation=cv2.INTER_AREA)
    L=np.abs(cv2.Laplacian(g,cv2.CV_32F));return np.percentile(L.reshape(1920,1080)[:1700],99)
def shot(d):
    fs=sorted(glob.glob(d+'/*.jpg'),key=lambda x:int(x.split('/')[-1][:-4]));return d.split('/')[-1],[round(float(s(fs[int(i*(len(fs)-1))])),1) for i in(.1,.5,.9)]
with T(4) as e:
    for k,v in sorted(e.map(shot,glob.glob('w10/clip/*')),key=lambda z:min(z[1])):print(k,v,end=' | ')
print()
