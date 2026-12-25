# Upscale (Real-ESRGAN compact, rebuilt as ONNX) + MiDaS depth for each source image -> work/NN.jpg, work/NN_d.png
import zipfile,pickle,io,sys,numpy as np,cv2,onnx,onnxruntime as rt
from onnx import helper as H,numpy_helper as N,TensorProto as T
def load(p):
    z=zipfile.ZipFile(p);r=[n for n in z.namelist() if n.endswith('data.pkl')][0];b=r[:-8]
    class St: pass
    def reb(s,o,size,stride,*a):
        return np.frombuffer(z.read(b+'data/'+s),'<f4')[o:o+int(np.prod(size))].reshape(size).copy()
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if n=='_rebuild_tensor_v2': return reb
            if n=='OrderedDict':
                from collections import OrderedDict;return OrderedDict
            if n=='FloatStorage': return St
            raise Exception((m,n))
        def persistent_load(s,i): assert i[1] is St;return i[2]
    return U(io.BytesIO(z.read(r))).load()['params']
def build(p):
    d=load(p);ids=sorted({int(k.split('.')[1]) for k in d});nd=[];ini=[];x='x'
    for i in ids:
        w=d[f'body.{i}.weight'];ini.append(N.from_array(w if w.ndim==4 else w.reshape(-1,1,1),f'w{i}'))
        if w.ndim==4: ini.append(N.from_array(d[f'body.{i}.bias'],f'b{i}'));nd.append(H.make_node('Conv',[x,f'w{i}',f'b{i}'],[f'o{i}'],pads=[1]*4))
        else: nd.append(H.make_node('PRelu',[x,f'w{i}'],[f'o{i}']))
        x=f'o{i}'
    ini.append(N.from_array(np.array([1,1,4,4],'float32'),'sc'))
    nd+=[H.make_node('DepthToSpace',[x],['ps'],blocksize=4,mode='CRD'),H.make_node('Resize',['x','','sc'],['up'],mode='nearest',nearest_mode='floor',coordinate_transformation_mode='asymmetric'),H.make_node('Add',['ps','up'],['y'])]
    g=H.make_graph(nd,'g',[H.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[H.make_tensor_value_info('y',T.FLOAT,None)],ini)
    m=H.make_model(g,opset_imports=[H.make_opsetid('',13)]);m.ir_version=8;return rt.InferenceSession(m.SerializeToString())
E_=build('models/esr.pth');M=rt.InferenceSession('models/midas.onnx');mi=M.get_inputs()[0]
def up(im):
    h,w=im.shape[:2];out=np.zeros((h*4,w*4,3),'uint8');t=384;p=16
    for y in range(0,h,t):
        for x in range(0,w,t):
            y0,x0,y1,x1=max(0,y-p),max(0,x-p),min(h,y+t+p),min(w,x+t+p)
            r=E_.run(None,{'x':(im[y0:y1,x0:x1,::-1]/255.).astype('f4').transpose(2,0,1)[None]})[0][0].transpose(1,2,0)[...,::-1]
            r=(r.clip(0,1)*255).round().astype('uint8');ye,xe=min(h,y+t),min(w,x+t)
            out[y*4:ye*4,x*4:xe*4]=r[(y-y0)*4:(ye-y0)*4,(x-x0)*4:(xe-x0)*4]
    return out
PX={'p1':4308099,'p2':4963448,'p3':4308091} # Pexels photo ids
for n in sys.argv[1:]:
    im=cv2.imread(f'img/{n}.jpg') if n[0]!='p' else cv2.imread(f'work/px/{PX[n]}.jpg');h,w=im.shape[:2]
    if n=='02': im=im[5:714];h=709
    W=4400;Hh=round(h*W/w);u=cv2.resize(up(im) if n[0]!='p' else im,(W,Hh),interpolation=cv2.INTER_AREA if n[0]!='p' else 2);l=cv2.resize(im,(W,Hh),interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite(f'work/{n}.jpg',cv2.addWeighted(u,.75,l,.25,0),[1,95])
    s=(cv2.resize(im,(384,384),interpolation=cv2.INTER_AREA)[...,::-1]/255.-[.485,.456,.406])/[.229,.224,.225]
    d=M.run(None,{mi.name:s.astype('f4').transpose(2,0,1)[None]})[0].squeeze();d=(d-d.min())/(d.max()-d.min())
    d=cv2.resize(d,(1100,round(Hh/4)),interpolation=cv2.INTER_CUBIC).clip(0,1);d=cv2.GaussianBlur(cv2.dilate(d,np.ones((9,9))),(0,0),7)
    cv2.imwrite(f'work/{n}_d.png',(d*65535).astype('uint16'));print(n,u.shape,flush=True)
