t=open('doorfit.py',encoding='utf8').read()
def R(x,y,n=1):
 global t;c=t.count(x);assert c==n,(c,x[:90]);t=t.replace(x,y)
i=t.index("def well(name,f,a,b,sq=None):");j=t.index("def mirrorpad(",i)
t=t[:i]+'''GAP=1. # open slot round a window key, read off single/switchkey.png (8 of 145 pixels of a 19 mm key)
def well(name,f,a,b,sq=None):
 "The dark housing seen through the open slot round a key: near by a real hole in the plate, farther off its rim."
 o=loopz(STAD(a+GAP,b+GAP,_n(7,5,3))) if sq is None else rnd(np.array([(-a,-b),(a,-b),(a,b),(-a,b)],float),[sq]*4,3)
 if lod<1:
  with part(name,1,face=f.z):sheet('r','plasticdark',np.array([f(o[:,0],o[:,1],z) for z in(0.,-5.2)]),'Trim',.4,'u',1,(2,5),rows=(0,1),cols=range(len(o)),even=True);poly('f','plasticdark',f(o[:-1,0],o[:-1,1],-5.2),o[:-1],[],'Trim','u',.6)
 else:
  with part(name,1,face=f.z):sheet('r','plasticdark',np.array([f(o[:,0]*k,o[:,1]*k,z) for k,z in((1.0,.15),(.94,-2.4))]),'Trim',.4,'u',1,(2,5),rows=range(2),even=True)
 return f(o[:-1,0],o[:-1,1],0*o[:-1,0])
'''+t[j:]
# knob in the middle of its well: 2.9 mm of floor beside it, about 2 mm at the two ends
R("k_=c_(L_((172,1058),(562,1058),(562,1458),(172,1458))","k_=c_(L_((173,1093),(563,1093),(563,1493),(173,1493))")
R("(('w',w,-1.6),('s',sl,-2.6))","(('w',w,-2.2),('s',sl,-4.))")
R("R_=[(1.,-1.8),(1.,1.),(.975,8.6)","R_=[(1.,-2.4),(1.,1.),(.975,8.6)")
i=t.index(" lofted(f'switchplate{n}','trimgrey'");t=t[:i]+" PL=np.array(S_);HO=[]\n"+t[t.index("\n",i)+1:]
R("well(f'switchwell{n}{j}',h,a_,b_);","HO.append(well(f'switchwell{n}{j}',h,a_,b_));")
R("  if s>0:f=loc(789,.40);" if "  if s>0:f=loc(789,.40);" in t else " if s>0:f=loc(789,.40);"," if s>0:f=loc(789,.40);")
R("Fr(f.o,f.x*cs-f.y*sn,f.y*cs+f.x*sn),n)\n","""(fm:=Fr(f.o,f.x*cs-f.y*sn,f.y*cs+f.x*sn)),n);e_=1. if np.cross(fm.x,fm.y)@fm.z>0 else -1.;o=rnd(np.array([((v-1445)*.0478,(407-u)*.0478*e_) for u,v in((60,1020),(755,1020),(757,1330),(700,1865),(120,1865),(58,1330))][::-1],float),[6]*6,2);HO.append(fm(o[:-1,0],o[:-1,1],0*o[:-1,0]))
 # the plate: a shell round the front, under and at both ends; its flat top is one face with the openings of the keys cut through it
 zt_=PL[:,:,2].max(1);q0=PL[0,:-1];ix=np.nonzero(q0[:,2]>zt_[0]-.01)[0];d_=np.abs(q0[ix,0]-s*X0);ia,ib=int(ix[d_.argmax()]),int(ix[d_.argmin()]);N_=len(q0);run=[(ib+k)%N_ for k in range((ia-ib)%N_+1)];run=run if len(run)>3 else [(ib-k)%N_ for k in range((ib-ia)%N_+1)]
 with part(f'switchplate{n}',3):
  _,c=sheet('w','trimgrey',PL[:,run],'Trim',(.4,1.2,2.2,3.)[lod],'u',1.,(7,6));rr=thin(PL[:,[ia,ib]],TOL[lod]*(.4,1.2,2.2,3.)[lod]);W=np.concatenate([PL[:,ia],PL[::-1,ib]]);U=np.stack([W[:,1],-s*W[:,0]],1);H=[]
  for h in HO if lod<1 else ():
   h=h.copy();h[:,2]=[zs((v-ya)/(yb-ya)) for v in h[:,1]];H.append((h,np.stack([h[:,1],-s*h[:,0]],1)))
  poly('t','trimgrey',W,U,H,'Trim')
  for i_,nm in((0,'a'),(-1,'b')):q=PL[i_][:-1];poly(nm,'trimgrey',q,np.stack([q[:,0],q[:,2]],1),[],'Trim')
 if lod<1:
  from itertools import combinations as _cb
  for (i_,p_),(j_,q_) in _cb(enumerate(HO),2):
   dd=np.linalg.norm(p_[:,None]-q_[None],axis=2).min()
   if dd<1.5:print('HOLES TOO CLOSE',n,i_,j_,round(float(dd),2))
""")
R("disc(f'releasebutton{n}','switchblack',at(c[0,0],16,z_+4),[(11,-1),(11,1.6),(9.4,1.8),(8.6,.4),(8.2,.4),(8,3.6),(6.4,4.6),(0,4.2)],(-s,0,0),20,mat='Trim',tol=.6,upto=2)","disc(f'releasering{n}','switchblack',at(c[0,0],16,z_+4),[(12.,-1),(12.,1.4),(11.2,2.6),(9.6,3.),(8.4,2.4),(8.1,1.4),(8.1,-.6),(0,-.6)] if lod<2 else [(12.,-1),(11.2,2.6),(6.,2.6)],(-s,0,0),20,mat='Trim',tol=.6,upto=2);disc(f'releasebutton{n}','switchblack',at(c[0,0],16,z_+4),[(7.3,-.8),(7.3,4.6),(6.2,5.8),(0,5.8)],(-s,0,0),20,mat='Trim',tol=.6,upto=2)")
open('doorfit.py','w',encoding='utf8').write(t)
m=open('doormatch.py',encoding='utf8').read()
def M(x,y,n=1):
 global m;c=m.count(x);assert c==n,(c,x[:80]);m=m.replace(x,y)
