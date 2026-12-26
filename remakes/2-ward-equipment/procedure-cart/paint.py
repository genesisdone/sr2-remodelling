"""python -X utf8 paint.py [sheet names] [clean] [worn]. Procedure cart: sand enamel, pale plastic-coated tray, satin steel, zinc, grey bumper and wheels, paper and card."""
from pathlib import Path
_s=(Path.cwd().parents[1]/'Bed/R1/paint.py').read_text(encoding='utf8');exec(compile(_s[:_s.rindex("if __name__")],'bed_paint','exec'))
SAND=(176,173,161);PULLS=((0,767),(0,664),(0,522),(0,377));CARD=((-161,767,90),(-161,664,90),(-146,522,120),(-161,377,90))
AT={'lock':(196,841)} # stamped number of the lock
cl=lambda p,k,i:n(p.S('SurfaceImperfections008',k=k,i=i))
def lines(p,u,v,seed,n_,U,V,L,b,tilt=.02):
 "Straight marks: feathered, broken, each its own weight."
 g=np.random.default_rng(seed);k=np.zeros(p.shape,'f');br=sat(.4+.45*cl(p,2.4,seed))
 for _ in range(n_):
  u0,v0,l,w,s,t=g.uniform(*U),g.uniform(*V),g.uniform(*L),g.uniform(*b),g.normal(0,tilt),g.uniform(.35,1.);a=u-u0;k=np.maximum(k,t*ga(v-v0-s*a,w)*step(np.abs(a),l/2,l*.3))
 return k*br
