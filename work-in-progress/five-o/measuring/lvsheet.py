"lvsheet.py MODEL OUTDIR : for every part with pairs nobody compared yet: photo | model from the same side | its pieces in colours, and the pairs in a text file"
import sys,json,re,numpy as np,cv2 as cv,os
sys.path.insert(0,os.path.expanduser('~/.codex/skills/remaster-game-prop/scripts'))
import match_check as MC
name,out=sys.argv[1:3];V='@MODELS@/Vehicles/';os.makedirs(out,exist_ok=True)
J=json.load(open(V+name+'/R1/drawings.json',encoding='utf8'));t=open(V+name+'/R1/proof/match.txt',encoding='utf8',errors='replace').read()
z=np.load(f'@TEMP@/chk/{name}_0.npz');T=z['T']*1000;N=z['N'].astype(str);P={}
for l in t.splitlines():
 if l.startswith('MATCH ') and not 'pieces' in l[:0]:w,r=l[6:].split(': ',1);P.setdefault(w,[]).append(r.replace(' meet in view, but nobody read off the photo how they stand to each other (the model has',' ??').rstrip(')'))
n=0
for q in J['parts']:
 if q['part'] not in P:continue
 m=q['match']
 if 'photo' not in m:continue
 im=cv.imread(m['photo']);b=[int(v) for v in m['box']];im=im[b[1]:b[3],b[0]:b[2]] if im is not None else np.zeros((100,100,3),np.uint8)
 own=np.array([any(MC.fits(k,p) for p in q['pieces']) for k in N]) if hasattr(MC,'fits') else None
 K=N.copy();dr=[k for k in np.unique(N) if any(MC.fits(k,p) for p in (m.get('without') or {}))];keep=~np.isin(N,dr);F=MC.Front(T[keep],N[keep],own[keep],m['front'],turn=m.get('turn',0))
 sh=np.full(F.Z.shape+(3,),(170,178,181),np.uint8);on=F.I>=0;nn=F.n[F.I[on]];c=np.clip(.25+.6*np.abs(nn@(np.array([-.4,.5,.77]))),0,1)*235;sh[on]=c[:,None];e=np.abs(np.gradient(F.Z)[0])+np.abs(np.gradient(F.Z)[1]);sh[(e>4*F.h)&on]=(sh[(e>4*F.h)&on]*.45).astype(np.uint8)
 kd=np.array([MC.kind(k) if k else '' for k in F.U]);co=np.full_like(sh,255);ps={x for r in P[q['part']] if '??' in r for x in re.split(' and | \?\?',r)[:2]};lab=[]
 for i,k in enumerate(kd):
  if not k:continue
  h=abs(hash(k))%180;s_=190 if k in ps else 40;col=cv.cvtColor(np.uint8([[[h,s_,220]]]),cv.COLOR_HSV2BGR)[0,0];mm=F.C==i;co[mm]=col
 for k in sorted(ps):
  mm=np.isin(F.C,np.flatnonzero(kd==k))
  if mm.any():
   d=cv.distanceTransform(mm.astype(np.uint8),cv.DIST_L2,3);y,x=np.unravel_index(d.argmax(),d.shape);lab.append((k,x,y))
 H=760;g=[]
 for i_,I in enumerate((im,sh[::-1],co[::-1])):
  s=min(H/I.shape[0],860/I.shape[1]);R=cv.resize(I,None,fx=s,fy=s,interpolation=cv.INTER_AREA if s<1 else cv.INTER_CUBIC)
  if i_==2:
   for k,x,y in lab:p=(int(x*s),int((I.shape[0]-1-y)*s));cv.circle(R,p,3,(0,0,0),-1);cv.putText(R,k,(min(p[0]+4,R.shape[1]-90),p[1]-3),0,.5,(0,0,0),1,cv.LINE_AA)
  g.append(cv.copyMakeBorder(R,0,H-R.shape[0],0,8,cv.BORDER_CONSTANT,value=(255,255,255)))
 S=np.hstack(g);cv.imwrite(f'{out}/{n:02d}.jpg',S,[1,85]);print(n,q['part'],'|',os.path.basename(m['photo']));[print('   ',r) for r in P[q['part']]];n+=1
