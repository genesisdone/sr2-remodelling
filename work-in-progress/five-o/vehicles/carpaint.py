"""Finishes shared by every vehicle part: castings, pressed steel, rust, oil, road dirt, rubber, plastics, chrome. A paint.py starts with
exec(compile((Path.cwd().parents[1]/'carpaint.py').read_text(encoding='utf8'),'carpaint','exec')), adds what only it needs and ends with run(globals())."""
from pathlib import Path
_s=(Path.cwd().parents[2]/'Ward/Bed/R1/paint.py').read_text(encoding='utf8');exec(compile(_s[:_s.rindex("if __name__")],'bed_paint','exec'))
cl=lambda p,k,i:n(p.S('SurfaceImperfections008',k=k,i=i))
BRD=Path('@WORKSPACE@')/'PrisonNext/Library/brands'
def rustcol(p,i=0):
 a=sat(.5+.35*cl(p,3.,41+i)+.25*n(p.S('Metal053C','Rust',6.,43+i)));return np.array([66,42,31],'f')*(1-a[...,None])+np.array([134,82,48],'f')*a[...,None]
PATCHED={k.split('~')[0] for k in I if '~' in k} # pieces the bake had to lay out again in part: patch and piece need one pattern
def solid(p,seed=None,must=False):
 "Scan patterns laid through the body in space, from the three straight directions, so they run on over every seam, patch and edge; one tone for all patches of a piece."
 k0=p.key.split('~')[0]
 if getattr(p,'solid',False) or not(must or k0 in PATCHED):return
 p.solid=True;p.sseed=p.seed=seed if seed is not None else zlib.crc32(k0.encode());S0=p.S;W=np.abs(p.N)**8+1e-6;W=np.float32(W/W.sum(2,keepdims=True));P=p.P
 def S(id_,kind='Opacity',k=4.,i=0,grain=False):
  if grain:return S0(id_,kind,k,i,grain)
  keep=p.su,p.sv;r=0;st=None
  for a,(u,v) in enumerate(((1,2),(0,2),(0,1))):
   if W[...,a].max()<.02:continue
   p.su,p.sv=P[...,u],P[...,v];q=S0(id_,kind,k,i);st=STAT.get(id(q));r=r+q*(W[...,a] if q.ndim==2 else W[...,a:a+1])
  p.su,p.sv=keep;r=np.float32(r)
  if st is not None:STAT[id(r)]=(weakref.ref(r),*st[1:])
  return r
 p.S=S
def mach(p,w,tone,rough=.5,met=1.,grain=1.,bump=5.,rust=0.,oil=.5,road=.25,chip=0.,under=(108,103,96),dust=1.,shade=.05):
 "One worn machine finish. rust, oil, road and chip say how much of each; met is how metallic the bare finish is."
 solid(p)
 g=np.random.default_rng(p.sseed);j=1+shade*g.uniform(-1,1);a=n(p.S('Metal041A','Color',5,62));b=cl(p,2.2,31);sand=n(cv.GaussianBlur(g.standard_normal(p.shape,dtype='f'),(0,0),max(.5,.3*p.s)))
 c=full(p,tone)*j*(1+grain*(.035*a+.035*b+.02*sand))[...,None];r=rough+.045*a+.02*b;m=np.full(p.shape,float(met),'f');h=.5+.004*bump*sand;s=p.slope('Plastic010',6,bump*1.4,4)
 if not w:return c,sat(r),m,sat(h),s
 q=soil(p);far=cl(p,.5,81);f2=cl(p,1.3,22)
 if chip:
  k=step(chip*(1.25*p.crest*(.55+.4*q.cloud)+.16+.12*far)+.24*spots(p,11,1.6,.5)-.72,0,.12);c=mix(c,.8*k,under);m=m*(1-k)+.7*k;r=r*(1-k)+.5*k;h=h-.05*k
 else:k=sat(p.crest*(.4+.5*q.cloud));c=c*(1+.12*k)[...,None];r=r-.05*k
 if rust:
  k=step(rust*(.50+.24*far+.20*f2+.7*p.crease+.5*sat(.8-p.ao)+.35*p.crest)+.16*spots(p,14,2.6,.5),.42,.86);c=c*(1-k[...,None])+rustcol(p)*k[...,None];r=r*(1-k)+.86*k;m=m*(1-k);h=h+.02*k*(1+.7*n(p.S('Metal053C','Rust',9.,45)))
  hal=sat(cv.GaussianBlur(k,(0,0),3.*p.s)-k)*sat(rust*1.5);c=mix(c,.4*hal,(118,82,54))
 k=sat(oil*(1.25*sat(.92-p.ao)*(.6+.5*q.film)+.75*p.crease+.30*sat(f2)*q.film+.16*sat(far)));c=mix(c,.78*k,(34,29,24));m=m*(1-.75*k);r=r*(1-k)+(.52+.12*q.speck)*k
 k=sat(road*(.55+.45*far+.35*f2+.5*p.crease+.35*sat(-p.N[...,2])));c=mix(c,.72*k,(112,99,82));m=m*(1-.8*k);r=r*(1-k)+.9*k;h=h+.015*k*n(p.S('SurfaceImperfections014',i=2))
 k=sat(dust*.55*sat(p.N[...,2])*(.35+.5*q.film+.35*q.speck)*sat(p.ao*1.3));c=mix(c,.6*k,(148,138,120));m=m*(1-.7*k);r=r*(1-k)+.88*k
 k=sat(q.scr*(.35+.4*q.cloud))*.5;c=c*(1+.10*k)[...,None]
 return c,sat(r),sat(m),sat(h),s
