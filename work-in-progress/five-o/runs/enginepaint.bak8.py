"""Finishes of the engine models, read off the photos engineside, engineblock, camcover_top, intake_head, starter2007, waterpump_new. Each material its own colour, grain and wear; no shared grey."""
def fall(p,k=1.,i=3,w=2.4):
 "Streaks running down (z): 0..1, longer than wide."
 u=(p.x+p.y)*.7;g=np.random.default_rng(71+i);t=cv.GaussianBlur(g.standard_normal((160,900)).astype('f'),(0,0),1.6,sigmaY=14);t=(t-t.min())/np.ptp(t);v=cv.remap(t,np.float32((u/w)%890),np.float32((p.z/3.+80*n(np.float32(cl(p,.3,i))))%150),cv.INTER_LINEAR);return sat((v-.52)*4*k)*sat(1.3-1.3*np.abs(p.N[...,2]))
def cast(p,w,tone,sand=1.,oil=.4,rough=.55,stain=(92,78,58),low=None,rust=0.):
 "Sand casting: coarse skin, soft cloudy tone, oil film settling low and in corners, brown stains running down, edges rubbed pale."
 g=np.random.default_rng(p.seed+5);a=cv.GaussianBlur(g.standard_normal(p.shape,dtype='f'),(0,0),max(.6,.42*p.s));b=cv.GaussianBlur(g.standard_normal(p.shape,dtype='f'),(0,0),max(.8,1.5*p.s));sk=.6*n(a)+.6*n(b);cloud=cl(p,.7,33);c=full(p,tone)*(1+.035*sk+.05*cloud)[...,None];r=rough+.05*sk+.03*cloud;m=np.full(p.shape,.85,'f');h=.5+.05*sand*sk;s=p.slope('Plastic010',4,12*sand,4)
 if not w:return c,sat(r),m,sat(h),s
 q=soil(p);far=cl(p,.35,81);k=sat(p.crest*(.5+.6*q.cloud));c=c*(1+.16*k)[...,None];r=r-.10*k
 k=sat(fall(p,.9)*(.4+.5*q.cloud)+.35*sat(far)*q.film);c=mix(c,.42*k,stain);m=m*(1-.35*k);r=r+.10*k
 k=sat(oil*(1.5*sat(.9-p.ao)+1.1*p.crease*(.5+.6*q.film)+.45*sat(cl(p,.9,17))*q.film));c=mix(c,.82*k,(38,31,24));m=m*(1-.8*k);r=r*(1-k)+(.40+.25*q.speck)*k
 if rust:
  k=step(rust*(.55+.26*far+.24*cl(p,1.1,22)+.6*p.crease+.3*p.crest)+.15*spots(p,12,3.,.5),.40,.80);c=c*(1-k[...,None])+rustcol(p)*k[...,None];r=r*(1-k)+.88*k;m=m*(1-k);h=h+.03*k*n(p.S('Metal053C','Rust',9.,45))
 k=sat(.7*sat(p.N[...,2])*(.4+.6*q.film)*sat(p.ao*1.4));c=mix(c,.62*k,(146,132,108));m=m*(1-.75*k);r=r*(1-k)+.9*k
 return c,sat(r),sat(m),sat(h),s
blockiron=lambda p,w:cast(p,w,(104,92,82),1.3,.55,.66,(70,46,30),rust=.80)
headalu=lambda p,w:cast(p,w,(168,167,160),.8,.35,.48,(120,98,66))
castalu=lambda p,w:cast(p,w,(152,152,147),.9,.5,.52)
castmag=castalu
covercast=lambda p,w:cast(p,w,(158,157,150),.7,.42,.5,(112,94,66))
altcase=lambda p,w:cast(p,w,(150,146,134),.6,.25,.5,(110,96,74))
throttlealu=lambda p,w:cast(p,w,(116,117,116),.8,.25,.42)
blackcast=lambda p,w:mach(p,w,(38,38,38),.5,.1,1.,7.,.35,.6,.2,chip=.35)
def ironrust(p,w):
 "Exhaust casting: burnt dark red-brown, orange in the corners, pale ash where it ran hottest."
 c,r,m,h,s=mach(p,w,(84,66,56),.78,.25,1.2,10.,1.2,.0,.0)
 if w:k=sat(.45+.5*cl(p,.5,8)+.25*p.crest);c=mix(c,.42*k,(146,96,78));k=sat(.8*p.crease+.3*cl(p,1.6,9));c=mix(c,.5*k,(150,82,38));c=mix(c,.35*sat(cl(p,.4,12)-.4),(176,164,150))
 return c,sat(r),sat(m*.3),h,s
