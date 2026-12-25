import onnxruntime as rt,torch,numpy as np,soundfile as sf,sys
o=rt.SessionOptions();o.intra_op_num_threads=4;s=rt.InferenceSession('models/kim.onnx',o);nm=s.get_inputs()[0].name
N,F,T,H=7680,3072,256,1024;W=torch.hann_window(N,periodic=True);CH=H*(T-1);TR=N//2;G=CH-2*TR
def run(x): # x: 2,CH
    S=torch.stft(torch.tensor(x),N,H,window=W,center=True,return_complex=True);S=torch.view_as_real(S).permute(0,3,1,2).reshape(1,4,N//2+1,T)[:,:,:F]
    y=torch.tensor(s.run(None,{nm:S.numpy().astype('f4')})[0]);y=torch.cat([y,torch.zeros(1,4,N//2+1-F,T)],2).reshape(2,2,N//2+1,T).permute(0,2,3,1).contiguous()
    return torch.istft(torch.view_as_complex(y),N,H,window=W,center=True,length=CH).numpy()
for i in sys.argv[1:]:
    x,sr=sf.read(f'voc/m{i}.wav',dtype='float32');x=x.T;L=x.shape[1];p=np.pad(x,((0,0),(TR,CH+TR)));o_=np.zeros_like(p);z=np.zeros(p.shape[1]);w=np.hanning(CH+2)[1:-1]
    for a in range(0,L+TR,CH//2):
        if a+CH>p.shape[1]:break
        o_[:,a:a+CH]+=run(p[:,a:a+CH].astype('f4'))*w;z[a:a+CH]+=w
    v=(o_/np.maximum(z,1e-3))[:,TR:TR+L]*1.009;sf.write(f'voc/v{i}.wav',v.T,sr);print(i,'voice rms',round(float(np.sqrt((v**2).mean())),4),'rest',round(float(np.sqrt(((x-v)**2).mean())),4),flush=True)
