"""python -X utf8 paint.py [sheet names] [clean] [worn]. Oxygen trolley: grey-green bottle enamel with a green band, grey powder paint, chromed valve, rubber and plastic."""
from math import pi
from pathlib import Path
_s=(Path.cwd().parents[1]/'Bed/R1/paint.py').read_text(encoding='utf8');exec(compile(_s[:_s.rindex("if __name__")],'bed_paint','exec'))
cl=lambda p,k,i:n(p.S('SurfaceImperfections008',k=k,i=i))
def arcs(p,x,y,seed,n_,W_,H_,L,b,ang=.5):
 "Marks left by things pushed across a flat face: long, bent, each its own weight."
 g=np.random.default_rng(seed);k=np.zeros(p.shape,'f')
 for _ in range(n_):
  x0,y0,l,w,an,cu,t=g.uniform(-W_,W_),g.uniform(-H_,H_),g.uniform(*L),g.uniform(*b),g.normal(0,ang),g.normal(0,.0012),g.uniform(.3,1.);u=(x-x0)*np.cos(an)+(y-y0)*np.sin(an);v=-(x-x0)*np.sin(an)+(y-y0)*np.cos(an)-cu*u*u;k=np.maximum(k,t*ga(v,w)*step(np.abs(u),l*.5,l*.3))
 return k*sat(.45+.4*cl(p,2.2,seed))
def chipped(p,q,c,r,m,h,bias,rust,mm=3.6,prime=(148,147,141)):
 ch=step(bias+.30*spots(p,11,mm,.5)-.90,0,.10);ch=np.maximum(ch,.9*step(spots(p,15,mm,.006)-.6*(1-sat(.2+q.cloud)),0,.35));deep=step(spots(p,12,mm*.6,.5),-.1,.5)*ch;ru=step(spots(p,14,mm*.8,.35)+rust,0,.5)*deep
 t=full(p,prime);t=mix(t,deep,(122,119,113));t=mix(t,ru,(108,64,38));c=c*(1-ch[...,None])+t*ch[...,None];r=r*(1-ch)+.58*ch;m=m+.55*ch*deep*(1-ru);h=h-.09*ch;halo=sat(cv.GaussianBlur(ru,(0,0),2.2*p.s)*1.7-ch);return mix(c,.45*halo,(128,86,54)),r+.1*halo,sat(m),h
def paintc(p,w,base):
 a=n(p.S('PaintedMetal014','Roughness',6,61));c=full(p,base)*(1+.012*n(p.S('Metal041A','Color',5,62))+.008*a)[...,None];r=.46+.035*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.004*a;s=1.*p.slope('Plastic010',4,7.,64);return c,r,m,h,s
def black(p,w):
 c,r,m,h,s=plastic(p,w,(40,40,39),.52,relief=7.)
 if w:q=soil(p);k=sat(p.N[...,2])*sat(.5+.5*q.film);c=mix(c,.42*k,(114,105,91));k=sat(p.crest*(.8+.5*q.cloud));c=mix(c,.5*k,(120,117,110))
 return c,sat(r),m,h,s
def zinc(p,w):
 c,r,m,h,s=metal(p,w,(154,154,149),'Metal041A',5.,2.2,.40,.06,.5,1.2,.8)
 if w and p.z.mean()<120:
  q=soil(p);k=sat(.25+.5*q.film);c=mix(c,.35*k,(92,84,71));m=m*(1-.4*k);r=r+.14*k
  if p.key.startswith('race'):k=ga(p.z-92,2.4)*sat(.6+.5*q.cloud);c=mix(c,.85*k,(38,33,27));m=m*(1-.7*k)
 return c,sat(r),sat(m),h,s

