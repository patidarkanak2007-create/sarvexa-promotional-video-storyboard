# extract graded 1080x1920 frame sequences at 30fps from real footage (source 24fps, retimed by time)
import subprocess as s,os
G="eq=contrast=1.08:saturation=1.05:brightness=-0.01,colorbalance=rs=0.02:bs=0.05:rh=0.03:bh=0.04"
J=[('keys','hq_41276.mp4',14.7,3.6,'crop=1215:2160:{x}:0'.format(x=640),''),
   ('edit','hq_41274.mp4',4.6,5.0,'crop=1215:2160:700:0',''),
   ('phones','hq_41294.mp4',2,3.0,'null',''),
   ('shoot','hq_50641.mp4',8.4,3.0,'crop=608:1080:560:0',''),
   ('lens','hq_50635.mp4',1.0,3.0,'crop=608:1080:640:0','')]
for n,f,t,d,c,_ in J:
    os.makedirs(f'www/seq/{n}',exist_ok=True)
    s.run(['ffmpeg','-v','error','-y','-ss',str(t),'-t',str(d),'-i','dl/'+f,'-vf',f'{c},fps=30,scale=1080:1920:flags=lanczos,{G}','-q:v','2',f'www/seq/{n}/%04d.jpg'],check=True)
    print(n,len(os.listdir(f'www/seq/{n}')))
