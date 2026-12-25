import numpy as np
from PIL import Image
r=np.random.default_rng(7);n=1024
def fbm(sd,b=1.75):
    g=np.random.default_rng(sd);F=np.fft.fft2(g.normal(size=(n,n)));k=np.hypot(*np.meshgrid(np.fft.fftfreq(n),np.fft.fftfreq(n)))*n;k[0,0]=1;x=np.real(np.fft.ifft2(F/k**b*(k>1.2)));return (x-x.min())/(x.max()-x.min())
y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j]
for i in range(4):
    a=fbm(i+1);h=np.clip(1-np.hypot(x*1.02,(y-.06)*1.9),0,1)**.8
    d=np.clip((a-.36)*2.3,0,1)*np.clip(h*1.9,0,1);d=np.clip(d*1.7,0,1)**1.25
    # cheap self-shadow from upper right
    s=np.zeros_like(d)
    for k in range(1,14):s+=np.roll(np.roll(d,k*7,0),-k*5,1)
    s=np.exp(-s/13*1.9);c0=np.array([.40,.31,.60]);c1=np.array([1.,.84,.72]);c=c0+(c1-c0)*np.clip(s*1.25-.12,0,1)[...,None]
    Image.fromarray((np.dstack([c,d])*255).astype(np.uint8)).save(f'tex/cloud{i}.png')
