"""python -X utf8 paint.py [sheet names] [clean] [worn]. Overbed table: walnut-print top, dark edge molding, grey enamel, chrome, dark plastic, milky plastic."""
import sys;from pathlib import Path
sys.path.insert(0,str(Path.cwd().parents[2]/'Office/Kit'))
from painter import *
BR=Path.cwd().parents[2]/'Office/Brand'
ga=lambda a,b:np.exp(-(a/b)**2)
font=lambda f,s:ImageFont.truetype(FONT+f,s)
TOPZ=1155.;PX,PY=-62.,72.;CUP=(150.,-53.)
def full(p,c):return np.broadcast_to(np.array(c,'f'),(*p.shape,3)).copy()
def spots(p,seed,mm,cover):
 g=np.random.default_rng(p.seed+seed);a=n(cv.GaussianBlur(g.standard_normal(p.shape,dtype='f'),(0,0),max(.5,mm*p.s*.35)))+.35*n(cv.GaussianBlur(g.standard_normal(p.shape,dtype='f'),(0,0),max(.5,mm*p.s*.1)));return a-np.quantile(a[::7,::7],1-cover) if a.size>400 else a-9
def stamp(p,im,W,H,u=None,v=None):
 a=np.asarray(im).astype('f');f=min(1.,p.s*1.6*W/a.shape[1]);a=cv.resize(a,None,fx=f,fy=f,interpolation=cv.INTER_AREA);u=p.u if u is None else u;v=p.v if v is None else v;return cv.remap(a,np.float32(u/W*a.shape[1]-.5),np.float32((1-v/H)*a.shape[0]-.5),cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
def ring(p,x,y,r,w,seed,k=1.):
 "Dried rim a wet cup leaves: broken, thicker on one side."
 dx,dy=p.x-x,p.y-y;a=np.arctan2(dy,dx);d=np.hypot(dx,dy)+.7*np.sin(3*a+seed)+.4*np.sin(7*a+2*seed);g=sat(.55+.6*np.sin(a+seed)+.35*np.sin(3*a+1.7*seed));return k*ga(d-r,w)*g
def edge_of(p): # distance in from the outline of the top
 dx,dy=np.abs(p.x)-(407-42),np.abs(p.y)-(205.5-42);return 42-np.where((dx>0)&(dy>0),np.hypot(np.maximum(dx,0),np.maximum(dy,0)),np.maximum(dx,dy))
def lam(p,w):
 "Printed walnut laminate, grain along the table."
 V='european_walnut_veneer_05';a,b=n(p.S(V,'Color',2.6,1)),n(p.S(V,'Color',5.4,2));t=sat(.5+.25*a+.09*b);c=mix(full(p,(66,39,27)),t,(150,100,68));r=.38+.015*b;m=np.zeros(p.shape,'f');h=.5+.005*b;s=.6*p.slope('Plastic010',5,3.,4)
 e=edge_of(p)
 if not w:return c,r,m,h,s
 q=soil(p);c=c*(1+.03*q.cloud)[...,None];c=mix(c,.07+.05*sat(q.cloud),(168,142,114))
 arm=sat(np.exp(-((p.x-40)/250)**2-((p.y+150)/75)**2)*(.75+.3*q.cloud));c=mix(c,.24*arm,(176,140,108));r=r+.14*arm # dulled where arms rest
 wipe=sat(.5+.5*np.sin(np.hypot(p.x+520,p.y-700)/27+.8*q.cloud));r=r+.062*wipe*(1-arm)+.115*q.film;c=mix(c,.07*wipe*q.film,(190,170,146))
 g=sat(p.S('Scratches003',k=2.4,i=31)*1.5)*sat(.25+.6*q.cloud+.5*arm);c=mix(c,.45*g,(206,172,138));r=r+.14*g;h=h-.04*g
 gg=np.random.default_rng(6417);cut=np.zeros(p.shape,'f')
 for _ in range(17):x0,y0,an,l,b_=gg.normal(120,150),gg.normal(-30,95),gg.normal(.25,.5),gg.uniform(20,150),gg.uniform(.22,.5);u=(p.x-x0)*np.cos(an)+(p.y-y0)*np.sin(an);v=-(p.x-x0)*np.sin(an)+(p.y-y0)*np.cos(an)+.0008*u*u;cut=np.maximum(cut,gg.uniform(.4,1)*ga(v,b_)*step(np.abs(u),l*.5,l*.2))
 c=mix(c,.7*cut,(214,182,146));h=h-.08*cut;r=r+.15*cut
 rim=np.maximum.reduce([ring(p,238,-62,37,1.3,1.),ring(p,268,-28,37,1.1,2.6,.8),ring(p,212,74,28.4,1.,4.1,.8),ring(p,CUP[0]+9,CUP[1]-13,28.5,.9,.4,.9),ring(p,PX+17,PY-9,47,1.4,3.,.7)]);c=mix(c,.62*rim,(206,190,164));r=r+.22*rim;pool=sat(ga(np.hypot(p.x-238,p.y+62)-0,34))*.12;c=mix(c,pool,(190,168,140));r=r+.6*pool
 co=step(np.hypot(p.x-333,p.y-118)+3*q.cloud,13,8);c=mix(c,.5*co*sat(.5+.4*q.cloud),(52,30,18));c=mix(c,.7*ga(np.hypot(p.x-333,p.y-118)+3*q.cloud-12,.9),(44,25,15)) # dried coffee spot
 L=np.exp(-(np.hypot(p.x-395,p.y+193)/30)**2);k=ga(e-5,1.7+2.6*L)*sat(.45+q.film+L);c=mix(c,.75*k,(38,28,22));r=r+.2*k;k=ga(e-10,5)*sat(q.film*q.speck*1.3);c=mix(c,.55*k,(148,136,118));r=r+.2*k
 chip=step(L*1.2+.22*n(p.S('SurfaceImperfections008',k=9,i=5))-e*.05,.52,.62)*(e>4);c=mix(c,chip,(122,92,64));h=h-.10*chip;r=r+.3*chip # laminate broken at the lifted corner, board showing
 k=.17*q.film*q.speck;c=mix(c,k,(150,138,120));r=r+.15*k;b_=np.median(r);r=b_+1.22*(r-b_);return c,sat(r),m,h,s # wiped, hand-dulled and clean places further apart
def board(p,w):
 "Melamine backer sheet: plain brown-grey, dusty, ward mark by paint pen."
 a=n(p.S('Plastic012A','Roughness',2,3));c=full(p,(116,104,90))*(1+.02*a)[...,None];r=.62+.03*a;m=np.zeros(p.shape,'f');h=.5+.006*a;s=p.slope('Plastic010',3,4.,4)
 im=Image.new('L',(1400,420),0);d=ImageDraw.Draw(im);x=60
 for ch in 'INF 1':d.text((x,210+int(12*np.sin(x))),ch,font=font('segoepr.ttf',250),fill=255,anchor='lm');x+=d.textlength(ch,font=font('segoepr.ttf',250))+16
 t=stamp(p,im,110,33,-(p.x-250),p.y+17)/255*(np.abs(p.x-195)<54)*(np.abs(p.y)<16);c=mix(c,.9*t,(28,27,27))
 if not w:return c,r,m,h,s
 q=soil(p);c=c*(1+.05*q.cloud)[...,None];k=sat(p.S('Scratches003',k=1.4,i=3)*1.4)*sat(.3+.5*q.cloud);c=mix(c,.35*k,(160,146,126));g=ga(edge_of(p)-12,16)*sat(.3+q.film);c=mix(c,.5*g,(74,63,51));c=mix(c,.8*step(spots(p,4,9,.004),0,.3),(176,150,142));return dirt(p,q,c,r,m,h,s)
def plastic(p,w,base,rough=.52,scan='Plastic012B',soilk=1.,relief=11.,k_=5):
 a=n(p.S(scan,'Roughness',5,3));c=full(p,base)*(1+.03*a)[...,None];r=rough+.03*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.006*a;s=p.slope('Plastic010',k_,relief,4)
 if not w:return c,r,m,h,s
 q=soil(p);c=c*(1+.06*q.cloud)[...,None];rub=sat(p.crest*(.35+.5*q.cloud));hi=np.minimum(np.array(base)*1.4+24,215);c=mix(c,.45*rub,hi);r=r-.05*rub;k=sat(q.scr*(.4+.5*q.cloud));c=mix(c,.45*k,hi);h=h-.04*k;q.grime=q.grime*soilk;q.dust=q.dust*soilk*1.2;return dirt(p,q,c,r,m,h,s)
def edge(p,w):
 "Dark vinyl T-molding: pebbled, rubbed shiny along the front, nicked at the short sides."
 c,r,m,h,s=plastic(p,w,(72,64,58),.50,relief=13.,soilk=.5)
 if not w:return c,r,m,h,s
 q=soil(p);wall=step(np.abs(p.N[...,2]),.75,.3);front=step(p.y,-150,-190)*np.exp(-((p.x-30)/280)**2)*wall;c=mix(c,.30*front,(92,83,76));r=r-.10*front;s=s*(1-.6*front)[...,None]
 e=edge_of(p);k=ga(e-4.6,1.2)*sat(.5+q.film)*sat(p.N[...,2]+.3);c=mix(c,.45*k,(132,122,108));r=r+.1*k
 g=np.random.default_rng(p.seed+3);cut=np.zeros(p.shape,'f');long_=p.t['w']>600
 for _ in range(5 if long_ else 11):u0,v0,l,b,an=g.uniform(0,p.t['w']),g.uniform(6,24),g.uniform(2,5.),g.uniform(.5,1.2),g.normal(0,.5);u=(p.u-u0)*np.cos(an)+(p.v-v0)*np.sin(an);v=-(p.u-u0)*np.sin(an)+(p.v-v0)*np.cos(an);cut=np.maximum(cut,ga(u,l)*ga(v,b))
 cut=step(cut,.35,.55);c=mix(c,.6*cut,(110,100,92));h=h-.14*cut;r=r+.12*cut
 for _ in range(3 if long_ else 5):u0,v0,l=g.uniform(.2,.8)*p.t['w'],g.uniform(8,22),g.uniform(18,70);k=ga(p.v-v0-.03*(p.u-u0),1.2)*step(np.abs(p.u-u0),l,l*.25)*step(np.minimum(p.u,p.t['w']-p.u),1.,min(24.,.3*p.t['w']))*sat(.3+.9*q.film);c=mix(c,.45*k,(168,164,154));r=r+.1*k # paint of door frames and bed rails
 return c,sat(r),m,h,s
def enamel(p,w):
 "Grey baked enamel on steel tube."
 a=n(p.S('PaintedMetal014','Roughness',6,61));c=full(p,(116,118,119))*(1+.014*n(p.S('Metal041A','Color',5,62))+.012*a)[...,None];r=.45+.035*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.004*a;s=.9*p.slope('Plastic010',4,7.,64);k0=p.key.split('/')[0]
 if not w:return c,r,m,h,s
 q=soil(p);c=c*(1+.035*q.cloud)[...,None];c=c*np.array([1.,.992,.975],'f');weld=k0.endswith('weld')
 rail=np.exp(-((p.z-640)/75)**2)*(p.x<-355)*(k0=='outer');ends=step(np.abs(p.y),165,212)*k0.startswith('cross');foot=step(p.z,150,92)*(k0=='outer');bot=step(-p.N[...,2],.3,.8)
 bias=1.0*p.crest*(.45+.4*q.cloud)+.36*rail+.28*ends+.16*foot+.12*weld
 ch=step(bias+.30*spots(p,11,4.4,.5)-.88,0,.10);deep=step(spots(p,12,2.6,.5),-.1,.5)*ch;ru=step(spots(p,14,3.2,.35)+.9*foot+.7*weld+.4*bot,0,.5)*deep
 lone=step(spots(p,15,3.2,.004),0,.35);ch=np.maximum(ch,.9*lone);t=full(p,(156,152,144));t=mix(t,deep,(116,112,106));t=mix(t,ru,(108,64,38));c=c*(1-ch[...,None])+t*ch[...,None];r=r*(1-ch)+.6*ch;m=m+.5*ch*deep*(1-ru);h=h-.09*ch
 halo=sat(cv.GaussianBlur(ru,(0,0),2.2*p.s)*1.7-ch);c=mix(c,.45*halo,(134,92,58));r=r+.1*halo
 w_=sat(1.4*sat(.80-p.ao)+p.crease)*(1. if weld or foot.any() else .55)*sat(.35+q.film);c=mix(c,.45*w_*step(p.z,170,90),(104,66,42));r=r+.12*w_ # rust creeping out of the seams at the floor
 sr=sat(p.S('Scratches003',k=1.6,i=66)*1.5)*sat(.25+.5*q.cloud);c=mix(c,.42*sr,(176,174,166));h=h-.03*sr
 L,S=max(p.t['w'],p.t['h']),min(p.t['w'],p.t['h']);u,v=(p.u,p.v) if p.t['w']>=p.t['h'] else (p.v,p.u);g=np.random.default_rng(p.seed+31);sc_=np.zeros(p.shape,'f')
 if L>250:
  for _ in range(int(3+L/(28 if k0 in('long','cross0','cross1') else 110))):x0,y0,l,b,sl,t_=g.uniform(0,L),g.uniform(0,S),g.uniform(14,90),g.uniform(.7,3.2),g.normal(0,.35),g.uniform(.35,1.);a_=u-x0;sc_=np.maximum(sc_,t_*ga(v-y0-sl*a_,b)*step(np.abs(a_),l*.5,l*.1)*sat(.3+.9*q.film))
 up=sat(.35+p.N[...,2]) if k0!='outer' else 1.;c=mix(c,.72*sc_*up,(46,44,43));r=r+.05*sc_ # black shoe and wheel marks
 if k0=='outer':
  for y0,z0,l,b in((-17,470,150,3.2),(8,330,120,2.4),(24,700,210,4.)):t_=z0-p.z;k=ga(p.y-y0-1.2*q.cloud,b)*step(t_,0,8)*np.exp(-np.maximum(t_,0)/l)*(p.x<-350);c=mix(c,.5*k*sat(.5+q.film),(108,88,64));r=r-.03*k # old drips from the top
  lo=step(p.z,240,95);d=p.z-118-7*q.cloud-4*np.sin(p.y/9);c=mix(c,.42*lo*sat(.3+q.film),(86,77,64));r=r+.12*lo;c=mix(c,.6*ga(d,1.8)*sat(.4+q.film),(92,78,58))
  hand=np.exp(-((p.z-735)/55)**2)*sat(.3+.8*q.hand+.3*q.film);c=mix(c,.30*hand,(98,88,74));r=r-.05*hand
 else:
  k=sat(p.N[...,2])*sat(.25+q.film*q.speck*1.4)*step(p.z,200,120);c=mix(c,.42*k,(140,131,116));r=r+.2*k
 q.grime=q.grime*.8;return dirt(p,q,c,r,m,h,s)
def chrome(p,w):
 c,r,m,h,s=metal(p,w,(196,197,197),'Metal049B',5.,1.6,.15,.03,.25,0.,.3)
 if w:
  q=soil(p);g=np.random.default_rng(12);k=np.zeros(p.shape,'f')
  for _ in range(46):u0=g.uniform(0,p.t['w']);z0,l=g.uniform(790,1000),g.uniform(60,210);k=np.maximum(k,g.uniform(.2,.9)*ga(p.u-u0-.004*(p.z-z0),.32)*step(np.abs(p.z-z0),l,l*.5))
  c=c*(1-.20*k)[...,None];r=r+.16*k;h=h-.03*k # drawn through the block a thousand times
  gz=step(p.z,858,829)*sat(.45+.4*q.cloud+.3*q.film);c=mix(c,.40*gz,(84,68,48));m=m*(1-.35*gz);r=r+.16*gz
  pit=step(spots(p,3,1.6,.025)+.9*step(p.z,1010,1095)-1.0,0,.35);c=mix(c,.85*pit,(96,62,40));m=m*(1-.85*pit);r=r+.4*pit;h=h-.05*pit;f=sat(q.film*.8+.5*q.hand);c=mix(c,.07*f,(150,146,136));r=r+.08*f
 return c,r,m,h,s
def zinc(p,w):return metal(p,w,(168,168,163),'Metal041A',5.,2.4,.38,.06,.45,1.,.8)
def vinyl(p,w):
 c,r,m,h,s=plastic(p,w,(43,42,42),.56,relief=12.)
 if w and p.key.startswith('grip'):q=soil(p);k=step(p.x,-396,-418)*sat(.6+.3*q.cloud);c=mix(c,.4*k,(70,67,64));r=r-.18*k;s=s*(1-.6*k)[...,None]
 if w and p.key.startswith('block'):q=soil(p);k=step(p.z,818,827)*sat(.4+q.film);c=mix(c,.5*k,(112,100,82));k=sat(1.2*sat(.85-p.ao));c=mix(c,.4*k,(84,76,64))
 return c,r,m,h,s
def caster(p,w):
 c,r,m,h,s=plastic(p,w,(42,42,43),.6,relief=12.);k0=p.key
 if not w:return c,r,m,h,s
 q=soil(p)
 if k0=='wheel/w1':t=step(np.abs(p.v-p.t['h']/2),7.5,4.5);c=mix(c,.55*t,(74,71,67));r=r-.14*t;s=s*(1-.7*t)[...,None];g=step(spots(p,6,1.6,.04),0,.4)*t;c=mix(c,.8*g,(132,124,110));h=h-.05*g # rolled smooth, grit pressed in
 if k0.startswith('hood'):k=sat(sat(p.S('Scratches002',k=6,i=8)*1.8)*sat(.5+.4*q.cloud)+.5*step(spots(p,8,3,.06),0,.5));c=mix(c,.5*k,(128,125,118));h=h-.04*k
 k=sat(1.2*sat(.7-p.ao))*sat(.4+.8*q.film);c=mix(c,.65*k,(118,111,99));r=r+.2*k;return c,sat(r),m,h,s # lint and dust in the gaps
def red(p,w):return plastic(p,w,(140,38,30),.5,relief=9.)
def lid(p,w):
 c,r,m,h,s=plastic(p,w,(196,200,199),.40,'Plastic013B',.55,5.)
 if w:q=soil(p);k=sat(q.hand*.6+.3*q.film);r=r+.08*k;c=mix(c,.10*k,(168,158,138));k=sat(1.3*sat(.8-p.ao))*sat(.5+q.film);c=mix(c,.35*k,(128,116,94))
 return c,r,m,h,s
def straw(p,w):
 c,r,m,h,s=plastic(p,w,(206,206,198),.42,'Plastic013B',.4,3.);L=p.t['h'] if p.t['h']>p.t['w'] else p.t['w'];v=p.v if p.t['h']>p.t['w'] else p.u
 k=ga(p.x*0+np.minimum(np.abs(v-L*.735),np.abs(v-L*.265)) ,9)*(p.z>TOPZ+99)*(p.z<TOPZ+112);h=h+.05*k*np.sin(v*2.6);c=c*(1-.10*k*sat(np.sin(v*2.6+1.6)))[...,None];return c,r,m,h,s # pleats at the bend
def label(p,im,w,base,rough=.36):
 "Printed label under a thin gloss film, scuffed, one corner lifted."
 W,H=p.t['w'],p.t['h'];face=p.key.endswith('_top');u,v=p.u,p.v;c=full(p,base);m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.002*n(p.S('Paper004','Roughness',9,9));r=np.full(p.shape,rough,'f');s=p.slope('Paper004',9,2.,95)
 if face:c=stamp(p,im,W,H)
 if w and face:
  q=soil(p);c=c*(1+.03*q.cloud)[...,None]*np.array([1.,.975,.90],'f');k=sat(p.S('Scratches003',k=9,i=3)*1.5)*sat(.35+.5*q.cloud);c=mix(c,.5*k,(166,160,146));r=r+.2*k
  e=np.minimum(np.minimum(u,W-u),np.minimum(v,H-v));k=ga(np.maximum(e,0),1.3)*sat(.4+q.film);c=mix(c,.6*k,(88,77,60));r=r+.15*k
  for cx,cy,R in((0,H,5.),(W,0,3.2)):t=step(np.hypot(u-cx,v-cy)+1.1*n(p.S('SurfaceImperfections008',k=14,i=5)),R,R-1.);c=mix(c,t,(178,170,152));r=r+.3*t;h=h-.05*t
  c=mix(c,.2*sat(q.film*q.speck),(120,108,88))
 return c,sat(r),m,h,s
def height(p,w):
 k=36;im=Image.new('RGB',(34*k,56*k),(204,203,195));d=ImageDraw.Draw(im);ink=(30,31,34);d.rectangle((0,0,34*k,11*k),fill=(46,72,98));d.text((17*k,5.6*k),'HEIGHT',font=font('arialbd.ttf',int(6.4*k)),fill=(214,214,206),anchor='mm')
 for i,(t,f) in enumerate((('PRESS LEVER',4.1),('UP TO RAISE',4.1),('PUSH TOP DOWN',3.6),('TO LOWER',4.1))):d.text((17*k,(17.2+i*6.2+(5.6 if i>1 else 0))*k),t,font=font('arialbd.ttf',int(f*k)),fill=ink,anchor='mm')
 y=int(28.6*k);d.line((4*k,y,30*k,y),fill=ink,width=k//3)
 d.text((17*k,50*k),'LOCKS WHEN RELEASED',font=font('arial.ttf',int(2.5*k)),fill=ink,anchor='mm');d.rectangle((k//2,k//2,33.5*k,55.5*k),outline=ink,width=k//4);return label(p,im,w,(190,188,180))
def foil(p,w):
 a=Image.open(BR/'wordmark.png').getchannel('A');a=a.crop(a.getbbox());k=30;W,H=p.t['w'],p.t['h'];im=Image.new('RGB',(int(W*k),int(H*k)),(31,32,34));ww=int(W*k*.66);hh=int(a.height*ww/a.width)
 if hh>H*k*.6:hh=int(H*k*.6);ww=int(a.width*hh/a.height)
 a=a.resize((ww,hh),Image.LANCZOS);im.paste(Image.new('RGB',a.size,(208,206,197)),((im.width-ww)//2,(im.height-hh)//2),a);return label(p,im,w,(150,149,145),.3)
def milky(p,w):
 "Milky polypropylene: cloudy light passes, ribs of dried lime at the old water line."
 a=n(p.S('Plastic013B','Roughness',5,3));c=full(p,(212,218,217))*(1+.012*a)[...,None];r=.28+.03*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.004*a;s=p.slope('Plastic010',4,3.,4);k0=p.key.split('/')[0];o=np.full(p.shape,.50 if k0=='pitcher' else .66 if k0=='handle' else .42,'f')
 rimz=TOPZ+(150 if k0=='pitcher' else 85);o=np.maximum(o,.72*step(p.z,rimz-1,rimz+2)*(k0!='handle'));o=np.maximum(o,.68*step(p.z,TOPZ+8,TOPZ+2))
 q=soil(p)
 if k0=='pitcher':t=measure(p,w,q);c=mix(c,.94*t,(34,70,128));o=np.maximum(o,.95*t);r=r+.06*t;h=h+.02*t
 if not w:return c,r,m,h,s,o
 k=sat(p.S('Scratches003',k=3,i=8)*1.6)*sat(.35+.5*q.cloud);c=mix(c,.4*k,(228,229,225));r=r+.18*k;o=o+.22*k;f=sat(q.hand*.7+.35*q.film);r=r+.15*f;o=o+.10*f;c=mix(c,.10*f,(196,186,164))
 for z0,g in((82+1.2,1.),(96,.45),(61,.35)):
  if k0=='pitcher':t=ga(p.z-TOPZ-z0-.5*np.sin(np.arctan2(p.y-PY,p.x-PX)*3),.9)*g*sat(.6+.4*q.cloud);c=mix(c,.7*t,(232,230,220));o=o+.4*t;r=r+.3*t
 k=sat(1.2*sat(.8-p.ao)+.6*step(p.z,TOPZ+12,TOPZ+1))*sat(.35+q.film);c=mix(c,.35*k,(170,156,126));o=o+.15*k;r=r+.1*k;return c,sat(r),m,h,s,sat(o)
def water(p,w):
 a=n(p.S('SurfaceImperfections008',k=.8,i=3));return full(p,(176,196,198)),np.full(p.shape,.17,'f'),np.zeros(p.shape,'f'),.5+.004*a,p.slope('Plastic010',2,.6,4),np.full(p.shape,.30 if p.key.endswith('w1') else .42,'f')
def measure(p,w,q):
 "Blue printed measure, 100 to 800 ml, rubbed thin where the hand goes round: strength of the ink."
 k=16;W,H=46.2,101.;im=Image.new('L',(int(W*k),int(H*k)),0);d=ImageDraw.Draw(im);z=lambda ml:H-(11+ml*.104)
 for i in range(1,17):
  y=int(z(i*50)*k);big=i%2==0;d.rectangle((9*k,y-6,(24 if big else 17)*k,y+6),fill=255)
  if big:d.text((26*k,y),str(i*50),font=font('arialbd.ttf',int(6.4*k)),fill=255,anchor='lm')
 d.text((30*k,int(95.5*k)),'ml',font=font('arialbd.ttf',int(6.2*k)),fill=255,anchor='mm')
 v=p.z-(TOPZ-.3+40);ang=np.arctan2(p.y-PY,p.x-PX)-np.radians(28-90);u=(np.angle(np.exp(1j*ang))+np.radians(24))/np.radians(48)*W;R=np.hypot(p.x-PX,p.y-PY)
 on=((p.x-PX)*p.N[...,0]+(p.y-PY)*p.N[...,1]>.5*R)&(u>0)&(u<W)&(v>0)&(v<H);t=stamp(p,im,W,H,np.float32(np.clip(u,0,W)),np.float32(np.clip(v,0,H)))/255*on
 if w:t=t*(1-.8*sat(.55*np.exp(-((v-58)/26)**2)*sat(.5+.6*q.cloud)+.9*sat(q.scr*1.3)*sat(.4+.4*q.cloud)))
 return t
run(globals())
