import sys;sys.path=[p for p in sys.path if 'scratchpad/rk' not in p]
import torch,html,re
from transformers import AutoTokenizer,UMT5EncoderModel
torch.set_num_threads(4);R='rk/w/wan'
A="Photorealistic smartphone video of a young Indian man in a navy blue hoodie talking to the camera like a friendly course presenter. He speaks at a normal pace with small natural mouth movements, natural blinking and lively eyebrows. "
Z=" His face stays sharp, in the same place and fully visible, hands never cover it. The lighting, colours and background stay exactly the same as in the first frame. Steady handheld camera."
B="In his bedroom at night ";C="In a dark navy studio "
P={'s1':A+B+"he looks from the smartphone in his hand up to the camera, shakes his head slightly, annoyed, and moves the phone while he talks."+Z,
's2':A+B+"he shrugs with both open hands, tilts his head, sighs and lowers his hands a little while he talks, fed up."+Z,
's3':A+C+"with a metal shield behind him, he smiles, nods and moves both open hands in rhythm with his words, pleased and confident."+Z,
's4':A+C+"he points twice with his hand at the empty space on the left, glances there and looks back at the camera, smiling while he talks."+Z,
's5':A+C+"he shows two fingers, then opens his hand and explains with small quick hand gestures, smiling."+Z,
's6':A+C+"he explains with calm firm hand gestures at chest height and nods, serious and confident."+Z,
's7':A+C+"he points at the camera, nods, then beckons with his hand, smiling while he talks."+Z,
's8':A+C+"he gives a thumbs up, nods proudly, then opens his hand toward the camera while he talks, smiling."+Z}
tk=AutoTokenizer.from_pretrained(R+'/tokenizer');m=UMT5EncoderModel.from_pretrained(R+'/text_encoder',torch_dtype=torch.bfloat16,low_cpu_mem_usage=True).eval();E={}
with torch.no_grad():
    for k,p in P.items():
        q=tk([p],padding='max_length',max_length=512,truncation=True,return_tensors='pt');n=int(q.attention_mask.sum());e=m(q.input_ids,q.attention_mask).last_hidden_state;e[:,n:]=0;E[k]=e
torch.save(E,'rk/wemb.pt');print('WEMB',{k:(tuple(v.shape),float(v.float().std())) for k,v in E.items()})
