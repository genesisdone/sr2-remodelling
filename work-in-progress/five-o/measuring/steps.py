"steps.py PART: every step the photo check asks for, its two sides marked on two solved photos -> lists/steps_PART.jpg (a mark that lies on the same thing in both photos has the right depth)"
import sys,json,re;sys.path.insert(0,'@TOOL@/checks')
import numpy as np,cv2
import match_check as M
from pl import *
from scipy import ndimage as nd
O=np.array([0,-209.5,431.]);D='@MODELS@/Vehicles/V8Intake/R1/'
J=json.load(open(D+'drawings.json',encoding='utf8'));d=np.load('@TEMP@/chk/V8Intake_0.npz');T0=d['T']*1000;N0=d['N'].astype(object)
want=sys.argv[1];q=[p for p in J['parts'] if p['part']==want][0];m=q['match'];names=sorted(set(N0));own=[k for k in names if M.fits(k,q['pieces'])];off=list(m.get('without',{}))
s_=np.array([not(M.fits(k,off) and k not in own) for k in N0]);T,N=T0[s_],N0[s_];F=M.Front(T,N,np.isin(N,own),m['front'],turn=m.get('turn',0))
pairs=[]
for l in open(D+'proof/m1.txt',encoding='utf8'):
 if not l.startswith('MATCH '+want+':'):continue
 a=re.search(r': (\S+) and (\S+) (?:meet in view|do not)',l) or re.search(r': (\S+) is .* against (\S+),',l)
 if a:pairs.append(a.groups())
ph_=sys.argv[2].split(',');o=[]
def cam(v,p):return pr(CAM[v],np.asarray(p,float),v)[0]
for a,b in pairs:
 k=lambda z:F.mask([z]) if '*' in z or z in names else F.mask([n for n in names if M.kind(n)==z])
 A,B=k(a),k(b)
 if not A.any() or not B.any():print(a,b,'not in view');continue
 v=F.level(A,B);h=F.h;db=nd.distance_transform_edt(~B)*h;da=nd.distance_transform_edt(~A)*h;ea=nd.distance_transform_edt(A)*h;eb=nd.distance_transform_edt(B)*h
 near=A&(db<max(3,4*h));ds=nd.distance_transform_edt(~near)*h if near.any() else db
 def pick(S,e):
  w=np.where(S,np.minimum(e,4)-.35*ds,-1e9);y,x=np.unravel_index(w.argmax(),w.shape);return np.array([F.lo[0]+x*h,F.lo[1]+y*h,F.Z[y,x]])@F.B.T-O
 p,r=pick(A,ea),pick(B,eb);row=[]
 for c in ph_:
  im=cv2.imread(S+c+'.png');x,y=cam(c,(p+r)/2);im=cv2.copyMakeBorder(im,150,150,150,150,cv2.BORDER_CONSTANT);x,y=int(x)+150,int(y)+150
  for P_,col in((p,(0,0,255)),(r,(255,120,0))):
   u=cam(c,P_)+150;cv2.drawMarker(im,tuple(int(i) for i in u),col,cv2.MARKER_CROSS,14,1)
  x=int(np.clip(x,110,im.shape[1]-110));y=int(np.clip(y,85,im.shape[0]-85));row.append(cv2.resize(im[y-85:y+85,x-110:x+110],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC))
 g=np.hstack(row);cv2.putText(g,f'{a}(red) / {b}(blue) {v if v is None else round(v,1)}',(6,18),0,.55,(255,255,255),3);cv2.putText(g,f'{a}(red) / {b}(blue) {v if v is None else round(v,1)}',(6,18),0,.55,(0,0,0),1);o.append(g)
o+=[0*o[0]]*(-len(o)%2);cv2.imwrite('lists/steps_'+want.replace(' ','_')+'.jpg',np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]))
