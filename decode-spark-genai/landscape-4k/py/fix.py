import torch,soundfile as sf,librosa,sys;sys.path.insert(0,'py');from lines2 import L
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4);m=C.from_local('models/cb','cpu');m.prepare_conditionals('tts/ref_hf_alpha.wav',exaggeration=.6)
from kokoro_onnx import Kokoro
k=Kokoro('models/kokoro.onnx','models/voices.bin')
a,sr=k.create('टर्न योर इमैजिनेशन, इनटू क्रिएशन, विद, डीकोड, स्पार्क!',voice='hf_alpha',speed=1.,lang='hi');sf.write('tts/fk_10.wav',a,sr)
with torch.inference_mode():
  for n in(2,6,10):
    x=torch.from_numpy(librosa.load(f'tts/fk_{n:02d}.wav',sr=16000)[0])[None]
    t,l=m.s3gen.tokenizer(x);w,_=m.s3gen.inference(speech_tokens=t,ref_dict=m.conds.gen);sf.write(f'tts/fv_{n:02d}.wav',w.squeeze().numpy(),m.sr);print('vc',n,flush=True)
for j,(n,t) in enumerate([(6,'जो आपके सीखे हुए, स्किल्स को, दर्शाता है।'),(10,'टर्न योर इमैजिनेशन, इनटू क्रिएशन, विद डीकोड स्पार्क!'),(5,L[5])]):
    torch.manual_seed(700+j);a=m.generate(t,'hi',exaggeration=.55,cfg_weight=.5,temperature=.6)[0].numpy();sf.write(f'tts/fd_{n:02d}.wav',a,m.sr);print('gen',n,flush=True)
