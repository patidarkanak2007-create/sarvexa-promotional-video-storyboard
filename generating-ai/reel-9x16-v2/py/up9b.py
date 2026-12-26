src=open('py/up16.py').read()
src=src.replace("J=[(c,i) for c,a,b in((1,1.0,6.25),(2,1.75,7.0),(5,.5,5.0),(7,.5,4.75)) for i in range(round(a*24),round(b*24)+1)][r::4]","J=[((175,0,415,360),i) for i in range(193,240)][r::4]")
src=src.replace("for c,i in J:\n    p=f'ct/up/{c}_full_{i}.jpg'","for R,i in J:\n    c=9;p=f'ct/up/9_{R[0]}_{R[1]}_{i}.jpg'").replace("q=V[c][i];","q=V[c][i][R[1]:R[3],R[0]:R[2]];")
exec(src)
