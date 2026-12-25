import sys;sys.argv=['x','none','0','0','0','0','0','0','1']
src=open('up.py').read().split("n,i,t0")[0];exec(src)
U='/root/.claude/uploads/eb54e464-b9c8-5ea2-8d62-036db2d04f2b/'
for f,o,(x0,x1),mix in(('3e09365c','chip',(330,1230),.85),('8a4b84ce','soc2',(0,1529),.55)):
    a=cv2.imread(U+f+'-image.jpg')[:,x0:x1]
    with torch.inference_mode():y=m(torch.from_numpy(a[:,:,::-1].copy()).permute(2,0,1)[None].float()/255).clamp(0,1)
    s=(round(a.shape[1]*2050/860),2050);y=cv2.resize((y[0].permute(1,2,0).numpy()*255)[:,:,::-1],s,interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'web/i/{o}.jpg',np.clip(y*mix+cv2.resize(a,s,interpolation=cv2.INTER_CUBIC).astype('f4')*(1-mix),0,255),[1,93]);print(o,s)