RT=81.
def turnat(p):return np.degrees(np.arctan2(p.y,p.x))
def around(a,a0):return (a-a0+180)%360-180
def tank(p,w):
 "Pale grey-green enamel over aluminium, one green band painted on by hand, stamped shoulder."
 c,r,m,h,s=paintc(p,w,(156,167,157));r=r-.10;x,y,z=p.x,p.y,p.z;a=turnat(p);R=np.hypot(x,y)
 n1=cl(p,.7,71);n2=cl(p,2.4,72)
 # green band, brushed, edges uneven, older coat showing at the rim
 ed=1.1*n1+.5*n2;band=step(z,338+ed,338.6+ed)*step(z,382+.8*ed,381.4+.8*ed);old=step(z,335,335.8)*step(z,385,384.2)*(1-band);st=n(p.S('Metal041A','Color',5,90))
 c=mix(c,.85*old,(120,142,124));c=c*(1-band[...,None])+full(p,(62,107,77))*(1+.05*st+.03*n1)[...,None]*band[...,None];h=h+.05*band+.02*old+.012*st*band;r=r+(.05+.02*st)*band
 # stamped line round the shoulder
 k=26;t='DOT-3AL2015   M070639   ULTOR   09 98 +';im=Image.new('L',(300*k,9*k),0);d=ImageDraw.Draw(im);d.text((3*k,4.5*k),t,font=font('consolab.ttf',int(7.4*k)),fill=255,anchor='lm')
 zs=712.;u=np.radians(around(a,-90))*77.+100;on=(np.abs(z-zs)<4.4)&(u>0)&(u<300)&(R>60);T=stamp(p,im,300.,9.,np.clip(u,0,300),np.clip(4.5+(z-zs)*1.,0,9))/255*on;T=cv.GaussianBlur(np.ascontiguousarray(T.astype('f')),(0,0),.5);h=h-.30*T;c=c*(1-.18*T)[...,None]
 if not w:return c,sat(r),m,h,s
 q=soil(p);f=cl(p,.5,81);f2=cl(p,1.3,22);up=step(z,420,680)
 c=c*(1+.035*q.cloud+.035*f+.05*up*sat(.5+.5*f))[...,None];c=c*(1-sat(.4+.4*f)[...,None]*np.array([.0,.02,.06],'f'));r=r+.05*up*sat(.5+.5*f)
 # hoops: polished to bare aluminium where the band and the cup rub, more on the side away from the post
 bare=np.maximum(ga(z-584,9.5)*sat(.55+.5*f2+.35*np.sin(np.radians(a)*1.+1.2)),ga(z-108,7)*sat(.5+.5*f2));bare=np.maximum(bare,.95*ga(around(a,90)*RT*np.pi/180,3.2)*step(z,100,130)*step(z,690,660)*sat(.25+.6*f2))
 bare=step(bare+.18*n2,.55,.72)
 # chips to metal, dents at the lower third
 g=np.random.default_rng(12);u=np.radians(around(a,0))*RT;ch=np.zeros(p.shape,'f')
 for A,Z,S in((-128,196,11),(-40,232,8),(-100,152,6),(60,300,9),(-150,420,5),(-70,655,7),(20,128,12),(-10,505,6)):
  du=np.radians(around(a,A))*RT;ang=np.arctan2(z-Z,du);rr_=np.hypot(du*g.uniform(.7,1.3),(z-Z)*g.uniform(.6,1.2))+S*.22*np.sin(3*ang+A)+S*.14*np.sin(7*ang)+1.1*n2;ch=np.maximum(ch,step(rr_,S*.55,S*.45))
 ch=np.maximum(ch,step(spots(p,11,3.,.05)+.5*step(z,260,110)-.35,0,.12)*.9);ch=np.maximum(ch,step(p.crest*(1.1+.5*q.cloud)+.25*f2,.75,.95))
 for A,Z,S,D in((-118,262,26,1.),(35,205,20,.8),(-60,700,15,.6)):h=h-D*.55*ga(np.hypot(np.radians(around(a,A))*RT,(z-Z)*.8),S*.5)
 met=np.maximum(bare,ch);mt=full(p,(158,158,153))*(1+.05*n(p.S('Metal009','Color',5,55)))[...,None];halo=sat(cv.GaussianBlur(met,(0,0),1.6*p.s)*1.5-met)
 c=c*(1-met[...,None])+mt*met[...,None];c=mix(c,.35*halo,(118,120,108));m=np.maximum(m,.85*met);r=r*(1-met)+(.40+.05*n2)*met;h=h-.07*met
 # long marks from sliding the bottle in and out of the hoops
 k=arcs(p,z,u,31,120,800,250,(40,260),(.25,1.1),.02)*step(z,96,120)*step(z,700,640);c=mix(c,.42*k,(92,96,90));r=r+.10*k;h=h-.02*k
 k=arcs(p,z,u,37,14,700,250,(12,70),(.8,2.4),.5);c=mix(c,.55*k,(58,59,56));r=r-.03*k # black rubber scuffs
 # brown square of old label glue beside the contents label, dust on it
 du=np.radians(around(a,-4))*RT;e=np.maximum(np.abs(du)-19,np.abs(z-452)-30)+1.6*n1;k=step(e,1,-1.5)*sat(.45+.5*n2+.2*q.cloud);c=mix(c,.42*k,(134,116,84));r=r+.18*k;k=ga(e,.8);c=mix(c,.5*k,(104,88,62))
 # runs under the band hoop, dirt line above the cup, dust on the shoulder
 dr=n(cv.GaussianBlur(np.random.default_rng(6).standard_normal(p.shape,dtype='f'),(0,0),sigmaX=max(.5,1.4*p.s),sigmaY=max(1,24*p.s)));k=step(z,572,560)*step(z,430,565)*step(dr,1.0,2.0)*.8;c=mix(c,.45*k,(110,98,74))
 k=np.exp(-np.maximum(z-110,0)/13)*sat(.5+.5*q.film);c=mix(c,.6*k,(78,68,52));m=m*(1-.5*k);r=r+.2*k;k=step(z,690,760)*sat(.35+.5*q.film);c=mix(c,.36*k,(128,122,106));r=r+.12*k;c=mix(c,.7*T*sat(.6+.4*q.film),(82,80,68))
 k=ga(z-776,5)*sat(.6+.4*q.cloud);c=mix(c,.6*k,(72,64,50));return c,sat(r),sat(m),h,s