def bankpos(p):x=np.abs(p.x);return (x-p.z)*.70711,(x+p.z)*.70711
def blackcomp(p,w):
 "Cam cover: smooth black moulding, nine round-ended grooves along the top, dust on what faces up, a white maker's label on the outer side."
 c,r,m,h,s=plas(p,w,(33,33,35),.46,.12,5.);b,h_=bankpos(p);y=p.y;top=p.N[...,2]*.70711+np.abs(p.N[...,0])*.70711*np.sign(p.N[...,0]*p.x)
 if p.on.any() and np.ptp(p.y[p.on])>300:
  on=step(top,.86,.95)*step(h_,412,415.5) # the cover in its true size, see enginetop.cb
  for i in range(9):d=np.hypot(np.maximum(np.abs(y+261)-227,0),b-(.2+6.6*i));k=on*step(d,1.5,.7);h=h-.35*k;c=mix(c,.75*k,(12,12,12));r=r+.12*k
  if w:
   k=on*sat(.35+.4*cl(p,.6,14)+.25*cl(p,2.,5));c=mix(c,.40*k,(120,112,98));r=r+.18*k;f=fall(p,1.,6,3.);c=mix(c,.25*f,(104,94,78));r=r+.10*f
  side=step(p.N[...,0]*np.sign(p.x),.72,.80)*step(b,57.5,62);u=(y+305)*np.sign(p.x);v=h_-383
  L=onplane(p,Image.new('L',(950,240),255),95,24,u,v)*side;T_=np.maximum(onplane(p,words([('ULTOR U4604A',26,5.,4.2)],78,20,16),95,24,u,v),onplane(p,barcode(78,20),95,24,u,v))*side
  d=.86 if w else 1.;c=mix(c,L*d,(206,203,192));r=r*(1-L)+.5*L;c=mix(c,T_*.92,(30,30,32))
 return c,sat(r),m,sat(h),s
def barcode(W,H,k=10):
 im=Image.new('L',(W*k,H*k),0);d=ImageDraw.Draw(im);g=np.random.default_rng(4604);x=30.
 while x<72:a=float(g.choice((.4,.4,.8,1.2)));d.rectangle((x*k,9*k,(x+a)*k,18*k),fill=255);x+=a+float(g.choice((.4,.8,.8)))
 return im
def capblack(p,w):
 "Oil cap: yellow ring round an oil can, as on oil_filler_cap0.png, with the game's maker."
 c,r,m,h,s=plas(p,w,(31,31,32),.5,.12)
 if p.t['grain']=='round' and p.t['w']>50:
  k=16;im=Image.new('L',(56*k,56*k),0);d=ImageDraw.Draw(im);d.ellipse((k,k,55*k,55*k),outline=255,width=int(1.8*k));q=lambda *P:[(x*k,y*k) for x,y in P];d.line(q((15,26),(20,36),(37,36),(45,23),(37,27),(15,27)),fill=255,width=int(1.3*k),joint='curve');d.line(q((25,27),(25,23),(30,23),(20,23)),fill=255,width=int(1.3*k))
  t=np.maximum(np.asarray(im),np.asarray(words([('ENGINE',28,14.5,6.4),('OIL',28,45,7.)],56,56,k)));t=onplane(p,Image.fromarray(t),56,56,p.u-p.t['w']/2,p.v-p.t['h']/2);e=(.86-.25*sat(cl(p,1.4,4))) if w else 1.;c=mix(c,e*t,(208,170,46));h=h+.05*t
 return c,r,m,h,s
def filter_(p,w):
 "Oil filter: white shell with the maker's blue band, oil runs and dirt below."
 c,r,m,h,s=mach(p,w,(196,195,186),.36,0.,.4,2.,.03,.35,.08,chip=.15);W,H=p.t['w'],p.t['h']
 if W>150 and H>40:
  u=(p.u%(W/2))-W/4;v=-(p.v-H*.5);l=onplane(p,logo('lockup',34,18),34,18,u+18,v);t=onplane(p,words([('OIL FILTER',21,5,5.),('U-820S',21,12.6,4.4)],42,17,16),42,17,u-20,v);b=step(np.abs(v),H*.36,H*.36-.5)*step(np.abs(v),H*.30,H*.30+.5);d=.8 if w else 1.;c=mix(c,b*d,(28,56,112));c=mix(c,np.maximum(l,t)*d,(28,56,112))
 return c,r,m,h,s
