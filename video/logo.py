import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
im=Image.open(sys.argv[1]).convert('RGB')
for n,b in (('mark',(200,464,634,878)),('word',(131,950,711,1120))):
    a=np.array(im.crop(b)).astype(int)
    mn,mx=a.min(2),a.max(2);core=(mx-mn>75)|(mx<130)
    if n=='word': core[:40,548:]=0
    lab,k=nd.label(core);sz=nd.sum(core,lab,range(1,k+1));core=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>=6])
    keep=nd.binary_dilation(core,iterations=3);a[~keep]=255
    al=np.clip((255-a.min(2))*1.0,0,255); 
    Image.fromarray(a.astype('uint8')).resize((a.shape[1]*3,a.shape[0]*3),Image.LANCZOS).save(n+'.png')