def paint(p,w):
 c,r,m,h,s=paintc(p,w,(118,121,119));k0=p.key.split('/')[0];x,y,z=p.x,p.y,p.z
 if k0=='post': # row of holes for the snap button
  for i in(1,2,3,4):k=step(np.hypot(x,z-652+25*i),3.7,3.2)*(p.N[...,1]>.7);c=mix(c,.93*k,(16,16,16));h=h-.35*k;r=r+.3*k
 if not w:return c,r,m,h,s
 q=soil(p);f=cl(p,.7,81);f2=cl(p,1.5,22);c=c*(1+.035*q.cloud+.035*f)[...,None];bias=1.2*p.crest*(.5+.45*q.cloud);rust=-.2
 if k0 in('band','cup'):
  R=np.hypot(x,y);inn=step(R,84.6,84.);k=inn*sat(.55+.5*f2);c=mix(c,.85*k,(140,138,131));m=np.maximum(m,.8*k);r=r-.05*k;bias=bias*(1-inn)+.25*sat(.4+.5*f2)*(k0=='cup');rust=.25 if k0=='cup' else -.1
 if k0=='bail':bias=bias+.72*step(z,630,648)*sat(.35+.55*f2)
 if k0.startswith('leg'):bias=bias+.42*step(z,86,55)*sat(.4+.5*f2);rust=.35
 if k0=='post':bias=bias+.62*ga(z-430,120)*sat(p.N[...,1])*sat(.3+.6*f2);k=arcs(p,z,x,3,60,680,14,(15,140),(.4,1.6),.03);c=mix(c,.6*k,(56,56,54))
 if k0=='upper':k=ga(z-1000,60)*sat(.3+.5*f2);r=r-.08*k;k=arcs(p,z,x,5,22,1060,12,(20,120),(.4,1.2),.02);c=mix(c,.55*k,(150,150,146));r=r-.05*k
 if k0.startswith('bead'):rust=.55;bias=bias+.25
 if k0=='axle_tube':k=step(np.abs(x),70,122)*sat(.6+.5*q.film);c=mix(c,.7*k,(58,52,43));r=r+.12*k
 c,r,m,h=chipped(p,q,c,r,m,h,bias,rust,3.2,(134,134,128))
 k=sat(p.crease*.9)*sat(.4+.6*q.film);c=mix(c,.55*k,(76,66,50));r=r+.15*k;k=step(z,240,100)*sat(.3+.6*q.film);c=mix(c,.36*k,(98,88,72));r=r+.1*k
 return (lambda a:(a[0],sat(a[1]),sat(a[2]),a[3],a[4]))(dirt(p,q,c,r,m,h,s))
