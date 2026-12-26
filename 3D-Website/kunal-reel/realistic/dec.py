# latents -> frames, one latent step at a time so memory stays small.  args key_seed ...
import sys;sys.path=[p for p in sys.path if 'scratchpad/rk' not in p]
import torch,time,os,numpy as np
from PIL import Image
from diffusers import AutoencoderKLWan
from diffusers.models.autoencoders.autoencoder_kl_wan import unpatchify
torch.set_num_threads(int(os.environ.get('TH','4')));T=torch.bfloat16
V=AutoencoderKLWan.from_pretrained('rk/w/wan/vae',torch_dtype=T).eval();del V.encoder;z=V.config.z_dim
M=torch.tensor(V.config.latents_mean).view(1,z,1,1,1);S=torch.tensor(V.config.latents_std).view(1,z,1,1,1);t0=time.time()
with torch.no_grad():
    for a in sys.argv[1:]:
        if os.path.exists(f'rk/fr_{a}/done'):continue
        o=f'rk/fr_{a}';os.makedirs(o,exist_ok=True);X=V.post_quant_conv((torch.load(f'rk/lat_{a}.pt')*S+M).to(T));h,w=X.shape[3:];nt=X.shape[2];N=(nt-1)*4+1
        k=33;ov=6;st=[];r=0
        while r+k<h:st.append(r);r+=k-ov
        st.append(h-k);A=np.zeros((N,h*16,w*16,3),np.float32);Z=np.zeros((1,h*16,1,1),np.float32)
        for r in st:
            V.clear_cache();n=0;x=X[:,:,:,r:r+k];q=np.ones(k*16,np.float32);b=ov*16
            if r>0:q[:b]=np.linspace(0.01,1,b)
            if r+k<h:q[-b:]=np.minimum(q[-b:],np.linspace(1,0.01,b))
            q=q[None,:,None,None];Z[:,r*16:(r+k)*16]+=q
            for i in range(nt):
                V._conv_idx=[0];y=V.decoder(x[:,:,i:i+1],feat_cache=V._feat_map,feat_idx=V._conv_idx,**({'first_chunk':True} if i==0 else {}))
                y=unpatchify(y,patch_size=V.config.patch_size)[0].float().clamp(-1,1).permute(1,2,3,0).numpy();A[n:n+len(y),r*16:(r+k)*16]+=y*q;n+=len(y);del y
                if i==2:print('tile',r,round(time.time()-t0),flush=True)
        A/=Z
        for n in range(N):Image.fromarray(((A[n]/2+.5).clip(0,1)*255).round().astype(np.uint8)).save(f'{o}/{n:04d}.png',compress_level=1)
        open(o+'/done','w').close();print('DEC',a,N,round(time.time()-t0),flush=True)