def enamel(p,w):
 a=n(p.S('PaintedMetal012','Roughness',7,61));c=full(p,SAND)*(1+.012*n(p.S('Metal041A','Color',5,62))+.008*a)[...,None];r=.46+.035*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.004*a;s=1.*p.slope('Plastic010',4,7.,64);x,y,z=p.x,p.y,p.z;k0=p.key.split('/')[0];N=p.N;fr=(N[...,1]<-.5)*(y<-262);sd=np.abs(N[...,0])>.5
 if k0=='case':
  for q in(-225,225): # spot welds of the back and front folds, pressed in a hair
   for zz in range(190,860,96):h=h-.05*step(np.hypot(y-q,z-zz),3.4,1.8)*sd
 if not w:return c,r,m,h,s
 q=soil(p);far=cl(p,.45,81);f2=cl(p,1.3,22);c=c*(1+.03*q.cloud+.035*far)[...,None];ye=sat(.4+.4*far);c=c*(1-ye[...,None]*np.array([.01,.03,.085],'f'))
 low=np.exp(-np.maximum(z-151,0)/70);edge=np.zeros(p.shape,'f')
 if k0.startswith('front'):
  j=int(k0[5])-1;a0,b0=((721,813),(600,718),(447,597),(154,444))[j];ez=np.minimum(z-a0,b0-z);ex=219-np.abs(x);edge=(1.1*np.exp(-np.maximum(z-a0,0)/5)+.55*np.exp(-np.maximum(np.minimum(ex,b0-z),0)/3.))*fr;px,pz=PULLS[j]
  d=np.hypot((x-px)/112,(z-pz)/40)+.16*far;k=np.exp(-np.maximum(d-.45,0)**2/.14)*sat(.5+.5*q.film+.25*q.hand)*fr;c=mix(c,.50*k,(104,94,78));r=r-.10*k # halo of hands round the pull
  k=np.exp(-((x-px)/52)**2)*ga(z-pz+22,15)*fr;t=k*lines(p,x,z,40+j,26,(-60,60),(pz-46,pz-6),(8,46),(.25,.7),.25);c=mix(c,.75*t,(214,211,199));h=h-.03*t # finger nails and rings
  k=np.exp(-np.maximum(b0-z,0)/3.5)*fr*sat(.4+.6*q.film);c=mix(c,.42*k,(92,84,70)) # dust lying on the upper edge
  cx,cz,cl_=CARD[j];u,v=x-cx,z-cz # label tape and what older labels left
  tp=step(np.maximum(np.abs(u)-cl_/2-6,np.abs(v)-10.5),.4,-.4)*fr;c=c*(1+.015*tp)[...,None];r=r*(1-tp)+(.24+.1*sat(q.film))*tp;c=mix(c,.42*ga(np.maximum(np.abs(u)-cl_/2-6,np.abs(v)-10.5),.9)*fr*sat(.4+.6*q.film),(92,82,64))
  for(jj,ux,uz,ww,hh,t)in((0,150,0,34,9,.6),(2,96,-52,46,11,.8),(3,-150,-60,48,12,1.),(3,130,-150,40,14,.5)):
   if jj==j:e=np.maximum(np.abs(x-ux-.03*(z-cz))-ww,np.abs(z-pz-uz)-hh)+1.6*f2;k=step(e,1.2,-1.2)*fr*sat(.5+.45*q.cloud);c=mix(c,.36*t*k,(134,122,97));r=r+.18*t*k;k=ga(e,1.3)*fr;c=mix(c,.45*t*k,(98,86,66))
 k=lines(p,x if not np.abs(N[...,0]).mean()>.5 else y,z,7+len(k0),46,(-270,270),(158,360),(22,170),(.7,2.6))*step(z,390,230)*(1-sat(N[...,2]));c=mix(c,.72*k,(46,45,43));r=r-.05*k # black rubber lines at bed-wheel height
 k=lines(p,x if not np.abs(N[...,0]).mean()>.5 else y,z,17+len(k0),30,(-270,270),(170,860),(30,240),(.3,.9));c=mix(c,.6*k,(122,117,106));h=h-.03*k
 post=np.exp(-np.maximum(243-np.abs(x),0)/5)*(z>151)*((k0=='case') if True else 0)*sat(.35+.6*f2)
 e=spots(p,11,4.,.5)*.30;ch=step(1.25*p.crest*(.5+.4*q.cloud)+.72*edge*sat(.45+.55*q.cloud)+.35*low*sat(.2+.5*far)+.25*post+e-.92,0,.10);ch=np.maximum(ch,.9*step(spots(p,15,5.,.006)-.4*(1-sat(.3+q.cloud)),0,.35));deep=step(spots(p,12,2.6,.45),-.1,.5)*ch;ru=step(spots(p,14,3.4,.32)+.5*low,0,.4)*deep
 t=full(p,(148,147,142));t=mix(t,deep,(112,108,102));t=mix(t,ru,(112,66,38));c=c*(1-ch[...,None])+t*ch[...,None];r=r*(1-ch)+.6*ch;m=m+.45*ch*deep*(1-ru);h=h-.09*ch;halo=sat(cv.GaussianBlur(ru,(0,0),2.2*p.s)*1.8-ch);c=mix(c,.45*halo,(142,98,62))
 if k0=='case':
  d=np.hypot((y+60)/46,(z-420)/40);dn=np.exp(-d**2)*sd*(x<0);h=h-.10*dn;k=dn*sat(sum(ga(y+60-i*9-.2*(z-420),1.6) for i in(-2,0,3)));c=mix(c,.6*k,(116,108,96)) # shallow dent with its scrapes
  k=(ga(np.hypot((y)*.0+z-792,0),16)*ga(np.abs(y)-165,40)+.7*ga(z-792,36)*step(np.abs(y),190,150))*sd*(x>0)*sat(.3+.7*q.film);c=mix(c,.35*k,(106,96,80))
 if k0=='back_sheet':
  k=ga(z-300,34)*lines(p,x,z,71,60,(-240,240),(230,370),(40,260),(.8,3.4),.01);c=mix(c,.75*k,(70,68,64));k=ga(z-300,40)*sat(.3+.6*f2);c=mix(c,.22*k,(112,104,92)) # where it knocks against the wall rail
  for x0,l in((84,190),(-128,120)):t=720-z;k=ga(x-x0-1.5*q.cloud,2.6)*step(t,0,14)*np.exp(-np.maximum(t,0)/l);h=h+.12*k;c=mix(c,.25*k,(150,143,124))
 for x0,z0,l,b in((-96,866,330,3.4),(150,866,210,4.4),(30,866,150,2.6)): # dried runs from the top
  al=x if np.abs(N[...,1]).mean()>.5 else y-40;t=z0-z;k=ga(al-x0-2*q.cloud,b)*np.exp(-np.maximum(t,0)/l)*sat(.4+.5*q.film)*(not k0.startswith('front'))*(z>151);c=mix(c,.42*k,(132,112,80));r=r+.1*k
 k=low*sat(.35+.55*q.film+.25*q.cloud);c=mix(c,.42*k,(106,96,80));r=r+.14*k
 if k0=='pan':k=sat(N[...,2])*sat(.55+.4*q.film);c=mix(c,.7*k,(104,96,84));r=r+.3*k
 q.grime=q.grime*.9;return dirt(p,q,c,sat(r),sat(m),h,s)
def under(p,w):
 c,r,m,h,s=metal(p,w,(134,134,129),'Metal041A',4.,2.,.5,.06,.4,.9,.5)
 if w:q=soil(p);k=sat(.5+.4*q.film+.2*q.cloud);c=mix(c,.5*k,(92,86,76));m=m*(1-.6*k);r=r+.2*k
 return c,sat(r),sat(m),h,s
