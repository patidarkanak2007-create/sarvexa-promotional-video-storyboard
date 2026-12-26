import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
S=2;im=cv2.imread('cert/original.jpg');im=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4)
Q=np.array([[547,207],[1296,349],[1042,789],[152,550]],'float32')*S;W,H=2800,2000
M=cv2.getPerspectiveTransform(Q,np.array([[0,0],[W,0],[W,H],[0,H]],'float32'));Mi=np.linalg.inv(M)
def quad(p):return (np.array(p)*S).astype('int32')
# only the placeholder paragraph and the misspelt signature label
m=np.zeros(im.shape[:2],'uint8')
for p in ([[506,424],[965,516],[950,560],[570,498],[476,452]],[[778,603],[895,622],[890,647],[775,626]]):cv2.fillPoly(m,[quad(p)],255)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype('float32');loc=cv2.GaussianBlur(cv2.dilate(g,np.ones((25,25))),(0,0),12)
ink=((g<loc-9)&(m>0)).astype('uint8');ink=cv2.dilate(ink,np.ones((7,7)))
# keep the thin gold rule above the paragraph
rule=np.zeros_like(m);cv2.line(rule,tuple(quad([521,425])),tuple(quad([963,520])),255,7);cv2.line(rule,tuple(quad([744,590])),tuple(quad([946,639])),255,9);ink[rule>0]=0
w=(1-ink).astype('float32');num=cv2.GaussianBlur(im.astype('float32')*w[:,:,None],(0,0),30);den=cv2.GaussianBlur(w,(0,0),30)[:,:,None]
bg=num/np.maximum(den,1e-3)+np.random.default_rng(0).normal(0,1.6,im.shape[:2])[:,:,None];a=cv2.GaussianBlur(ink.astype('float32'),(0,0),1.2)[:,:,None];o=im*(1-a)+bg*a
def pt(p):return cv2.perspectiveTransform(np.array([[p]],'float32')*S,M)[0,0]
L=Image.new('L',(W,H),0);d=ImageDraw.Draw(L)
def T(p,s,z,wt=600):
    f=ImageFont.truetype('cert/cinzel.ttf',z);f.set_variation_by_axes([wt]);x,y=pt(p);d.text((x,y),s,font=f,fill=255,anchor='mm')
c=pt((733,495));print('centre',c,pt((770,417)))
T((729,487),'For completing the course',62);T((712,513),'GENERATIVE AI & LLMs',96,700);T((833,631),'SIGNATURE',46)
t=cv2.warpPerspective(np.array(L),Mi,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA).astype('float32')[:,:,None]/255*.86
o=o*(1-t)+np.array([38,58,84],'float32')*t
cv2.imwrite('cert/cert.png',o.clip(0,255).astype('uint8'));cv2.imwrite('cert/chk.jpg',o[380:1620,280:2640].clip(0,255))