def chrome(p,w):
 c,r,m,h,s=metal(p,w,(190,190,186),'Metal049B',5.,1.8,.17,.05,.3,.6,.5)
 if p.key.startswith('valve/'): # engraved on the side of the body, as on the photo: gas, maker
  k=40;im=Image.new('L',(25*k,40*k),0);d=ImageDraw.Draw(im);d.text((12.5*k,14*k),'O',font=font('arialbd.ttf',int(6*k)),fill=255,anchor='rm');d.text((12.7*k,15.6*k),'2',font=font('arialbd.ttf',int(4*k)),fill=255,anchor='lm');d.text((12.5*k,24*k),'ULTOR',font=font('arialbd.ttf',int(4.3*k)),fill=255,anchor='mm');d.text((12.5*k,30*k),'CGA 870',font=font('arialbd.ttf',int(2.9*k)),fill=255,anchor='mm')
  sx=np.sign(p.x.mean() if abs(p.x.mean())>3 else 1);T=stamp(p,im,25.,40.,np.clip(12.5+np.sign(p.x)*p.y,0,25),np.clip(p.z-787,0,40))/255*(np.abs(p.N[...,0])>.9);h=h-.22*T;c=mix(c,.6*T,(108,106,100));r=r+.25*T
 if w:
  q=soil(p);f=cl(p,3.,31);k=sat(p.crest*(.9+.5*q.cloud));c=mix(c,.8*k,(176,146,92));r=r+.06*k;k=sat(.12+.38*q.film+.28*f);c=mix(c,.5*k,(116,102,80));r=r+.22*k;m=m*(1-.2*k);k=sat(p.crease)*.8;c=mix(c,.7*k,(56,49,38));m=m*(1-.6*k);r=r+.25*k
  if p.key.startswith('stem'):k=arcs(p,p.x+p.y,p.z-847,8,26,7,6,(3,11),(.15,.5),1.2);c=mix(c,.7*k,(206,198,176));h=h-.05*k
 return c,sat(r),sat(m),h,s
def brass(p,w):
 c,r,m,h,s=metal(p,w,(168,138,84),'Metal009',4.,2.,.36,.06,.4,1.,.7)
 if w:q=soil(p);k=sat(.4+.4*q.film);c=mix(c,.5*k,(96,76,46));r=r+.15*k
 return c,sat(r),sat(m),h,s
def rubber(p,w):
 "Grip and feet."
 c,r,m,h,s=rubberlike(p,w,(42,41,39),1.);z=p.z
 if z.mean()>900: # fine moulded rings, 2.6 mm apart, between the two plain ends
  t=(p.y-99)*np.cos(.349)+(z-1068)*np.sin(.349)-36;g=np.abs(np.sin(np.pi*t/2.6))**.7*step(t,9.4,10.)*step(t,99.2,98.6);v=step(t,9.4,10.)*step(t,99.2,98.6)-g;h=h-.45*v;c=c*(1-.45*v)[...,None];r=r+.10*v
 if w:
  q=soil(p);f=cl(p,1.4,21)
  if z.mean()>900:k=sat(p.N[...,2]*.9+.2)*sat(.5+.4*f)*ga(p.y-190,45);r=r-.22*k;s=s*(1-.7*k)[...,None];c=mix(c,.3*k,(60,58,54));k=sat(p.crease)*.8;c=mix(c,.6*k,(98,88,72));r=r+.1*k
  else:k=step(z,14,3)*sat(.6+.4*f);c=mix(c,.6*k,(104,98,87));r=r+.08*k;k=arcs(p,p.x*2+p.y*2,z,9,14,60,40,(4,16),(.2,.6),1.2);c=mix(c,.55*k,(24,23,22));h=h-.12*k
 return c,sat(r),m,h,s
def tread(p,w):
 c,r,m,h,s=rubberlike(p,w,(44,43,41),1.);R=np.hypot(p.y-99,p.z-110);T=step(R,107,109)
 if w:
  q=soil(p);f=cl(p,.9,21);k=T*sat(.55+.45*f);c=mix(c,.6*k,(100,94,84));r=r+.06*k;k=sat(p.crease)*T;c=mix(c,.5*k,(120,110,92));k=(1-T)*sat(.25+.55*q.film);c=mix(c,.45*k,(92,85,73));r=r+.08*k;k=arcs(p,(p.y-99),(p.z-110),13,36,105,105,(14,60),(.4,1.8),1.4)*(1-T);c=mix(c,.5*k,(132,127,116));h=h-.04*k
 return c,sat(r),m,h,s