def chromed(p,w,wear=.4,tone=(196,197,198)):
 a=n(p.S('Metal009','Color',5,11,True));c=full(p,tone)*(1+.012*a)[...,None];r=.10+.012*a;m=np.ones(p.shape,'f');h=np.full(p.shape,.5,'f');s=np.zeros((*p.shape,2),'f')
 if not w:return c,r,m,h,s
 q=soil(p);far=cl(p,.5,81);k=sat(q.scr*(.5+.5*q.cloud));r=r+.16*k;c=c*(1-.06*k)[...,None];k=sat(.30+.3*far+.3*q.film);r=r+.13*k;c=mix(c,.10*k,(120,112,98))
 k=step(spots(p,21,1.1,.03*wear)+wear*.6*p.crease,0,.5);c=mix(c,.7*k,(96,68,46));m=m*(1-.7*k);r=r+.4*k;h=h-.03*k;k=sat(p.crease*(.6+.5*q.film)+.8*sat(.8-p.ao)*q.film);c=mix(c,.6*k,(58,50,41));m=m*(1-.6*k);r=r+.3*k
 return c,sat(r),sat(m),h,s
def rub_(p,w,base=(34,34,35),road=.35,relief=1.):
 c,r,m,h,s=rubberlike(p,w,base,.7)
 if w:q=soil(p);k=sat(road*(.5+.45*cl(p,.6,51)+.4*q.film+.4*p.crease));c=mix(c,.6*k,(112,100,84));r=r+.08*k
 return c,sat(r),m,h,s
bedplastic=plastic
def plas(p,w,base=(36,36,37),rough=.55,road=.2,relief=9.):
 solid(p)
 c,r,m,h,s=bedplastic(p,w,base,rough,relief=relief)
 if w:q=soil(p);k=sat(road*(.45+.45*cl(p,.7,51)+.5*q.film+.5*p.crease));c=mix(c,.55*k,(118,107,90));r=r+.12*k
 return c,sat(r),m,h,s
def cable(p,w,base,road=.2):c,r,m,h,s=plas(p,w,base,.46,road,4.);return c,r,m,h,s
def words(rows,W,H,k=10,fill=255,face='arialbd.ttf',bg=0):
 "Picture W x H mm (k pixels a mm) with rows of (text, middle x, middle y, height)."
 im=Image.new('L',(int(W*k),int(H*k)),bg);d=ImageDraw.Draw(im)
 for t,x,y,hh in rows:d.text((x*k,y*k),t,font=font(face,max(6,int(hh*k*1.36))),fill=fill,anchor='mm')
 return im