def inside(p,w):
 a=n(p.S('PaintedMetal012','Roughness',5,3));c=full(p,(96,94,88))*(1+.03*a)[...,None];r=np.full(p.shape,.7,'f')+.02*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f');s=p.slope('Plastic010',4,6.,64)
 if w:q=soil(p);c=mix(c,sat(.4+.3*q.film),(72,67,58))
 return c,r,m,h,s
def bumper(p,w):
 c,r,m,h,s=rubberlike(p,w,(126,126,122),.8);s=s+.6*p.slope('Plastic018B',4,8.,3)
 if w:
  q=soil(p);f=cl(p,1.1,21);x,y,z=p.x,p.y,p.z;al=np.where(np.abs(p.N[...,1])>.7,x,y);co=np.exp(-np.hypot(253-np.abs(x),280-np.abs(y))/34);g=np.random.default_rng(5);k=np.zeros(p.shape,'f')
  for _ in range(70):u0,z0,l,b,t=g.uniform(-290,290),g.uniform(126,152),g.uniform(12,150),g.uniform(.5,2.4),g.uniform(.3,1.);k=np.maximum(k,t*ga(z-z0-.01*(al-u0),b)*step(np.abs(al-u0),l/2,l*.3))
  k=k*sat(.35+.4*f+1.1*co);c=mix(c,.8*k,(40,40,39));r=r-.06*k;t=sat(p.crest*(.5+.6*q.cloud)+.5*co*sat(f));c=mix(c,.45*t,(166,164,156));k=sat(p.N[...,2])*sat(.5+.5*q.film);c=mix(c,.6*k,(108,100,88));r=r+.15*k
  an=np.arctan2(y-250,x+223);cr=(x<-225)*(y>250)*(ga((an-2.25)*30-.8*np.sin(z*.5),.5)+.8*ga((an-2.5)*30-.7*np.sin(z*.4+1),.4)*step(z,142,136));c=mix(c,.9*sat(cr),(28,27,26));h=h-.25*sat(cr)
 return c,sat(r),m,h,s
def gripc(p,w):
 c,r,m,h,s=rubberlike(p,w,(150,147,136),.6)
 if w:f=cl(p,1.3,22);k=ga(p.y,70)*sat(.55+.4*f);c=mix(c,.4*k,(116,106,90));r=r-.12*k
 return c,sat(r),m,h,s
def trayc(p,w):
 a=n(p.S('PaintedMetal010','Roughness',6,31));c=full(p,(190,190,181))*(1+.012*a+.008*n(p.S('Metal041A','Color',5,62)))[...,None];r=.40+.035*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.004*a;s=.9*p.slope('Plastic010',4,5.,64)
 if not w:return c,r,m,h,s
 q=soil(p);x,y,z=p.x,p.y,p.z;f2=cl(p,1.3,22);far=cl(p,.5,81);up=sat(p.N[...,2]);fl=up*step(z,891,889);c=c*(1+.035*q.cloud+.03*far)[...,None];c=c*(1-sat(.4+.4*far)[...,None]*np.array([.01,.03,.09],'f'))
 k=lines(p,x*.94+y*.34,y*.94-x*.34,3,60,(-180,180),(-170,120),(14,90),(.2,.55),.5)*fl;c=mix(c,.7*k,(112,110,102));h=h-.05*k # scalpel and scissor cuts
 k=lines(p,x,y,5,60,(-250,250),(-280,280),(40,260),(.4,1.8),.35)*fl;c=mix(c,.38*k,(142,139,128));r=r+.12*k
 e=np.minimum(238.5-np.abs(x),268-np.abs(y));gr=np.exp(-np.maximum(e,0)/7)*sat(.5+.6*q.film+.2*q.cloud)*fl;c=mix(c,.72*gr,(94,82,62));r=r+.2*gr;k=np.exp(-np.maximum(e,0)/45)*sat(.2+.5*q.film+.3*far)*fl;c=mix(c,.30*k,(140,128,104))
 d=np.hypot(x+176,y-196)+2.5*f2;k=step(d,17.5,15.5)*fl;c=mix(c,.62*k,(142,84,40));c=mix(c,.55*ga(d-17,1.2)*fl,(96,52,26));d=np.hypot(x+146,y-214)+2*f2;c=mix(c,.5*step(d,5,3.6)*fl,(146,88,44)) # iodine
 for x0,y0,R,t in((150,-170,37,.7),(118,-200,37,.35),(-10,30,44,.4)):
  dx,dy=x-x0,y-y0;an=np.arctan2(dy,dx);d=np.hypot(dx,dy)+.6*np.sin(3*an+x0);k=t*ga(d-R,1.4)*sat(.5+.6*np.sin(an+x0)+.35*np.sin(3*an))*fl;c=mix(c,.8*k,(112,84,50))
 ed=np.maximum(np.abs(x-60-.05*y)-34,np.abs(y+150)-22)+1.3*f2;k=step(ed,1,-1)*fl*sat(.5+.5*q.cloud);c=mix(c,.42*k,(136,126,104));r=r+.22*k;c=mix(c,.5*ga(ed,1.2)*fl,(98,88,70)) # tape residue
 fw=(y<-262)*sat(.6+.5*f2)*step(np.abs(x),230,120);wo=sat(p.crest*(.5+.5*q.cloud)+.5*fw*p.crest);e_=spots(p,11,4.,.5)*.3;ch=step(1.05*wo+.45*fw*(z>890)+e_-.92,0,.1);ch=np.maximum(ch,.9*step(spots(p,15,4.,.004),0,.35));t=mix(full(p,(140,138,132)),step(spots(p,14,3.,.3),0,.4),(112,72,44));c=c*(1-ch[...,None])+t*ch[...,None];r=r*(1-ch)+.55*ch;m=m+.4*ch;h=h-.09*ch
 k=(1-up)*np.exp(-np.maximum(z-866,0)/8)*sat(.4+.6*q.film);c=mix(c,.4*k,(112,102,84));q.grime=q.grime*.8;return dirt(p,q,c,sat(r),sat(m),h,s)
