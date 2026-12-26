"lever.py OUT [npz|dump]: the lever over its six solved photos"
import sys,cv2
from levon import *
import pl
o,src=sys.argv[1],sys.argv[2];K={};d=np.load('@TEMP@/chk/V8Intake_0.npz');T=d['T']*1000-np.array([0,-209.5,431.]);N=d['N'].astype(str);M=[]
C={'throttle':'#8f938f','intakehead':'#b9bcc0','leverarm':'#c9a440','levercam':'#26272a','leverspring':'#3a4a80','stopscrew':'#77797c','sensor':'#303034','butterfly':'#c9a94a','leverpin':'#d8c890','leverseat':'#d8b060','levergrommet':'#111111','leverhub':'#222222','lever':'#777777'}
for n in np.unique(N):
 k=[c for c in C if n.startswith(c)]
 if k and not(src=='npz' and n.startswith('lever') and not n.startswith('leverspring')):g=T[N==n].reshape(-1,3);M.append((g,np.arange(len(g)).reshape(-1,3),C[max(k,key=len)]))
if src=='npz':
 for f,c in(('leverplate','leverarm'),('levercam','levercam')):z=np.load('@MODELS@/Vehicles/cast/'+f+'.npz');M.append((z['V0'],z['F0'],C[c]))
B={'4611':(840,440,1070,770),'4713':(840,370,1080,700),'4617':(800,80,1080,320),'4647':(820,70,1190,570),'4649':(20,150,360,730),'4633':(480,560,760,800)}
R=[]
for v in B:over(M,[v],'lists/_t.jpg',{v:B[v]},2);i=cv2.imread('lists/_t.jpg');R.append(cv2.resize(i,None,fx=640/i.shape[0],fy=640/i.shape[0]))
r=[np.hstack(R[i:i+2]) for i in(0,2,4)];w=max(i.shape[1] for i in r);cv2.imwrite(o,np.vstack([cv2.copyMakeBorder(i,0,6,0,w-i.shape[1],0) for i in r]))
