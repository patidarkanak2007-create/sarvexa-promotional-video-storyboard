import cv2,numpy as np
im=cv2.imread('src.png',-1);print(im.shape); k=im.shape[0]/1536
a=im[...,3].astype(np.float32); a=np.clip((a-70)/150,0,1)
n,l,s,_=cv2.connectedComponentsWithStats((a>.3).astype(np.uint8)); 
keep=np.isin(l,[i for i in range(1,n) if s[i,4]>1500*k*k]); keep=cv2.dilate(keep.astype(np.uint8),np.ones((5,5))); a*=keep
im[...,3]=(a*255).astype(np.uint8); c=int(772*k)
cv2.imwrite('santa.png',im[:c]); cv2.imwrite('sleigh.png',im[c:]); 
bg=np.full(im.shape[:2]+(3,),(150,120,90),np.float32); A=a[...,None]; cv2.imwrite('chk.jpg',im[...,:3]*A+bg*(1-A))