globals()['filter']=filter_
def flexplate(p,w):
 "Pressed plate with brown surface rust, starter teeth on the rim, bright rubbed ring where the starter gear runs."
 c,r,m,h,s=mach(p,w,(82,76,70),.6,.5,1.,4.,.85,.25,.05);R=np.hypot(p.x,p.z);t=np.arctan2(p.z,p.x);rim=step(R,167,168)+step(np.abs(p.N[...,1]),.5,.3)*step(R,172,174);rim=sat(rim);k=rim*step(np.abs(((t*164/(2*np.pi))%1)-.5),.30,.18);c=mix(c,.8*k,(26,22,19));h=h-.35*k;k=rim*(1-k);c=mix(c,.5*k,(142,138,130));m=np.maximum(m,.8*k);r=r-.12*k
 return c,sat(r),sat(m),sat(h),s
def goldzinc(p,w):
 c,r,m,h,s=mach(p,w,(168,146,88),.36,1.,.8,2.,.22,.3,.1);return c,r,m,h,s
boltyellow=goldzinc;bracketgold=goldzinc
boltzinc=lambda p,w:mach(p,w,(150,146,130),.40,1.,.7,2.,.42,.4,.1)
brightsteel=lambda p,w:mach(p,w,(172,170,162),.30,1.,.8,2.,.18,.3,.12)
copper=lambda p,w:mach(p,w,(164,92,58),.38,1.,.8,3.,.0,.45,.1)
def wound(p,w):
 c,r,m,h,s=copper(p,w);u=p.v if p.t['w']>p.t['h'] else p.u;k=.5+.5*np.cos(u*2*np.pi/1.6);h=h+.15*k;c=c*(.6+.5*k)[...,None];return c,r,m,sat(h),s
def label(p,w):
 c,r,m,h,s=plas(p,w,(214,211,200),.48,.10,2.);W,H=p.t['w'],p.t['h']
 if W>20 and H>8:t=onplane(p,words([('ULTOR U-9E926',W/2,H*.35,H*.22),('MADE IN STILWATER',W/2,H*.7,H*.16)],W,H,20),W,H,p.u-W/2,-(p.v-H/2));c=mix(c,.9*t,(28,28,30))
 return c,r,m,h,s
injorange=lambda p,w:plas(p,w,(206,128,44),.44,.16,4.)
creamband=lambda p,w:plas(p,w,(206,196,160),.5,.18,4.) # bushing band of the belt tensioner, tensioner2_side.png
orangeseal=lambda p,w:rub_(p,w,(214,132,42),.10) # bearing seal, tensioner2_back.png
sealred=lambda p,w:rub_(p,w,(150,52,36),.08)
bootred=lambda p,w:rub_(p,w,(168,40,32),.12)
sealring=lambda p,w:rub_(p,w,(28,28,29),.1)
brassplate=lambda p,w:mach(p,w,(176,142,78),.34,1.,.8,2.,0.,.35,.0)
bracketblack=lambda p,w:mach(p,w,(36,36,37),.42,0.,.8,3.,.18,.25,.15,chip=.4)
raildull=lambda p,w:mach(p,w,(176,164,128),.36,1.,.8,2.,.28,.35,.12) # yellow-zinc fuel rail, fuel_rail0.png
def lamina(p,w):
 "Bare stack of steel sheets: fine lines round it, darkened by oil and heat."
 c,r,m,h,s=mach(p,w,(66,64,61),.5,.8,1.,3.,.35,.45,.1);k=.5+.5*np.cos(p.y*2*np.pi/1.5);h=h+.10*k;c=c*(.82+.22*k)[...,None];return c,r,m,sat(h),s
canister=lambda p,w:mach(p,w,(32,32,33),.26,0.,.6,2.,.1,.2,.12,chip=.25)
pulleygloss=lambda p,w:mach(p,w,(34,34,35),.28,.1,.6,2.,.2,.3,.05,chip=.35)
plasticdark=lambda p,w:plas(p,w,(24,24,25),.55,.12)
frame=lambda p,w:mach(p,w,(46,42,40),.6,.1,1.,5.,.85,.4,.35,chip=.6,under=(118,78,50))
