import sys,json,os
import onnxruntime as rt, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
lang,voice,out=sys.argv[1:4]
D=[5,3,5,7,11,11,11,13,12,10,5,8]
EN=['So many apps. One for every little thing your home needs.','','Welcome to Sarveksa. All your needs, in one place.','Devotional, events, home improvement, equipment on rent, yoga and property. Six services on one home screen.','Book devotional services for the moments that matter: Satya-narayan Kathaa, Griha Pravesh, Mundan Ceremony and Office Pooja.','Planning a celebration? Arrange birthday decoration, wedding decoration, a corporate event or a festival setup.','Something to fix at home? Plumbing, electrical work, painting and carpentry, all in one place.','Need appliances without buying them? Rent a TV, washing machine, refrigerator, air conditioner or purifier.','Hatha yoga, power yoga, meditation or prenatal yoga. Choose your time slot, city, mode and preferred trainer, then search.','Looking for a property to rent or buy? Select location, B H K and apartment, and start your search.','Every service and your bookings, in one app.','Sarveksa. All your needs in one place. Download the app today.']
HI=['इतने सारे ऐप्स। पर घर की हर ज़रूरत के लिए बस एक।','','सर्वेक्सा में आपका स्वागत है। आपकी सभी ज़रूरतें, एक ही जगह।','पूजा, इवेंट, होम इम्प्रूवमेंट, किराये के उपकरण, योग और प्रॉपर्टी। छह सेवाएँ, एक होम स्क्रीन पर।','ख़ास मौकों के लिए पूजा सेवाएँ बुक करें: सत्यनारायण कथा, गृह प्रवेश, मुंडन संस्कार और ऑफिस पूजा।','जश्न की तैयारी है? बर्थडे डेकोरेशन, वेडिंग डेकोरेशन, कॉर्पोरेट इवेंट या फेस्टिवल सेटअप, सब यहीं।','घर में कुछ ठीक करवाना है? प्लंबिंग, इलेक्ट्रिकल काम, पेंटिंग और कारपेंट्री, सब एक ही जगह।','ख़रीदे बिना चाहिए घर के उपकरण? टीवी, वॉशिंग मशीन, रेफ्रिजरेटर, एयर कंडीशनर या प्यूरीफायर किराये पर लें।','हठ योग, पावर योग, मेडिटेशन या प्रीनेटल योग। अपना समय, शहर, मोड और पसंदीदा ट्रेनर चुनें, फिर सर्च करें।','किराये पर या ख़रीदने के लिए प्रॉपर्टी चाहिए? लोकेशन, बी एच के और अपार्टमेंट चुनें, और खोज शुरू करें।','हर सेवा और आपकी बुकिंग, एक ही ऐप में।','सर्वेक्सा। आपकी सभी ज़रूरतें, एक ही जगह। आज ही ऐप डाउनलोड करें।']
o=rt.SessionOptions();o.intra_op_num_threads=2
k=Kokoro.from_session(rt.InferenceSession('kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider']),'voices-v1.0.bin')
os.makedirs(out,exist_ok=True);res=[]
def trim(a):
    i=np.where(abs(a)>.01)[0];return a[max(0,i[0]-600):i[-1]+2400]
for n,t in enumerate(HI if lang=='hi' else EN):
    if not t: res.append(0);continue
    sp=1.0
    for _ in range(3):
        a,sr=k.create(t,voice=voice,speed=sp,lang=lang);a=trim(a);d=len(a)/sr
        if d<=D[n]-.5: break
        sp*=d/(D[n]-.55)
    sf.write(f'{out}/{n+1:02d}.wav',a,sr);res.append([round(d,2),D[n],round(sp,2)])
json.dump(res,open(out+'/len.json','w'));print(lang,res)