def wheel(p,w):
 "Grey moulded disc: kerb scrapes round the rim, dirt in the steps, one streak of wall paint."
 c,r,m,h,s=plastic(p,w,(104,105,103),.52,relief=9.);y,z=p.y-99,p.z-110;R=np.hypot(y,z);out=(p.N[...,0]*np.sign(p.x.mean()))>.15
 if w:
  q=soil(p);f=cl(p,.9,21);a=np.arctan2(z,y);sd=int(p.x.mean()>0);g=np.random.default_rng(3+sd)
  for _ in range(46):R0,a0,l,b=g.uniform(58,92),g.uniform(-pi,pi),g.uniform(.08,.7),g.uniform(.25,1.2);t=ga(R-R0-9*(a-a0),b)*step(np.abs((a-a0+pi)%(2*pi)-pi),l/2,l*.35)*out;c=mix(c,.6*t,(156,156,151));h=h-.05*t;r=r+.08*t
  k=(ga(R-80,3.4)+ga(R-93,1.4)+ga(R-12,3.))*sat(.5+.6*q.film);c=mix(c,.72*sat(k),(66,59,48));r=r+.18*sat(k);k=(1-out)*sat(.45+.5*q.film);c=mix(c,.5*k,(82,74,61));r=r+.15*k
  if sd:t=ga((z-18)*.8-.35*(y+30)+1.4*f,2.6)*step(np.abs(y+34),30,18)*step(cl(p,4.,8),-.6,.5)*out;c=mix(c,.8*t,(196,192,178));h=h+.04*t
  k=out*sat(.2+.45*q.film+.25*f);c=mix(c,.3*k,(116,109,96));r=r+.1*k
 return c,sat(r),m,h,s
def paperim(W_,H_,bg,k=20):im=Image.new('RGB',(int(W_*k),int(H_*k)),bg);return im,ImageDraw.Draw(im),k
def oxidizer(p,w):
 "Orange transport label: black diamond with the flame over circle of class 5.1."
 im,d,k=paperim(74,98,(222,132,34));cx,cy,q=37*k,43*k,31*k;d.polygon([(cx,cy-q),(cx+q,cy),(cx,cy+q),(cx-q,cy)],outline=(24,22,18),width=int(1.5*k));q-=int(3.1*k);d.polygon([(cx,cy-q),(cx+q,cy),(cx,cy+q),(cx-q,cy)],outline=(24,22,18),width=int(.5*k))
 K_=(24,22,18);r0=5.6*k;oy=cy+1.2*k;d.ellipse((cx-r0,oy-r0,cx+r0,oy+r0),outline=K_,width=int(1.7*k));d.rectangle((cx-9*k,oy+r0+.6*k,cx+9*k,oy+r0+1.9*k),fill=K_)
 F_=[(-5.4,-4.4),(-7.4,-8.4),(-5.6,-7.8),(-5.9,-12.2),(-3.4,-9.2),(-2.6,-15.2),(.2,-10.4),(2.4,-17.4),(3.1,-10.6),(5.4,-13.2),(5.1,-8.6),(7.2,-9.6),(5.4,-4.4),(3.2,-6.2),(0,-6.9),(-3.2,-6.2)];d.polygon([(cx+a*k,oy+b*k) for a,b in F_],fill=K_)
 d.text((cx,cy+14.2*k),'OXIDIZER',font=font('arialbd.ttf',int(5.2*k)),fill=K_,anchor='mm');d.text((cx,cy+23*k),'5.1',font=font('arialbd.ttf',int(5.6*k)),fill=K_,anchor='mm');d.text((cx,87*k),'OXYGEN, COMPRESSED',font=font('arialbd.ttf',int(4.9*k)),fill=K_,anchor='mm');d.text((cx,93*k),'UN 1072',font=font('arialbd.ttf',int(4.9*k)),fill=K_,anchor='mm')
 return paperlike(p,im,w,(172,164,146),.44)
