import re,sys
s=open('doorfit.py',encoding='utf8').read()
s=s.replace("def frontcard(s,n,a,b,y0,y1):\n","def frontcard(s,n,a,b,y0,y1):\n P_=cardmap(a,b,y0)\n if s>0 and lod<1:\n  print('QF',np.round(P_(*QF),0).tolist());print('grid',{(x,y):np.round(P_((x,y))[0]).tolist() for x in(150,400,650,900) for y in(300,400,500,600,700,800)})\n",1)
open('_probe_doorfit.py','w',encoding='utf8').write(s)
