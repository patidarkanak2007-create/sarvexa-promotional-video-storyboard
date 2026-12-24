import math
PPU=230.; BASEY=1290; GH=960          # px per unit, screen y of ground line, ground render height
import cv2 as _c,os as _o
_h=_c.imread(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'santa.png'),-1).shape[1]; K=_h/1536
SS=.88/K; LS=.68/K; S_BASE=746*K; L_BASE=(1482-772)*K-0
SANTAX=-90; SLX=2560
def ss(a,b,t): t=max(0,min(1,(t-a)/(b-a))); return t*t*t*(t*(6*t-15)+10)
TUG=[.25,1.25,2.25,3.25,4.25,5.25,6.25]
def effort(t): return min(1,max(0,sum(math.sin(math.pi*min(1,max(0,(t-a)/.85)))**1.3 for a in TUG)))
def drag(t): return sum(22*ss(a+.12,a+.6,t) for a in TUG)
def sleighx(t): return SLX+150-drag(t)
def camx(t): return ss(2.0,4.0,t)*SLX
