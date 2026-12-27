# picture -> moving clip, FastWan 2.2 5B (Apache-2.0), three steps, on the CPU.  args: W H then key:image:frames:seed ...
import sys;sys.path=[p for p in sys.path if 'scratchpad/rk' not in p]
import torch,time,os,gc,numpy as np
from PIL import Image
from diffusers import WanTransformer3DModel,AutoencoderKLWan
torch.set_num_threads(4);R='rk/w/wan';T=torch.bfloat16;W,H=int(sys.argv[1]),int(sys.argv[2]);J=[a.split(':') for a in sys.argv[3:]]
E=torch.load('rk/wemb2.pt');V=AutoencoderKLWan.from_pretrained(R+'/vae',torch_dtype=T).eval();z=V.config.z_dim
M=torch.tensor(V.config.latents_mean).view(1,z,1,1,1);S=torch.tensor(V.config.latents_std).view(1,z,1,1,1)
t0=time.time();lg=lambda *a:print(*a,round(time.time()-t0),flush=True)
with torch.no_grad():
    C=[]
    for k,im,n,s in J:
        i=Image.open(im).convert('RGB').resize((W,H),Image.LANCZOS);x=torch.from_numpy(np.array(i)).permute(2,0,1).float()/127.5-1
        C.append((V.encode(x[None,:,None].to(T)).latent_dist.mode().float()-M)/S)
    lg('ENC');X=[]
    if not all(os.path.exists(f'rk/lat_{k}_{s}.pt') for k,_,_,s in J):
        D=WanTransformer3DModel.from_pretrained(R+'/transformer',torch_dtype=T,low_cpu_mem_usage=True).eval();lg('TR')
    for (k,im,n,s),c in zip(J,C):
        f=f'rk/lat_{k}_{s}.pt'
        if os.path.exists(f):continue
        g=torch.Generator().manual_seed(int(s));sh=(1,z,(int(n)-1)//4+1,H//16,W//16);x=torch.randn(sh,generator=g);m=torch.ones(sh[2:]);m[0]=0
        for q,t in enumerate((1000.,757.,522.)):
            x[:,:,:1]=c;ts=(m[:,::2,::2]*t).flatten()[None]
            v=D(hidden_states=x.to(T),timestep=ts,encoder_hidden_states=E[k].to(T),return_dict=False)[0].float();x0=x-t/1000*v;x0[:,:,:1]=c
            nx=(757.,522.,0.)[q]/1000;x=(1-nx)*x0+nx*torch.randn(sh,generator=g) if nx else x0;lg('STEP',k,q)
        torch.save(x,f)