def liner(p,w):
 a=n(p.S('Paper001','Color',5,3));c=full(p,(186,183,170))*(1+.03*a)[...,None];r=.85+.02*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f');s=p.slope('Paper001',5,8.,3)
 if w:q=soil(p);c=mix(c,.4*sat(.3+.6*q.film),(140,128,102))
 return c,r,m,h,s
def textpic(W,H,k,bg,rows,col=(38,38,42),f='arialbd.ttf'):
 im=Image.new('RGB',(int(W*k),int(H*k)),bg);d=ImageDraw.Draw(im)
 for t,x,y,z,a in rows:d.text((x*k,y*k),t,font=font(f,int(z*k)),fill=col,anchor=a)
 return im
def face_of(p,th):
 "Flat side of a small plate: its long and tall sides."
 return p.t['w']>30 and p.t['h']>30
def pack2(p,w):
 "Peel pack of gauze: white paper, thin blue print, clear film along the upper third, crimped rim."
 a=n(p.S('Paper004','Color',5,3));c=full(p,(202,202,197))*(1+.02*a)[...,None];r=.62+.03*a;m=np.zeros(p.shape,'f');W,H=p.t['w'],p.t['h'];h=np.full(p.shape,.5,'f');s=p.slope('Paper004',5,6.,3)
 if W>50 and H>40:
  k=12;im=textpic(118,119,k,(202,202,197),[('GAUZE SPONGES',10,58,5.4,'lm'),('4 IN x 4 IN   12 PLY',10,66,4.,'lm'),('REF 3170',108,58,4.,'rm'),('STERILE',10,82,4.,'lm'),('SINGLE USE.  DO NOT USE IF PACK IS OPEN OR DAMAGED.',10,90,2.6,'lm'),('PEEL HERE',59,16,3.2,'mm')],(56,84,130));d=ImageDraw.Draw(im);d.rectangle((0,0,118*k,46*k),fill=(192,199,203));d.text((59*k,14*k),'PEEL HERE',font=font('arialbd.ttf',int(3.2*k)),fill=(56,84,130),anchor='mm');d.polygon([(55*k,24*k),(63*k,24*k),(63*k,30*k),(66*k,30*k),(59*k,37*k),(52*k,30*k),(55*k,30*k)],fill=(56,84,130))
  wm=wordmark((255,255,255),30,8,(0,0,0),.98).convert('L').resize((30*k,8*k));im.paste(Image.new('RGB',wm.size,(56,84,130)),(74*k,96*k),wm)
  t=stamp(p,im,W,H);c=t*(1+.02*a)[...,None];e=np.minimum(np.minimum(p.u,W-p.u),np.minimum(p.v,H-p.v));h=h+.05*np.sin(2*np.pi*e/1.6)*step(e,7,6)
 if w:q=soil(p);c=c*np.array([1.,.985,.94],'f')*(1+.03*q.cloud)[...,None];cr=crease(p,31,1.2,20,.8,1.);h=h+.05*cr;c=c*(1+.04*np.minimum(cr,0))[...,None];c=mix(c,.25*sat(p.crest),(150,142,124))
 return c,sat(r),m,h,s
def cardcoat(p,w,base=(190,188,178)):
 a=n(p.S('Paper001','Color',5,7));c=full(p,base)*(1+.02*a)[...,None];r=.55+.03*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f');s=p.slope('Paper001',5,4.,7);return c,r,m,h,s
