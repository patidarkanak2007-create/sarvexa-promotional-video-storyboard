# scores every take: edit distance between the sounds spoken and the sounds expected (lower is better)
import sys;sys.path.insert(0,'.')
import sys,glob,json,soundfile as sf,re
sys.argv=sys.argv[:1];exec(open('../phon.py').read().split("if __name__")[0]);from f0 import f0
E={'01':'eɪ aɪ ɪ z tʃ eɪ n dʒ ɪ ŋ ð ə f j uː tʃ ɚ ʌ v ɛ n dʒ ɪ n ɪ ɹ ɪ ŋ','02':'b ʌ t w ʌ n ɹ oʊ l s ɪ t s ɹ aɪ t w ɛ ɹ eɪ aɪ m iː t s ð ə ɹ iː l w ɜː l d','03':'d uː j uː n oʊ ɪ t s n eɪ m',
'04':'ð iː z ɛ n dʒ ɪ n ɪ ɹ z w ɜː k s aɪ d b aɪ s aɪ d w ɪ ð k ʌ s t ə m ɚ z æ n d t ɜː n eɪ aɪ ɪ n t ə w ɜː k ɪ ŋ s ə l uː ʃ ə n z','05':'f ɔː ɹ w ɚ d d ɪ p l ɔɪ d ɛ n dʒ ɪ n ɪ ɹ',
'06':'l ɜː n ɪ t w ɪ ð d iː k oʊ d s p ɑː ɹ k k oʊ tʃ ɪ ŋ','07':'p aɪ θ ɑː n eɪ aɪ eɪ dʒ ə n t s eɪ p iː aɪ z ɔː t ə m eɪ ʃ ə n k l aʊ d d ɪ p l ɔɪ m ə n t æ n d ɹ iː l w ɜː l d p ɹ ɑː dʒ ɛ k t s k ɪ l z','07b':'p aɪ θ ɑː n æ n d eɪ aɪ eɪ dʒ ə n t s',
'08':'d oʊ n t dʒ ʌ s t l ɜː n t ɛ k n ɑː l ə dʒ i','09':'l ɜː n t ə b ɪ l d s ə l uː ʃ ə n z','10':'s oʊ ɑː ɹ j uː ɹ ɛ d i t ə b iː p ɑː ɹ t ʌ v ɪ t','11':'ɛ n k w aɪ ɚ n aʊ æ n d s t ɑː ɹ t j ʊ ɹ ɛ f d iː iː dʒ ɜː n i t ə d eɪ'}
N={'oɪ':'ɔɪ','ɾ':'t','ᵻ':'ɪ','oː':'ɔː','ʊ':'ɔː','ɡ':'k','i':'iː','ɐ':'ə','ʌ':'ə','ɛ':'ɪ','ɑː':'ɔː','ɔ':'ɔː','ɔ̃':'oʊ'}
nm=lambda L:[N.get(q,q) for x in L for q in ([x[:-1],'ɹ'] if len(x)>1 and x.endswith('ɹ') else [x])]
def dist(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1):p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return d[-1]
R=json.load(open('score.json')) if glob.glob('score.json') else {}
for f in sorted(glob.glob('dv/*.wav')):
    if f in R:continue
    k=f[3:6];a,sr=sf.read(f);h=said(a,sr);e=E.get(k) or E[k[:2]];R[f]=[dist(nm([x[0] for x in h]),nm(e.split())),round(f0(a,sr)),round(len(a)/sr,2),' '.join(x[0] for x in h)]
json.dump(R,open('score.json','w'),ensure_ascii=False)
for f,r in sorted(R.items(),key=lambda x:(x[0][3:5],x[1][0])):print(f[3:-4],*r)
