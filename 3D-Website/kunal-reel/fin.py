# fill the skipped in-between frames by optical flow and bring everything to 1080x1920
import cv2,os,sys;sys.path.insert(0,'/tmp/claude-0/s/524887824351/scratchpad');from interp import mid
from multiprocessing import Pool
def g(i):
    p=f'out/f/{i:04d}.png';a=cv2.imread(p) if os.path.exists(p) else mid(cv2.imread(f'out/f/{i-1:04d}.png'),cv2.imread(f'out/f/{i+1:04d}.png'))
    cv2.imwrite(f'out/r/{i:04d}.png',cv2.resize(a,(1080,1920),interpolation=cv2.INTER_LANCZOS4),[cv2.IMWRITE_PNG_COMPRESSION,1])
if __name__=='__main__':
    cv2.setNumThreads(1);os.makedirs('out/r',exist_ok=True);Pool(4).map(g,range(720))
