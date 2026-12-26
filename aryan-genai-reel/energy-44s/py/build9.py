import json,re,os
src=open('py/build7.py').read();a=src.index("S=[(");b=src.index("PICK=")
S=[('रात के ग्यारह बजे|आर्यन की स्क्रीन पर|एक ही एरर|ए पी आई टाइमआउट','RAAT KE 11 BAJE|Aryan ki SCREEN par|ek hi ERROR|API TIMEOUT'),
('दो महीने से|वो सिर्फ़ प्रॉम्प्ट्स|कॉपी पेस्ट कर रहा था|पर जब रियल सिस्टम|बनाना आया|तो सब रुक गया','2 mahine se|sirf PROMPTS|COPY PASTE|par jab REAL SYSTEM|banana aaya|sab RUK GAYA'),
('फिर दोस्त ने|एक लिंक भेजा|डीकोड स्पार्क का|जेन ए आई बैच','phir DOST ne|ek LINK bheja|Decode Spark ka|GEN AI batch'),
('थर्टी फ़ाइव के की वैल्यू|नाइंटी परसेंट ऑफ़|पर कोई फ़ाइनल|नंबर नहीं','35K ki value|90% OFF|par koi FINAL|number NAHI'),
('सिर्फ़ एक सवाल|सिर्फ़ चलाओगे|या बनाना सीखोगे','sirf ek SAWAAL|sirf CHALAOGE?|ya BANANA seekhoge?'),
('एजेंट्स|जो खुद टास्क रूट करें|रैग|जो डॉक्स से|सच निकाले|और इवैल्स|जो बताएँ मॉडल कहाँ|झूठ बोल रहा है','AGENTS|khud task ROUTE karein|RAG|docs se|SACH nikaale|EVALS|batayein model kahan|JHOOTH bol raha hai'),
('तीन हफ़्ते बाद|उसका पहला वर्कफ़्लो|लाइव हुआ|वही दोस्त बोला|भाई ये कैसे किया','3 HAFTE baad|pehla WORKFLOW|LIVE hua!|wahi DOST bola|BHAI! yeh kaise kiya?'),
('असली कीमत वो थी|जो उसने|डीबग करके कमाई','ASLI keemat woh thi|jo usne|DEBUG karke kamayi'),
('कॉपी पेस्ट से|आगे निकलना है|तो कमेंट में|जेन ए आई लिखो|डीकोड स्पार्क डॉट इन देखो|या अभी कॉल करो','COPY PASTE se|AAGE nikalna hai?|comment mein|GENAI likho|decodespark.in|abhi CALL karo')]
code=src[:a]+"S="+repr(S)+"\n"+src[b:]
code=code.replace("pick7","pick9").replace("tts/e_","tts/y_").replace("w7/","w9/").replace("vo7","vo9").replace("voc/sv","voc/sy").replace("(.3 if n in(2,5,9,10,13) else .17)","(.16 if n in(1,4,6) else .08)").replace("round((t+1.9)*30)/30","round((t+1.75)*30)/30").replace("t=.12;V","t=.05;V").replace("SP=1.0\n","SP=1.07\n")
exec(code)