def readable(p,a,b,W,H,where=None):
 """Stops the painter when what it is about to print would come out as a mirror image on the model, and says so when it stands on its head.
 a grows in reading direction, b upwards; the bake says where every point of the sheet lies and which way it faces."""
 on=(np.abs(a)<W/2)&(np.abs(b)<H/2)&p.on.astype(bool)
 if where is not None:on&=np.asarray(where)>.5
 on[[0,-1]]=False;on[:,[0,-1]]=False
 if on.sum()<30 or min(p.shape)<4:return
 d=lambda q:np.stack(np.gradient(q)[::-1],-1);A_,B_=d(np.asarray(a,'f')),d(np.asarray(b,'f'));Py,Px=np.gradient(p.P,axis=(0,1));det=A_[...,0]*B_[...,1]-A_[...,1]*B_[...,0];ok=on&(np.abs(det)>1e-9)&(np.linalg.norm(Px,axis=2)<4/p.s)&(np.linalg.norm(Py,axis=2)<4/p.s)
 if ok.sum()<30:return
 q=np.where(np.abs(det)>1e-9,det,1)[...,None];ea=(Px*B_[...,1:]-Py*B_[...,:1])/q;eb=(-Px*A_[...,1:]+Py*A_[...,:1])/q
 if np.median((np.cross(ea,eb)*p.N).sum(2)[ok])<0:raise SystemExit(f'MIRRORED LETTERING on {p.key}: turn the sign of one of its two directions')
 if np.median(eb[...,2][ok])<-.5:print('  LETTERING STANDS ON ITS HEAD',p.key)
def onplane(p,im,W,H,a,b,where=None):
 "Picture of one channel laid where a and b (mm from its middle) say; outside is 0."
 readable(p,a,b,W,H,where);q=np.asarray(im).astype('f')/255;f=min(1.,p.s*1.6*W/q.shape[1]);q=cv.resize(q,None,fx=f,fy=f,interpolation=cv.INTER_AREA);return cv.remap(q,np.float32((a/W+.5)*q.shape[1]-.5),np.float32((.5-b/H)*q.shape[0]-.5),cv.INTER_LINEAR,borderMode=cv.BORDER_CONSTANT)
