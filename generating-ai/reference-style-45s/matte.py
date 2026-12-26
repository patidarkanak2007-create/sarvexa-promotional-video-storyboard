import onnxruntime as ort,cv2,sys,os,time,numpy as np
o=ort.SessionOptions();o.intra_op_num_threads=2;S=ort.InferenceSession('rvm/m.onnx',o,providers=['CPUExecutionProvider'])
R={'a':('1_full',24,126),'b':('2_full',42,126),'g':('5_full',12,108),'j':('7_full',12,102)}
for n in sys.argv[1:]:
    r,s,c=R[n];os.makedirs(f'w11/p/{n}',exist_ok=True);rec=[np.zeros((1,1,1,1),'float32')]*4;t=time.time()
    k0=max(0,len(os.listdir(f'w11/p/{n}'))-6)
    for i in [k0]*4+list(range(k0,c)):
        x=cv2.resize(cv2.imread(f'ct/up/{r}_{s+i}.jpg'),(1280,720),interpolation=cv2.INTER_AREA)[:,:,::-1].transpose(2,0,1)[None].astype('float32')/255
        fg,a,*rec=S.run(None,{'src':x,'r1i':rec[0],'r2i':rec[1],'r3i':rec[2],'r4i':rec[3],'downsample_ratio':np.array([.4],'float32')})
        cv2.imwrite(f'w11/p/{n}/{i}.png',np.concatenate([fg[0][::-1],a[0]]).transpose(1,2,0).clip(0,1)*255,[cv2.IMWRITE_PNG_COMPRESSION,1])
    print(n,'ok',round(time.time()-t),flush=True)
