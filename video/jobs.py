j=[('en',0,5,'s0'),('en',5,10,'s1'),('en',10,15,'s2'),('en',91,95.5,'s3'),('en',95.5,100,'s4')]
c=[15,23,30,37,44,51,58,65,72,79,85,91]
for l in('hi','en'):
    j+=[(l,a,b,f'{l}{k:02d}') for k,(a,b) in enumerate(zip(c,c[1:]))]
for l,a,b,n in j: print(l,a,b,f'seg2/{n}.mp4')