def contents(p,w):
 im,d,k=paperim(112,66,(214,212,198));G=(34,98,62);d.rectangle((0,0,112*k,15*k),fill=G);d.text((4*k,7.6*k),'OXYGEN  USP',font=font('arialbd.ttf',int(9.6*k)),fill=(222,220,206),anchor='lm');d.text((108*k,7.6*k),'UN 1072',font=font('arialbd.ttf',int(5.6*k)),fill=(222,220,206),anchor='rm')
 T=['WARNING: HIGH PRESSURE GAS. VIGOROUSLY ACCELERATES COMBUSTION.','Keep oil and grease away. Open valve slowly. Use only with equipment','cleaned for oxygen service. Keep cylinder below 125 F (52 C). Secure','cylinder in cart or stand at all times. No smoking within 10 feet.']
 for i,t in enumerate(T):d.text((4*k,(19.6+i*4.3)*k),t,font=font('arialbd.ttf' if i==0 else 'arial.ttf',int((2.55 if i==0 else 2.95)*k)),fill=(40,44,40),anchor='lm')
 d.line((4*k,37.4*k,108*k,37.4*k),fill=G,width=int(.4*k))
 for i,(t,v) in enumerate((('LOT NO.','C-07 639'),('FILLED','9-14-06'),('EXPIRES','9-14-07'))):
  x=(4+i*35)*k;d.text((x,40.6*k),t,font=font('arialbd.ttf',int(2.7*k)),fill=G,anchor='lm');d.rectangle((x,42.8*k,x+32*k,50.4*k),outline=(90,96,90),width=int(.25*k));d.text((x+2*k,46.8*k),v,font=font('segoepr.ttf',int(4.8*k)),fill=(30,38,84),anchor='lm')
 d.text((4*k,55.6*k),'STILWATER CORRECTIONAL  INFIRMARY',font=font('arialbd.ttf',int(4.2*k)),fill=(40,44,40),anchor='lm');d.text((4*k,61.2*k),'Rx only.  For emergency use when administered by trained personnel.',font=font('arial.ttf',int(2.7*k)),fill=(40,44,40),anchor='lm')
 return paperlike(p,im,w,(168,162,146),.40)
def tag(p,w):
 "Yellow card, black field, fibre patch round the hole; FULL is torn off, so the bottle is in service."
 im,d,k=paperim(66.7,114.3,(232,190,44));f_=lambda n:font('ariblk.ttf',int(n*k));K_=(28,27,25)
 d.rectangle((3.3*k,25.2*k,63.4*k,63*k),fill=K_);d.text((33.35*k,44*k),'OXYGEN',font=font('arialbd.ttf',int(14.6*k)),fill=(232,190,44),anchor='mm');d.text((33.35*k,81.8*k),'EMPTY',font=f_(12.),fill=K_,anchor='mm');d.text((33.35*k,102.9*k),'IN SERVICE',font=font('arialbd.ttf',int(10.6*k)),fill=K_,anchor='mm')
 for x in np.arange(1.,66,2.6):d.line((x*k,92.4*k,(x+1.5)*k,92.4*k),fill=(70,58,24),width=int(.45*k))
 g=np.random.default_rng(4);y=113.4+.5*g.standard_normal(68);d.polygon([(0,115*k)]+[(i*k,y[i]*k) for i in range(68)]+[(67*k,115*k)],fill=(206,190,150)) # torn edge
 d.ellipse((28.5*k,4.6*k,38.2*k,14.3*k),fill=(112,66,34));d.text((35*k,69.4*k),'9/20  R.M.',font=font('segoepr.ttf',int(5.2*k)),fill=(30,38,84),anchor='mm')
 return paperlike(p,im,w,(170,146,84),.62)
def cord(p,w):return plastic(p,w,(196,188,170),.8,relief=12.)
def maker(p,w):
 im,d,k=paperim(58,16,(34,36,38),24);d.rounded_rectangle((.7*k,.7*k,57.3*k,15.3*k),1.2*k,outline=(176,176,168),width=int(.3*k));d.text((29*k,6.6*k),'ULTOR',font=font('arialbd.ttf',int(8.2*k)),fill=(196,195,186),anchor='mm');d.text((29*k,12.6*k),'CYLINDER CART  E SIZE  CAP. 1',font=font('arialbd.ttf',int(2.3*k)),fill=(176,175,166),anchor='mm')
 return paperlike(p,im.rotate(90,expand=True),w,(128,126,118),.34)
if __name__=='__main__':run(globals())