def wearcard(p,c,r,m,h,s):
 q=soil(p);c=c*np.array([1.,.975,.90],'f')*(1+.03*q.cloud)[...,None];W,H=p.t['w'],p.t['h'];e=np.minimum(np.minimum(p.u,W-p.u),np.minimum(p.v,H-p.v));k=np.exp(-np.maximum(e,0)/1.6)*sat(.3+.7*cl(p,2.,5));c=mix(c,.7*k,(150,134,106));r=r+.2*k;cr=crease(p,33,1.1,24,.6,1.);h=h+.05*cr;k=sat(-cr*.6-.5);c=mix(c,.3*k,(150,140,118));return dirt(p,q,c,sat(r),m,h,s)
def carton(p,w):
 "White carton with blue corners and a blue band, printed on every side."
 c,r,m,h,s=cardcoat(p,w);x,y=p.x-140,p.y-72;t=np.radians(14);X,Y=x*np.cos(t)+y*np.sin(t),-x*np.sin(t)+y*np.cos(t);zz=p.z-886.1;nx=p.N[...,0]*np.cos(t)+p.N[...,1]*np.sin(t);ny=-p.N[...,0]*np.sin(t)+p.N[...,1]*np.cos(t);side=np.abs(nx)>.7;out=(nx*X+ny*Y)>0;u=np.where(side,Y*np.sign(nx),-X*np.sign(ny));si=side.mean()>.5;Wd=78. if si else 122.;k=14;N_=(38,56,104);L=9 if si else 14
 im=textpic(Wd,97,k,(198,197,190),[('4 IN x 4 IN   12 PLY',L,64,4.2 if si else 6.,'lm'),('50 PACKS OF 2',L,72,3.6 if si else 4.6,'lm'),('STERILE',L,87,3.6 if si else 4.6,'lm'),('REF 3170',Wd-L,11,3.6 if si else 4.6,'rm')],N_);d=ImageDraw.Draw(im)
 for a_,b_ in((0,5 if si else 8),(Wd-(5 if si else 8),Wd)):d.rectangle((a_*k,0,b_*k,97*k),fill=N_)
 d.rectangle((0,21*k,Wd*k,55*k),fill=N_);d.text((L*k,45*k),'Gauze Sponges',font=font('arialbd.ttf',int((6.4 if si else 10.)*k)),fill=(214,214,208),anchor='lm');ww,hh=(26,8) if si else (40,12)
 wm=wordmark((255,255,255),ww,hh,(0,0,0),.98).convert('L').resize((ww*k,hh*k));im.paste(Image.new('RGB',wm.size,(214,214,208)),(L*k,24*k),wm)
 t_=stamp(p,im,Wd,97.,np.clip(u+Wd/2,0,Wd),np.clip(zz,0,97));c=c*(1-out[...,None])+t_*out[...,None]*(1+.0*c)
 return wearcard(p,c,r,m,h,s) if w else (c,r,m,h,s)
def carton2(p,w):
 c,r,m,h,s=cardcoat(p,w,(176,170,152));return wearcard(p,c,r,m,h,s) if w else (c,r,m,h,s)
def gauze(p,w):
 a=n(p.S('cotton_jersey','Color',8,3)) if 'cotton_jersey' in sc.ROWS else n(p.S('Fabric032','Color',8,3));g=np.cos(2*np.pi*p.x/.95)*np.cos(2*np.pi*p.y/.95);c=full(p,(204,203,196))*(1+.05*g+.04*a)[...,None];r=.92+.02*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.05*g;s=p.slope('Fabric031',9,10.,3)
 if w:q=soil(p);c=mix(c,.25*sat(.2+.6*q.film),(170,158,130))
 return c,r,m,h,s
def tapec(p,w):
 "Cloth tape: wound edge lines on the flat sides."
 a=n(p.S('Fabric031','Color',9,5));fl=np.abs(p.N[...,2])>.6;d=np.hypot(p.x-172,p.y+96);l=np.sin(2*np.pi*d/1.1+1.5*np.sin(np.arctan2(p.y+96,p.x-172)))*fl;c=full(p,(208,199,174))*(1+.05*a*(1-fl)+.06*l)[...,None];r=.82+.03*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.08*l;s=p.slope('Fabric031',9,9.,5)*(1-.7*fl[...,None])
 if w:q=soil(p);k=fl*sat(.45+.5*cl(p,2.,5))+.3*sat(q.film);c=mix(c,.42*sat(k),(128,116,96));c=mix(c,.35*sat(p.crest),(120,110,94))
 return c,r,m,h,s