def logo(name,W,H):
 "Shape of one of the game's own logos, white on black, fitted into W x H mm."
 im=Image.open(BR/f'{name}.png' if (BR/f'{name}.png').exists() else BRD/'cut'/f'{name}.png');im=im.convert('L') if im.mode=='L' else im.convert('RGBA').getchannel('A');im=im.crop(im.getbbox());k=20;o=Image.new('L',(int(W*k),int(H*k)),0);f=min(W*k/im.width,H*k/im.height);im=im.resize((max(1,int(im.width*f)),max(1,int(im.height*f))),Image.LANCZOS);o.paste(im,((o.width-im.width)//2,(o.height-im.height)//2));return o
# --- what the drive and chassis parts are made of
ALU=(150,151,149);IRON=(92,88,84);BLK=(38,38,38)
castalu=lambda p,w:mach(p,w,ALU,.50,1.,1.1,7.,0.,.62,.16)
castaludark=lambda p,w:mach(p,w,(120,120,118),.58,1.,1.1,7.,.05,.75,.2,dust=0.)
castmag=lambda p,w:mach(p,w,(126,128,126),.56,.9,1.,7.,0.,.55,.12)
castiron=lambda p,w:mach(p,w,IRON,.62,.9,1.2,7.,.72,.45,.3)
ironrust=lambda p,w:mach(p,w,(84,76,70),.72,.7,1.2,8.,1.15,.15,.12)
rust_=ironrust
frame=lambda p,w:mach(p,w,(42,42,42),.52,.0,1.,5.,.34,.25,.55,chip=.55,under=(108,82,62))
plugsteel=lambda p,w:mach(p,w,(138,138,134),.42,1.,.8,3.,.32,.4,.22)
linesteel=lambda p,w:mach(p,w,(112,112,108),.48,.9,.8,2.,.45,.2,.35)
linegreen=lambda p,w:mach(p,w,(44,72,50),.45,0.,.6,2.,.2,.2,.35)
boltzinc=lambda p,w:mach(p,w,(142,139,126),.42,1.,.7,2.,.4,.45,.1)
boltrust=lambda p,w:mach(p,w,(100,86,74),.7,.8,1.,4.,1.05,.2,.05)
nutzinc=boltzinc
brass=lambda p,w:mach(p,w,(150,124,78),.42,1.,.8,2.,0.,.5,.2)
convertersteel=lambda p,w:mach(p,w,(120,122,124),.46,1.,1.,3.,.3,.35,.05)
def flexplate(p,w):
 "Pressed drive plate: starter teeth round the edge, light holes, rust film, bright rubbed bolt circle."
 c,r,m,h,s=mach(p,w,(74,74,74),.55,.6,1.,3.,.45,.35,.1);R=np.hypot(p.x,p.z);t=np.arctan2(p.z,p.x);tooth=step(R,166,167)*step(np.abs(((t*164/(2*np.pi))%1)-.5),.30,.18);c=mix(c,.7*tooth,(24,22,20));h=h-.3*tooth
 for n_,q,a,o in((8,150,7,.2),(4,118,11,.8),(6,62,5,.4)):
  u=((t-o)*n_/(2*np.pi)+.5)%1-.5;d=np.hypot(u*2*np.pi/n_*q,R-q);k=step(d,a,a-1.);c=mix(c,.9*k,(12,12,12));m=m*(1-k);r=r*(1-k)+.9*k
 return c,sat(r),sat(m),h,s
brushedalu=lambda p,w:mach(p,w,(158,159,158),.42,1.,1.,3.,0.,.18,.55)
coversteel=lambda p,w:mach(p,w,(78,78,76),.56,.5,1.,4.,.6,.45,.4)
pansteel=lambda p,w:mach(p,w,(108,108,104),.5,.9,1.,3.,.3,.75,.35)
panblack=lambda p,w:mach(p,w,(36,36,36),.44,0.,1.,3.,.24,.7,.35,chip=.5)
tankblack=lambda p,w:mach(p,w,(44,44,43),.5,0.,1.,5.,.2,.1,.65,chip=.35)
galv=lambda p,w:mach(p,w,(146,148,146),.48,.9,1.6,2.,.3,.1,.4)
exhaust=lambda p,w:mach(p,w,(122,112,100),.60,.85,1.2,4.,.62,.05,.35)
catsteel=lambda p,w:mach(p,w,(112,98,84),.62,.8,1.3,4.,.78,.0,.3)
muffler=lambda p,w:mach(p,w,(138,136,130),.55,.9,1.6,3.,.48,.0,.45)
shield=lambda p,w:mach(p,w,(140,138,132),.5,.95,1.4,3.,.42,.15,.2)
laminate=lambda p,w:mach(p,w,(90,72,54),.6,.7,1.,4.,.4,.5,.0)
soot=lambda p,w:dark(p,w)
rubber=lambda p,w:rub_(p,w)
def mouth(own,wall):
 "A pipe or hose whose flat ends are open: a dark bore inside a wall of `wall` mm."
 def f(p,w):
  c,r,m,h,s=own(p,w)
  if p.on.any() and min(p.t['w'],p.t['h'])>9 and p.N[p.on].std(0).max()<.02:
   d=cv.distanceTransform(np.pad(p.on.astype('u1'),1),cv.DIST_L2,5)[1:-1,1:-1]/p.s;k=step(d,wall-.4,wall+.4);c=mix(c,k,(9,9,9));m=m*(1-k);r=r*(1-k)+.95*k;h=h-.3*k
  return c,r,m,sat(h),s
 return f
pipemouth=mouth(lambda p,w:castalu(p,w),4.);hose=mouth(lambda p,w:rubber(p,w),3.4)
def loom(p,w):
 "Split corrugated wire sleeve: rings every 4 mm along it."
 c,r,m,h,s=plas(p,w,(33,33,34),.58,.35,6.);u=p.v if p.t['h']>p.t['w'] else p.u
 if max(p.t['w'],p.t['h'])>60:k=.5+.5*np.cos(u*2*np.pi/4.2);h=h+.14*k;c=c*(.72+.36*k)[...,None]
 return c,r,m,sat(h),s
plasticmatt=lambda p,w:plas(p,w,(37,37,38),.62,.25,12.)
plastic=lambda p,w:plas(p,w,(40,40,41),.5,.2)
plasticgrey=lambda p,w:plas(p,w,(92,93,92),.55,.2)
cablered=lambda p,w:cable(p,w,(140,36,30));cableblack=lambda p,w:cable(p,w,(32,32,33))
capyellow=lambda p,w:cable(p,w,(196,158,38))
springblack=lambda p,w:mach(p,w,(40,40,41),.42,0.,.8,3.,.3,.05,.45,chip=.4)
armgrey=lambda p,w:mach(p,w,(96,98,99),.50,.0,1.,5.,.42,.2,.5,chip=.45,under=(112,84,62)) # e-coated pressed arm
springblue=lambda p,w:mach(p,w,(40,42,46),.42,0.,.8,3.,.3,.05,.45,chip=.4)
caliper=lambda p,w:mach(p,w,(128,122,112),.62,.85,1.2,7.,.5,.2,.4)
brakepad=lambda p,w:mach(p,w,(62,56,52),.8,.1,1.3,10.,.3,.0,.4)
shock=lambda p,w:mach(p,w,(196,176,40) if False else (118,120,122),.40,.5,.6,3.,.2,.25,.45,chip=.3)
def pulley(p,w):
 "Black pulley, its grooves and face rubbed bright by the belt; grey rubber dust round it."
 c,r,m,h,s=mach(p,w,(48,48,49),.45,.3,.8,3.,.2,.35,.0,chip=.4);y=p.N[...,1];wall=sat(1.4-2*np.abs(y))
 g=wall*step(np.abs(((p.y/3.56)%1)-.5),.30,.16);h=h-.16*g;c=c*(1-.35*g)[...,None]
 if w:k=wall*(1-g)*.7*(p.P[p.on].std(0).max()>12 if p.on.any() else 1);c=mix(c,.6*k,(120,120,118));m=np.maximum(m,.7*k);r=r-.1*k
 return c,sat(r),sat(m),h,s
def belt(p,w):
 c,r,m,h,s=rub_(p,w,(36,36,37),.1);u=p.u if p.t['w']>p.t['h'] else p.v;v=p.v if p.t['w']>p.t['h'] else p.u
 if w:k=.35*sat(.5+.5*cl(p,2.,9));c=mix(c,k*.5,(70,69,67));r=r-.08*k
 return c,r,m,h,s
def filter_(p,w):
 "White oil filter with the maker's blue band."
 c,r,m,h,s=mach(p,w,(188,188,182),.38,0.,.5,2.,.05,.5,.1,chip=.2);W,H=p.t['w'],p.t['h']
 if W>150 and H>40:
  u=(p.u%(W/2))-W/4;b=step(np.abs(p.v-H*.5),H*.30,H*.30-.5);l=onplane(p,logo('lockup',30,16),30,16,u+18,-(p.v-H*.5));t=onplane(p,words([('OIL FILTER',21,5,5.),('U-820S',21,12.6,4.4)],42,17,16),42,17,u-20,-(p.v-H*.5));d=.75 if w else 1.;c=mix(c,b*d,(26,52,108));c=mix(c,np.maximum(l,t)*b*d,(206,206,200))
 return c,r,m,h,s
globals()['filter']=filter_
def capblack(p,w):
 c,r,m,h,s=plas(p,w,(33,33,34),.5,.15)
 if np.abs(p.N[p.on]).mean(0).max()>.9 and p.t['grain']=='round' and p.t['w']>50:
  t=onplane(p,words([('ENGINE OIL',25,17,5.),('5W-20',25,27,8.)],50,40,16),50,40,p.u-p.t['w']/2,p.v-p.t['h']/2);c=mix(c,(.8 if w else 1.)*t,(214,172,44));h=h+.05*t
 return c,r,m,h,s
def rotor(p,w):
 "Brake disc: ring swept bright by the pads with fine circles, rust everywhere the pads do not reach."
 front=p.y.mean()<0;c,r,m,h,s=mach(p,w,(150,148,145),.36,1.,.8,2.,0.,.0,.05);R=np.hypot(p.y-(-1456.5 if front else 1456.5),p.z-333);lo,hi=(92,153) if front else (106,144);face=(np.abs(p.N[...,0])>.8)*step(R,lo,lo+2)*step(R,hi+1.5,hi)
 g=np.random.default_rng(3);tb=cv.GaussianBlur(g.standard_normal((1,2400)).astype('f'),(0,0),1.2)[0];tb/=tb.std();ln=np.interp(R*10,np.arange(2400),tb)*face
 if not w:return c,sat(r),m,h,s
 c=c*(1+.05*ln)[...,None];r=r+.03*ln;h=h+.006*ln;k=1-face;rc=rustcol(p);k2=k*sat(.82+.2*cl(p,1.3,22));c=c*(1-k2[...,None])+rc*k2[...,None];r=r*(1-k2)+.86*k2;m=m*(1-k2);k=face*sat(.10+.12*cl(p,.8,5));c=mix(c,k,(118,84,56));r=r+.2*k
 return c,sat(r),sat(m),h,s
