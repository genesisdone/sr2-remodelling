"python ovd.py OUT photo[:x0,y0,x1,y1] ... : the whole intake top of the last dump drawn through the solved cameras"
import sys;from pl import *
d=np.load('@TEMP@/chk/V8Intake_0.npz');T=d['T']*1000;K=d['N'].astype(str);T=T-np.array([0,-209.5,431.])
COL=[('canister','#1c1c1e'),('returnpipe','#7a5040'),('returnbody','#5d5650'),('idlemotor','#d8d8da'),('idlebody','#c2bfb8'),('idlenipple','#cfd0d2'),('idlepipe','#cfd0d2'),('idlebead','#cfd0d2'),('idle','#1c1c1e'),('flangelabel','#f2f2ee'),('intakehead','#c9c6bf'),('throttle','#aaa396'),('lever','#2a2a2c'),('butterfly','#b99a4a'),('flap','#444444'),('sensor','#1c1c1e'),('cablebracket','#38383c'),('portbig','#cfd0d2'),('port','#1c1c1e'),('hosesleeve','#1c1c1e'),('stopscrew','#333333')]
GOLD=('leverarm','leverstrap','levertab','leverpin','leverpinhead');SK=('cablebracket','bracketbolt','bracketnut','bracketpost','returnpipe','idlewire')
M=[]
for q in np.unique(K):
 c=next((c for k,c in COL if q.startswith(k)),'#c9a94a' if any(w in q for w in('bolt','stud','screw','tail','nut')) else None)
 if c is None or q.startswith(('rail','inj','coil','cross','neck','run','crash','post','reg','loom','temp','mouth')):continue
 if q in GOLD:c='#b08f45'
 if q=='leverspring':c='#2c3f6e'
 if q.startswith(SK) and 'car' not in sys.argv[1]:continue
 g=T[K==q].reshape(-1,3);V,I=np.unique(g.round(3),axis=0,return_inverse=True);M.append((V,I.reshape(-1,3),c))
b={};v=[]
for a in sys.argv[2:]:
 n,_,q=a.partition(':');v.append(n)
 if q:b[n]=[int(i) for i in q.split(',')]
over(M,v,sys.argv[1],b)