def core(p,w):c,r,m,h,s=cardcoat(p,w,(186,180,166));return (mix(c,.25*np.ones(p.shape,'f'),(96,82,62)),r+.2,m,h,s) if w else (c,r+.2,m,h,s)
def board(p,w):
 a=n(p.S('Paper001','Color',2.4,5));b=n(cv.GaussianBlur(np.random.default_rng(p.seed).standard_normal(p.shape,dtype='f'),(0,0),max(.4,.45*p.s)));c=full(p,(150,113,74))*(1+.05*a+.05*b)[...,None];r=.52+.03*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.01*b;s=p.slope('Paper001',3,4.,5)
 if w:q=soil(p);k=sat(p.crest*(.7+.5*q.cloud));c=mix(c,.6*k,(178,146,106));r=r+.15*k;h=h-.05*k;c=mix(c,.25*sat(q.scr),(176,144,106));return dirt(p,q,c,r,m,h,s)
 return c,r,m,h,s
def form(p,w):
 "Round sheet filled in by hand."
 k=9;im=textpic(150,210,k,(200,199,190),[('STILWATER CORRECTIONAL FACILITY',75,10,5.6,'mm'),('INFIRMARY  -  TREATMENT ROUND',75,18,4.6,'mm'),('DATE',8,29,3.4,'lm'),('SHIFT',80,29,3.4,'lm'),('BED',14,39.5,3.,'mm'),('NAME / NO.',44,39.5,3.,'mm'),('TREATMENT',93,39.5,3.,'mm'),('INIT.',137,39.5,3.,'mm'),('SHARPS COUNTED',8,196,3.4,'lm'),('SIGNED',80,196,3.4,'lm')]);d=ImageDraw.Draw(im)
 for i in range(17):d.line((6*k,(35+i*9)*k,144*k,(35+i*9)*k),fill=(70,70,74),width=3)
 for x in(6,22,66,128,144):d.line((x*k,35*k,x*k,179*k),fill=(70,70,74),width=3)
 for a,b in((20,74),(94,144)):d.line((a*k,31.5*k,b*k,31.5*k),fill=(70,70,74),width=2)
 d.line((44*k,198*k,74*k,198*k),fill=(70,70,74),width=2);d.line((96*k,198*k,144*k,198*k),fill=(70,70,74),width=2)
 hw=lambda z:font('inkfree.ttf' if Path(FONT+'inkfree.ttf').exists() else 'segoepr.ttf' if Path(FONT+'segoepr.ttf').exists() else 'ariali.ttf',int(z*k));g=np.random.default_rng(3);ink=(34,48,104)
 d.text((24*k,29*k),'10-14',font=hw(6),fill=ink,anchor='lm');d.text((98*k,29*k),'2nd',font=hw(6),fill=ink,anchor='lm')
 for i,(b,m_,t) in enumerate((('1','41172','dressing L hand'),('2','38604','sutures out'),('4','40915','dressing, iodine'),('5','42260','splint check'),('7','39981','temp 38.1'),('8','40333','dressing R leg'),('9','41570','eye wash'))):
  y=48.5+i*9
  for s_,x in((b,14),(m_,44),(t,96)):d.text(((x+g.normal(0,.7))*k,(y+g.normal(0,.4))*k),s_,font=hw(6.4 if x<90 else 6.),fill=ink,anchor='mm')
  if i<6:d.text((136*k,y*k),'RK' if i%3 else 'JM',font=hw(6),fill=ink,anchor='mm')
 c,r,m,h,s=paperlike(p,im,w,(200,199,190),.8,clear=False)
 if w:X,Y=p.u,p.v;d_=np.hypot(X-118,Y-46);k_=ga(d_-36,1.2)*sat(.5+.6*np.sin(np.arctan2(Y-46,X-118)+1));c=mix(c,.42*k_,(140,104,66))
 return c,np.maximum(r,.7),m,h,s
def pen(p,w):
 "Blue barrel, bare metal tip."
 c,r,m,h,s=plastic(p,w,(24,52,132),.32,relief=2.);t=step(np.hypot(p.x+20.9,p.y+164.6),2.9,2.4);c=mix(c,t,(176,174,168));m=m+.9*t;return c,sat(r),sat(m),h,s
