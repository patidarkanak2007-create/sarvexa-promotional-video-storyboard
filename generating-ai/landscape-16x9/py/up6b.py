import sys;src=open('py/up16.py').read()
src=src.replace("J=[(c,i) for c,a,b in((1,1.0,6.25),(2,1.75,7.0),(5,.5,5.0),(7,.5,4.75)) for i in range(round(a*24),round(b*24)+1)][r::4]","J=[(R,i) for R,Z in(((30,20,520,350),((5.0,6.4),(6.46,7.95),(8.04,8.92))),((80,20,570,350),((1.3,2.42),(2.5,3.6),(9.0,9.98)))) for a,b in Z for i in range(round(a*24),round(b*24)+1)][r::4]")
src=src.replace("for c,i in J:\n    p=f'ct/up/{c}_full_{i}.jpg'","for R,i in J:\n    c=6;p=f'ct/up/6_{R[0]}_{R[1]}_{i}.jpg'").replace("q=V[c][i];","q=V[c][min(i,len(V[c])-1)][R[1]:R[3],R[0]:R[2]];")
exec(src)
