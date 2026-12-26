import sys,re
import soundfile as sf
from scipy.signal import resample_poly as rp
s=open('q7.py').read();m=re.search(r'WhisperModel\([^\n;]*\)',s)[0];from faster_whisper import WhisperModel
M=eval(m)
for f in sys.argv[1:]:
  for lg,b in(('hi',5),('en',5),('ur',5)):
    r,_=M.transcribe(sf.read(f)[0].astype('f4') if 'z' in f else rp(sf.read(f)[0],2,3).astype('f4'),language=lg,beam_size=b,temperature=0,max_new_tokens=60,condition_on_previous_text=False,repetition_penalty=1.3,no_repeat_ngram_size=3);print(f,lg,' '.join(x.text for x in r),flush=True)
