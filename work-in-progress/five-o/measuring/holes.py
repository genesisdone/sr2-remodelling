import numpy as np,cv2 as cv
C="@MODELS@/Vehicles/cast/"
for n,o in(('v8manifold','_a'),('v8crossover','_b')):z=np.load(C+n+'.npz');np.savez(o+'.npz',V0=z['V0'],F0=z['F0'])
from mfover import view
def M(a,b):
 r=[]
 for f,c in((a,'#4a4b4e'),(b,'#c4c6c8')):d=np.load(f+'.npz');r.append((d['V0'],d['F0'],c))
 return r
for k,(v,(x0,y0,x1,y1)) in enumerate((('A',(80,20,1000,1062)),('B',(70,80,650,720)))):
 im,new=view(M('_a','_b'),v);_,old=view(M('_ao','_bo'),v);q=[i[y0:y1,x0:x1] for i in(im,old,new)];s=900/q[0].shape[0];q=[cv.resize(i,None,fx=s,fy=s,interpolation=cv.INTER_CUBIC) for i in q]
 for i,t in zip(q,('real part','before','now')):cv.rectangle(i,(0,0),(190,46),(255,255,255),-1);cv.putText(i,t,(12,33),0,1,(0,0,0),2)
 cv.imwrite(f'holes_{k}.jpg',np.hstack(q),[1,90])
