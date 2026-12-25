# python say.py <voice> <outdir>   (Kokoro, Hindi phonemiser; English terms spelled for Indian-English pronunciation)
import sys,json,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
v,out=sys.argv[1:3];os.makedirs(out,exist_ok=True)
L=[
["आपके स्मार्टफ़ोन से लेकर, सुपर कंप्यूटर्स तक,","हर स्मार्ट टेक्नोलॉजी के पीछे है, एक छोटा सा चिप!"],
["वेलकम टू द वर्ल्ड ऑफ़ वी एल एस आई,","एंड सेमी-कंडक्टर डिज़ाइन।"],
["लर्न डिजिटल इलेक्ट्रॉनिक्स,","लॉजिक डिज़ाइन","और आर टी एल डिज़ाइन।"],
["एक्सप्लोर वेरी-लॉग,","सिस्टम वेरी-लॉग","और वेरिफ़िकेशन कॉन्सेप्ट्स।"],
["अंडरस्टैंड चिप आर्किटेक्चर,","फ़िज़िकल डिज़ाइन","और सेमी-कंडक्टर टेक्नोलॉजी।"],
["टेक्नोलॉजी की दुनिया में, अपनी इंजीनियरिंग स्किल्स को,","नई दिशा दीजिए।","डिज़ाइन द फ्यूचर, विद डीकोड स्पार्क!"],
["और सबसे ख़ास बात!","डीकोड स्पार्क में कोर्स पूरा करने के बाद, आपको मिलता है","आपका कोर्स कम्प्लीशन सर्टिफ़िकेट,","जो आपके सीखे हुए स्किल्स को दर्शाता है।"],
["सिर्फ़ इतना ही नहीं,","डीकोड स्पार्क आपको देता है","हंड्रेड परसेंट जॉब सपोर्ट,","ताकि आप अपने करियर की अगली मंज़िल तक पहुँच सकें।"],
["क्योंकि हमारा उद्देश्य सिर्फ़ आपको कोर्स सिखाना नहीं,","बल्कि आपके बेहतर भविष्य की दिशा में","आपका साथ देना है!"]]
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
def trim(a):
    i=np.where(abs(a)>.012)[0];return a[max(0,i[0]-500):i[-1]+1500]
R=[]
for n,ps in enumerate(L,1):
    o=[];t=0;m=[]
    for j,p in enumerate(ps):
        a,sr=k.create(p,voice=v,speed=1.0,lang='hi');a=trim(a)
        m.append([round(t,3),round(t+len(a)/sr,3)]);o.append(a);t+=len(a)/sr
        if j<len(ps)-1:
            g=.38 if (n,j) in((6,1),(7,0)) else .22 if n>6 else .12;o.append(np.zeros(int(g*sr),'float32'));t+=g
    sf.write(f'{out}/{n:02d}.wav',np.concatenate(o),sr);R.append(m)
json.dump(R,open(out+'/phrases.json','w'));print(v,[r[-1][1] for r in R])
