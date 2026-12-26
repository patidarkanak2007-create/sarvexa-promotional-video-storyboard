from al import *
if __name__=='__main__':
  R=list(ProcessPoolExecutor(3).map(al,[(10,'10271743',0,18.5),(10,'10271743',2,18.5),(10,'10271743',27.8,31.2)]));json.dump(R,open('al3.json','w'))
  for r in R:print(*r[:7])
