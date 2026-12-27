import sys;sys.path=[p for p in sys.path if 'scratchpad/rk' not in p]
import torch,html,re
from transformers import AutoTokenizer,UMT5EncoderModel
torch.set_num_threads(4);R='rk/w/wan'
A="Photorealistic smartphone video of a young Indian man in a navy blue hoodie. He is silent and does not speak, his lips stay closed and pressed together the whole time. He acts only with his eyes, eyebrows, head and hands, natural blinking and breathing. "
Z=" His face stays sharp and fully visible, his mouth stays shut. The lighting, colours and background stay exactly the same as in the first frame. Steady handheld camera."
B="In his bedroom at night ";C="In a dark navy studio "
P={'a1':A+B+"he scrolls the smartphone with his thumb, frowns, raises one eyebrow, shakes his head in disappointment and breathes out through his nose, bored and annoyed."+Z,
'a2':A+B+"he lowers his hands, rolls his eyes, drops his shoulders, closes his eyes and rubs his forehead with one hand, tired and fed up."+Z,
'a3':A+C+"with a metal shield behind him, his eyes light up, he raises his eyebrows and nods with a happy closed-mouth smile."+Z,
'a7':A+C+"he points at the camera, nods twice with a confident closed-mouth smile, then points down with his finger, and looks back at the camera with raised eyebrows."+Z}
tk=AutoTokenizer.from_pretrained(R+'/tokenizer');m=UMT5EncoderModel.from_pretrained(R+'/text_encoder',torch_dtype=torch.bfloat16,low_cpu_mem_usage=True).eval();E={}
with torch.no_grad():
    for k,p in P.items():
        q=tk([p],padding='max_length',max_length=512,truncation=True,return_tensors='pt');n=int(q.attention_mask.sum());e=m(q.input_ids,q.attention_mask).last_hidden_state;e[:,n:]=0;E[k]=e
torch.save(E,'rk/wemb2.pt');print('WEMB',{k:(tuple(v.shape),float(v.float().std())) for k,v in E.items()})