def green(p,w):return plastic(p,w,(44,112,62),.5,relief=3.)
def cardlabel(p,w,txt,seed,old=0):
 W,H=p.t['w'],p.t['h'];k=16;im=textpic(W,H,k,(198,196,184),[],);d=ImageDraw.Draw(im);f=font('arialbd.ttf',int(8.4*k));tw=d.textlength(txt,font=f)
 if tw>W*k*.9:f=font('arialbd.ttf',int(8.4*k*W*k*.9/tw))
 d.text((W*k/2,H*k*.52),txt,font=f,fill=(40,40,44),anchor='mm');c,r,m,h,s=paperlike(p,im,w,(170,164,146),.26,seed=seed)
 if w:c=c*np.array([1.,.95,.80],'f')**(.5+.5*sat(cl(p,1.,seed)))[...,None];e=np.minimum(p.u,W-p.u);t=ga(e-0,3.)*sat(.4+.6*cl(p,2.,seed));c=mix(c,.5*t,(140,118,80))
 return c,sat(r),m,h,s
def card1(p,w):return cardlabel(p,w,'INSTRUMENTS',3)
def card2(p,w):
 c,r,m,h,s=cardlabel(p,w,'DRESSINGS   TAPE',5)
 if w:e=p.t['w']-p.u+.3*p.v+1.5*cl(p,3.,9);k=step(e,9,6);c=mix(c,.7*k,(214,210,196));c=mix(c,.7*ga(e-9,.8),(96,86,66));r=r+.3*k;h=h+.05*k
 return c,sat(r),m,h,s
def card3(p,w):return cardlabel(p,w,'GLOVES  SYRINGES  -  COUNT EACH SHIFT',7)
def card4(p,w):return cardlabel(p,w,'LINEN',9)
def name(p,w):
 im=wordmark((206,204,196),58,20,(104,30,28),.70);d=ImageDraw.Draw(im);f=im.width/58;d.rectangle((1.*f,1.*f,57*f,19*f),outline=(206,204,196),width=max(2,int(.45*f)));c,r,m,h,s=paperlike(p,im,w,(150,149,143),.3)
 if p.t['w']<30:c=full(p,(150,149,143));m=np.ones(p.shape,'f')*.8
 return c,sat(r),m,h,s
def asset(p,w):
 k=22;im=Image.new('RGB',(50*k,20*k),(168,167,160));d=ImageDraw.Draw(im);d.rectangle((k*.6,k*.6,49.4*k,19.4*k),outline=(36,37,40),width=8);d.text((25*k,5.6*k),'STILWATER CORRECTIONAL',font=font('arialbd.ttf',int(3.*k)),fill=(36,37,40),anchor='mm');d.text((25*k,10.*k),'PROPERTY OF INFIRMARY',font=font('arialbd.ttf',int(3.*k)),fill=(36,37,40),anchor='mm');d.text((25*k,15.4*k),'No. 0317',font=font('arialbd.ttf',int(4.6*k)),fill=(36,37,40),anchor='mm')
 return paperlike(p,im,w,(150,149,143),.3)
def keytag(p,w):
 W,H=p.t['w'],p.t['h'];c,r,m,h,s=cardcoat(p,w,(178,160,118))
 if W>14 and H>25:im=textpic(18,34,20,(178,160,118),[('CART',9,15,5.,'mm'),('0317',9,22.5,6.,'mm')],(44,40,38));c=stamp(p,im,W,H)
 if w:q=soil(p);k=sat(.3+.5*q.film)+.6*sat(p.crest);c=mix(c,.4*sat(k),(104,86,58))
 return c,r,m,h,s
def satin(p,w):
 c,r,m,h,s=metal(p,w,(160,160,155),'Metal010' if 'Metal010' in sc.ROWS else 'Metal009',5.,2.2,.36,.06,.5,.15,.8);k0=p.key.split('/')[0]
 if w:
  q=soil(p);f=cl(p,1.3,22);k=0*f
  if k0.startswith('pull') and 'foot' not in k0:k=ga(p.x,26)*sat(.6+.4*f);c=mix(c,.45*k,(190,189,183));r=r-.08*k;k=ga(np.abs(p.x)-60,6)*sat(.4+.6*q.film)
  elif k0=='rail':k=ga(np.abs(p.y)-205,17)*sat(.3+.6*q.film);t=lines(p,p.x+p.y,np.arctan2(p.z-948,1)*8+p.x-p.y,9,50,(-480,480),(-500,500),(6,40),(.3,.8),.1)*sat(p.N[...,2]);c=mix(c,.6*t,(96,92,84))
  elif k0.startswith('post') and 'foot' not in k0:k=ga(p.z-866,7)*sat(.4+.5*q.film)+.7*ga(p.z-938,5)
  elif 'foot' in k0 or 'flange' in k0 or 'weld' in k0:k=sat(.45+.5*q.film)
  elif k0=='side_handle':t=ga(p.y,110)*sat(.5+.5*f);r=r-.08*t;c=mix(c,.25*t,(186,184,176));k=ga(np.abs(p.y)-165,9)
  c=mix(c,.55*k,(84,76,62));m=m*(1-.4*k);r=r+.12*k
 return c,sat(r),sat(m),h,s
