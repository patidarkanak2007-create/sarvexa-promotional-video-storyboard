from al import *
J=[(3,'11194551',0,8),(3,'11194551',14,21),(3,'10149181',2,31),(10,'10271743',0,18),(10,'10271743',28,31.2),(5,'10515026',9,15.5)]
if __name__=='__main__':
  R=list(ProcessPoolExecutor(4).map(al,J));json.dump(R,open('al2.json','w'))
  for r in R:print(*r[:7])