M("'window switch, lock switch and their plate':mt(X10,[700,760,860,880],TOP,","'window switch, lock switch and their plate':mt(X10,[700,760,860,880],TOP,buttons=[{'on':'switchkey[LR][0-9]','in':'switchplate*','mm':1.,'deep':3,'tol':.5}],")
M("'mirror switch':mt(SG+'mirrorswitch.png',[0,0,255,305],[0,0,1],","'mirror switch':mt(SG+'mirrorswitch.png',[0,0,255,305],[0,0,1],buttons=[{'on':'mirrorkey[LR]','in':'mirrorwell*','mm':2.4,'deep':2,'tol':1.}],")
M("'luggage lid switch':mt(W,[1000,1320,1160,1420],IN,level=[lv('releasebutton*','releaseblock*',2.5,'shiny button standing out of its round black ring (single/lidswitch.png)',2.5)],size=[dict(on='releasebutton*',of='releasecover*',wide=.52,high=.52,tol=.2)])","'luggage lid switch':mt(W,[1000,1320,1160,1420],IN,buttons=[{'on':'releasebutton[LR]','in':'releasering*','mm':.8,'deep':2,'tol':.5}],level=[lv('releasebutton*','releasering*',2.8,'button standing out of its round black ring (single/lidswitch.png)',1.5),lv('releasering*','releaseblock*',2.6,'rounded ring lying on the block',1.5)],size=[dict(on='releasering*',of='releasecover*',wide=.52,high=.52,tol=.2)])")
open('doormatch.py','w',encoding='utf8').write(m)
d=open('doorlists.py',encoding='utf8').read()
for x,y in(("[('round button in a sunk ring','releasebutton*')","[('round button standing in a rounded ring','releasering*'),('open slot between button and ring','releasebutton*')"),
 ("source=G['photos'].get(pic) or next(v for z,v in G['photos'].items() if t[4].startswith(z))","source=G['photos'].get(pic) or doormatch._S.get(pic[:-4],{}).get('source') or next(v for z,v in G['photos'].items() if t[4].startswith(z))")):assert d.count(x)==1,x[:60];d=d.replace(x,y)
open('doorlists.py','w',encoding='utf8').write(d)