def dishsteel(p,w):
 c,r,m,h,s=metal(p,w,(168,168,164),'Metal009',5.,2.,.26,.06,.4,.0,.8)
 if w:
  q=soil(p);f=cl(p,1.6,22);x,y=p.x+58,p.y-160;d=np.hypot((x+30)/52,(y+2)/20)+.12*f;k=ga(d-1,.06);c=mix(c,.6*k,(116,84,52));c=mix(c,.25*step(d,1,.85),(140,112,82));r=r+.12*step(d,1,.8);k=sat(q.film-.1);c=mix(c,.2*k,(120,114,102));r=r+.1*k
 return c,sat(r),sat(m),h,s
def brass(p,w):
 c,r,m,h,s=metal(p,w,(172,162,149),'Metal009',5.,2.,.34,.05,.5,.0,.7);return c,sat(r),m,h,s
def chrome(p,w):
 c,r,m,h,s=metal(p,w,(186,186,182),'Metal049B',5.,1.8,.18,.05,.3,.4,.5)
 if w:q=soil(p);f=cl(p,3.,31);k=sat(.1+.4*q.film+.25*f);c=mix(c,.35*k,(112,102,84));r=r+.16*k;k=sat(p.crease);c=mix(c,.6*k,(58,51,40));r=r+.2*k;m=m*(1-.4*k)
 return c,sat(r),sat(m),h,s
def zinc(p,w):
 c,r,m,h,s=metal(p,w,(156,156,151),'Metal041A',5.,2.2,.40,.06,.5,1.1,.8);k0=p.key.split('/')[0]
 if w and k0.startswith('slide'):q=soil(p);k=ga(np.abs(p.z-646)-14.5,2.2)*sat(.6+.5*q.cloud);c=mix(c,.8*k,(44,38,30));m=m*(1-.6*k)
 return c,sat(r),sat(m),h,s
def black(p,w):
 c,r,m,h,s=plastic(p,w,(42,42,41),.5,relief=7.)
 if w:q=soil(p);k=sat(p.N[...,2])*sat(.5+.5*q.film);c=mix(c,.42*k,(116,107,93));k=sat(p.crest*(.8+.5*q.cloud));c=mix(c,.55*k,(120,117,110))
 return c,sat(r),m,h,s
WH=((190,-224,94),(-190,-224,87),(190,222,98),(-190,222,84))
def tread(p,w):
 "Dark grey tread, paler tyre side, black gap, pale plastic centre, as on the photographed cart."
 i=int(np.argmin([np.hypot(p.x.mean()-a+41*np.cos(np.radians(t)),p.y.mean()-b+41*np.sin(np.radians(t))) for a,b,t in WH]));X,Y,t=WH[i];t=np.radians(t);u=(p.x-X)*np.cos(t)+(p.y-Y)*np.sin(t)+41;R=np.hypot(u,p.z-50);hb=step(R,33.6,32.8);c,r,m,h,s=rubberlike(p,w,(82,84,85),1.1);T=step(R,46.6,47.6);sd=(1-T)*(1-hb);c=c*(1+.72*sd)[...,None];c2,r2,m2,h2,s2=plastic(p,w,(160,161,159),.5,relief=8.);c=c*(1-hb[...,None])+c2*hb[...,None];r=r*(1-hb)+r2*hb;h=h*(1-hb)+h2*hb;s=s*(1-hb[...,None])+s2*hb[...,None];g_=ga(R-33.4,.9);c=mix(c,.85*g_,(24,24,25))
 if w:
  q=soil(p);f=cl(p,.9,21);k=T*sat(.55+.4*f);c=mix(c,.45*k,(78,72,63));r=r+.05*k;ln=ga(((np.arctan2(p.z-50,u)*50)%26)-13-2*f,.6)*T*sat(f);c=mix(c,.5*ln,(40,38,35));h=h-.08*ln
  k=step(R,24,12)*sat(.65+.4*q.cloud);b=n(cv.GaussianBlur(np.random.default_rng(4).standard_normal(p.shape,dtype='f'),(0,0),sigmaX=max(.4,.3*p.s),sigmaY=max(.5,3*p.s)));c=mix(c,.7*k,(72,65,56));c=mix(c,.5*k*sat(b),(128,121,108));r=r+.2*k;h=h+.08*k*b;k=(hb+.8*sd)*sat(.3+.5*q.film);c=mix(c,.38*k,(100,92,78));k=sd*ga(R-45.6,1.6)*sat(.4+.6*f);c=mix(c,.6*k,(60,57,52))
 return c,sat(r),m,h,s
if __name__=='__main__':run(globals())
