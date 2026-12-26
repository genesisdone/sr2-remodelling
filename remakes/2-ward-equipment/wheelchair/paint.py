"""python -X utf8 paint.py [sheet names] [clean] [worn]. Wheelchair: pale vinyl slings, grey-white enamel, red one-piece wheels, grey tires, dull chrome."""
from pathlib import Path
_s=(Path.cwd().parents[1]/'Bed/R1/paint.py').read_text(encoding='utf8');exec(compile(_s[:_s.rindex("if __name__")],'bed_paint','exec'))
XT=265.5;SEAMS=np.linspace(-171,171,10)
cl=lambda p,k,i:n(p.S('SurfaceImperfections008',k=k,i=i))
def thread(c,h,d,s,p,w,col=(150,150,143)):
 "One stitched line: groove, thread every 4 mm, dirt that stays in it."
 g=ga(d,1.5);h=h-.20*g;on=step(np.abs(((s/4.)%1)-.5),.40,.30)*step(np.abs(d),.75,.35);c=mix(c,.45*g*(1.25 if w else .5),(92,86,74));c=mix(c,.8*on,col if w else (190,190,184));return c,h+.24*on
def vinyl(p,w,back=False):
 "Navy upholstery vinyl (47,54,70 in the game): leather grain, stitched channels, body shine, cracks that show the woven backing."
 k0=p.key.split('/')[0];x,y,z=p.x,p.y,p.z;a=n(p.S('Leather026','Color',7,1));b=n(p.S('Leather026','Roughness',7,1));c=full(p,(52,59,75))*(1+.02*a)[...,None];r=.50+.05*b;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.02*a;s=p.slope('Leather026',7,10.,1)+.4*p.slope('Leather032',4,6.,2)
 seat=k0.startswith('seat');bk=k0.startswith('back');calf=k0.startswith('calf');pad=k0.startswith('pad');lines=[];ax=np.abs(x)
 if seat:
  X,Y=np.maximum(ax-186,0),np.maximum(np.abs(y-4)-206,0);o=np.maximum(ax-206,np.abs(y-4)-226);R=20;qx,qy=np.maximum(ax-186,0),np.maximum(np.abs(y-4)-200,0);o=np.where((qx>0)&(qy>0),np.hypot(qx,qy)-R,np.maximum(ax-206,np.abs(y-4)-220));lines.append((o,np.where(np.abs(ax-206)<np.abs(np.abs(y-4)-220),y,x)))
  for q in SEAMS:lines.append((np.where(np.abs(y-4)<206,x-q,9),y))
  lines+=[(ax-243,y),(y-252,x),(y+246,x)]
 if bk:
  for q in(16,52,88,124,160,196):lines.append((np.where((z>566)&(z<980),ax-q,9),z))
  for q in(566,980):lines.append((np.where((ax>16)&(ax<196),z-q,9),x))
  lines+=[(ax-243,z),(z-1008,x),(z-538,x)]
 if calf:lines+=[(z-326,x),(z-406,x),(ax-214,z)]
 if pad:lines.append((z-(798+(y+287)*.0523+2.6)-1.,y+x))
 for d,q in lines:c,h=thread(c,h,d,q,p,w)
 pull=np.zeros(p.shape,'f')
 for sx,sy in([(i*XT,j) for i in(-1,1) for j in(-212,-72,70,214)] if seat else [(i*XT,j) for i in(-1,1) for j in(556,760,984)] if bk else [(i*226,j) for i in(-1,1) for j in(342,390)] if calf else []):
  u,v=(np.abs(x-sx),y-sy) if seat else (np.abs(x-sx),z-sy);d=np.hypot(u,v);an=np.arctan2(v,u+1e-3);k=np.exp(-d/55)*step(d,5,14)*np.cos(an*11+sx+sy*.3+1.2*np.sin(an*3+sy))*(.7 if calf else 1);pull=pull+k*(1-.4*np.abs(an))
 h=h+.16*pull
 if not w:return c,sat(r),m,h,s
 q=soil(p);f1,f2=cl(p,.8,21),cl(p,1.3,22);c=c*(1+.03*q.cloud+.025*f1)[...,None];ye=sat(.5+.45*f1);c=c*(1-ye[...,None]*np.array([.01,.03,.09],'f'))
 wr=crease(p,31,1.5,34,1.4 if seat else .3,1.)+.6*crease(p,32,1.1,20,.4 if seat else 1.2,1.);h=h+.06*wr*sat(.5+.5*f2);dk=np.minimum(wr,0);c=c*(1+.05*dk*sat(.5+.5*f2))[...,None]
 cut=np.zeros(p.shape,'f')
 if seat and not k0.startswith('seat_under'):
  sit=(ga(x-88,62)+ga(x+88,62))*ga(y+30,150)*sat(.75+.3*f2);c=mix(c,.42*sit,(146,143,132));r=r-.12*sit;s=s*(1-.55*sit[...,None])
  for u in(-46,58):k=ga(x-u-7*np.sin(y/70+u),3.2)*ga(y,210)*sat(.6+.4*f2);h=h-.18*k;c=mix(c,.38*k,(108,101,88)) # two long fold lines where the chair closes
  cr=ga(x-6*np.sin(y/90),4)*sat(.7+.4*f2);h=h-.22*cr;c=mix(c,.5*cr,(100,93,80))
  bias=1.05*step(y,238,262)*sat(.45+.5*f2)+.9*ga(np.hypot(x-104,y-256),26)+.55*np.exp(-np.abs(np.abs(ax-246))/7)*sat(.3+.6*f2)+.6*sum(ga(np.hypot(ax-250,y-v),13) for v in(-212,-72,70,214))
  cut=step(bias+.33*spots(p,11,3.,.5)-1.05,0,.12);d=np.hypot((x+62),(y-88)*.9)+8*np.sin(np.arctan2(y-88,x+62)*3)+3*f2;c=mix(c,.42*ga(d-78,2.6),(146,112,68));c=mix(c,.13*step(d,78,40),(160,132,90))
  d=np.hypot(x-140,y+120)+4*f2;c=mix(c,.34*ga(d-31,2.),(142,110,70)) # two dried rings
  k=ga((y-110)+.35*(x-120)+4*np.sin(x/9),.9)*(np.abs(x-120)<30);c=mix(c,.75*k,(48,56,92)) # slip of a ball pen
 if bk:
  rear=k0=='back_rear'
  if not rear:sh=ga(ax-20,150)*ga(z-880,95)*sat(.6+.4*f2);c=mix(c,.30*sh,(148,142,128));r=r-.10*sh;s=s*(1-.4*sh[...,None])
  else:
   k=sat(.35+.45*f1)*step(z,760,560);c=mix(c,.30*k,(138,132,118));k=ga(z-640-14*np.sin(x/40),26)*sat(.3+.6*f2);c=mix(c,.30*k,(112,104,92)) # rubbed by whoever pushes, stains low down
   im=Image.new('L',(2600,620),0);d=ImageDraw.Draw(im)
   for t,yy,sz in(('STILWATER',150,170),('MEMORIAL HOSPITAL',400,170)):d.text((1300,yy),t,font=font('STENCIL.TTF' if Path(FONT+'STENCIL.TTF').exists() else 'arialbd.ttf',sz),fill=255,anchor='mm')
   W,H=300.,71.5;v=(z-(900-H/2));u=W/2+x;t=stamp(p,im,W,H,np.clip(u,0,W),np.clip(v,0,H))/255*(np.abs(x)<W/2)*(np.abs(z-900)<H/2);t=t*sat(.75+.35*q.cloud-.7*step(spots(p,17,2.2,.12),0,.3));c=mix(c,.74*t,(58,62,74))
   im=Image.new('L',(1500,300),0);ImageDraw.Draw(im).text((750,150),'INFIRMARY',font=font('segoeprb.ttf' if Path(FONT+'segoeprb.ttf').exists() else 'comicbd.ttf',205),fill=255,anchor='mm');W,H=150.,30.;u=x-60;v=z-(828-H/2)+.03*(x-135);t=stamp(p,im,W,H,np.clip(u,0,W),np.clip(v,0,H))/255*(u>0)*(u<W)*(v>0)*(v<H);c=mix(c,.62*t*sat(.7+.3*q.cloud),(66,76,104))
  bias=.9*np.exp(-np.abs(z-(1016 if not rear else 1018))/6)*sat(.35+.6*f2)+.7*ga(z-526,8)*sat(.4+.5*f2)+.55*np.exp(-np.abs(ax-XT-13)/4)*sat(.3+.6*f2);cut=step(bias+.33*spots(p,11,3.,.5)-1.0,0,.12)
 if calf:
  k=sat(.45+.5*f2)*step(z,372,322);c=mix(c,.34*k,(110,101,86));cr=ga(x,3.5);h=h-.2*cr;c=mix(c,.45*cr,(98,91,78));bias=.95*np.exp(-np.abs(z-318)/6)*sat(.4+.6*f2)+.6*ga(np.hypot(x-70,z-352),18);cut=step(bias+.33*spots(p,11,3.,.5)-1.0,0,.12);d=np.hypot(x+118,(z-368))+5*f2;c=mix(c,.4*ga(d-26,2.2),(146,112,70))
  k=np.maximum(ga((z-350)-.25*(x-40),1.6)*(np.abs(x-40)<46),ga((z-338)+.1*(x+60),2.4)*(np.abs(x+60)<38))*sat(.5+.6*q.film);c=mix(c,.6*k,(52,49,46)) # shoe heels
 if pad:
  T=step(p.N[...,2],.4,.85);hd=T*ga(y-70,75)*sat(.55+.45*f2);c=mix(c,.52*hd,(112,102,86));r=r-.14*hd;s=s*(1-.5*hd[...,None]);k=T*sat(.3+.5*f2);c=mix(c,.24*k,(142,134,118))
  bias=.75*p.crest*sat(.4+.5*f2)+.75*np.exp(-np.maximum(0,118-y)/12)*sat(.3+.6*f2)+.35*T*ga(np.hypot(x-np.sign(x)*XT,y-28),30);cut=step(bias+.33*spots(p,11,3.4,.5)-1.0,0,.12)
  if x.mean()<0: # split on the left pad, yellow foam behind it
   t=np.radians(62);X,Y=(x+XT-6)*np.cos(t)+(y-74)*np.sin(t),-(x+XT-6)*np.sin(t)+(y-74)*np.cos(t);wd=3.6*np.sqrt(np.clip(1-(X/12.5)**2,0,1))+.3*np.sin(X*1.7);sl=T*step(np.abs(Y),wd+.35,wd-.35)*(np.abs(X)<12.5);fo=n(cv.GaussianBlur(np.random.default_rng(5).standard_normal(p.shape,dtype='f'),(0,0),.45*p.s));c=c*(1-sl[...,None])+(np.array((172,132,66),'f')*(1+.16*fo)[...,None])*sl[...,None];r=r*(1-sl)+.95*sl;h=h-.32*sl+.1*sl*fo;lip=T*ga(np.abs(Y)-wd-.8,.8)*(np.abs(X)<14);c=mix(c,.5*lip,(98,90,76));h=h+.12*lip
 # worn through: top film gone, woven cotton backing below, curled dirty lip
 wv=n(p.S('Fabric031','Color',9,5));t=full(p,(138,128,108))*(1+.13*wv)[...,None];c=c*(1-cut[...,None])+t*cut[...,None];r=r*(1-cut)+.92*cut;h=h-.16*cut+.03*cut*wv;s=s*(1-cut[...,None])+p.slope('Fabric031',9,10.,5)*cut[...,None];lip=sat(cv.GaussianBlur(cut,(0,0),1.1*p.s)*1.8-cut);c=mix(c,.45*lip,(104,96,82))
 net=sat(cl(p,4,41)-.2)*step(n(p.S('PaintedMetal014','Rust',5,42)),.9,2.)*sat(.3+pull*.8+p.crest);c=mix(c,.6*net,(90,82,70));h=h-.1*net
 c=mix(c,.42*sat(pull*-.8)*sat(.5+.4*f2),(112,104,90));q.grime=q.grime*.8;q.dust=q.dust*.6;return dirt(p,q,c,r,m,h,s)
def backing(p,w):
 a=n(p.S('Fabric031','Color',8,5));c=full(p,(128,121,105))*(1+.10*a)[...,None];r=.9+.02*a;m=0*a;h=.5+.05*a;s=p.slope('Fabric031',8,11.,5)
 if w:
  q=soil(p);f=cl(p,.9,21);c=c*(1+.05*f)[...,None];d=np.hypot(p.x+62,(p.y-88)*.9)+6*f;c=mix(c,.4*ga(d-70,5.),(92,70,44));c=mix(c,.22*step(d,70,30),(98,78,52))
  for x0 in(-206,-171,-133,-95,-57,-19,19,57,95,133,171,206):k=ga(p.x-x0,.9)*step(np.abs(((p.y/4)%1)-.5),.42,.3)*(np.abs(p.y)<222);c=mix(c,.6*k,(176,172,158));h=h+.1*k
  return dirt(p,q,c,r,m,h,s)
 return c,r,m,h,s
def board(p,w):
 a=n(p.S('wood_cabinet_worn_long','Color',5,3).mean(-1) if p.S('wood_cabinet_worn_long','Color',5,3).ndim==3 else p.S('wood_cabinet_worn_long','Color',5,3));c=full(p,(94,76,55))*(1+.12*a)[...,None];r=.82+.02*a;m=0*a;h=.5+.03*a;s=p.slope('wood_cabinet_worn_long',5,7.,3)
 return dirt(p,soil(p),c,r,m,h,s) if w else (c,r,m,h,s)
def enamel(p,w):
 c,r,m,h,s=coat(p,w,(172,173,170),1.15)
 if w:
  k0=p.key.split('/')[0];x,y,z=p.x,p.y,p.z;q=soil(p);f=cl(p,1.1,90)
  if k0.startswith('hanger'):b=ga(z-300,46)*sat(p.N[...,1]*1.4)*sat(.45+.6*f);k=sat(n(p.S('Scratches003',k=2.6,i=91))*.6)*b;c=mix(c,.85*sat(1.6*k),(150,149,145));m=m+.7*sat(1.6*k);c=mix(c,.40*b,(120,112,100)) # door plates and bed frames
  if k0.startswith('arm_'):b=ga(z-770,40)*step(y,150,200)*sat(.5+.5*f);c=mix(c,.36*b,(132,122,102));r=r-.1*b
  if k0.startswith('post'):b=step(z,1040,1072)*sat(.5+.5*f);c=mix(c,.42*b,(118,108,90));r=r-.12*b # hands slide forward off the grips
  if k0.startswith('base'):k=sat(p.N[...,2])*sat(.45+.6*f);c=mix(c,.42*k,(116,107,92));r=r+.12*k;t=sat(n(p.S('Scratches003',k=1.6,i=93))*.5)*sat(p.N[...,2])*step(np.abs(y+320),70,40);c=mix(c,.8*t,(148,147,143));m=m+.6*t # foot of whoever tips it over a kerb
  if k0.startswith('cross'):k=ga(np.hypot(x,z-419)-24,8)*sat(.4+.7*f);c=mix(c,.7*k,(96,90,84));m=m+.45*k;r=r-.05*k # rubs on itself at the crossing
  if k0.startswith(('arm-','arm1','arm-1','crown')) or z.max()<260:k=step(z,250,90)*sat(.45+.6*f);c=mix(c,.36*k,(104,94,78));ru=step(spots(p,71,3.,.10)+.5*p.crest,.1,.7);c=mix(c,.7*ru,(112,68,40));r=r+.2*ru
 return c,sat(r),m,h,s
def ribbed(p,w):
 "Skirt plate: 14 rolled ribs, enamel rubbed off their tops by sleeves and wheels."
 z0=p.z-(p.y+243)*.0538;u=(z0-588)/8.2;rb=np.cos(2*np.pi*u)*step(z0,584,590)*step(z0,692,687);c,r,m,h,s=coat(p,w,(184,185,179),.8);h=np.clip(h+.14*np.clip(rb*1.6,-1,1)*min(1.,p.s/3),0,1)
 if w:
  q=soil(p);f=cl(p,1.,90);out=p.N[...,0]*np.sign(p.x)>0;c=mix(c,.30*sat(-rb)*sat(.45+.6*f),(104,95,80));t=sat(rb-.3)*sat(.15+.65*f+.4*q.scr);c=mix(c,.55*t,(160,160,156));m=m+.45*t
  if out.mean()>.5:k=ga(np.hypot(p.y+255,p.z-371.5)-368,16)*sat(.4+.7*q.film);c=mix(c,.42*k,(74,70,64));r=r+.1*k # tire dust thrown at it
  else:k=ga(p.z-640,60)*sat(.3+.6*f);c=mix(c,.26*k,(136,126,106))
 return c,sat(r),m,h,s
def red(p,w):
 "Molded glass-filled composite, brown black, rust-stained as in the game."
 a=n(p.S('Plastic018B','Roughness',5,3));b=n(cv.GaussianBlur(np.random.default_rng(p.seed).standard_normal(p.shape,dtype='f'),(0,0),max(.5,.4*p.s)));c=full(p,(48,42,35))*(1+.035*a+.025*b)[...,None];r=.56+.04*a;m=np.zeros(p.shape,'f');h=.5+.02*a+.012*b;s=p.slope('Plastic010',4,11.,4)
 k0=p.key.split('/')[0]
 if k0.startswith('hub'):d=np.hypot(p.y+255-29,p.z-371.5-20);h=h-.14*ga(d-4.6,.7) # gate mark of the mold
 if not w:return c,r,m,h,s
 q=soil(p);f=cl(p,1.,21);c=c*(1+.05*q.cloud+.05*f)[...,None];out=sat(np.abs(p.N[...,0]));c=mix(c,.22*out*sat(.5+.6*f),(98,72,50));r=r+.06*out*sat(.5+.5*f)
 ed=sat(p.crest*(.55+.6*q.cloud)+.25*step(spots(p,12,5.,.12),0,.5));sc_=sat(n(p.S('Scratches003',k=2.2,i=66))*.55)*sat(.35+.6*f);c=mix(c,.62*sat(ed+.32*sc_),(126,108,90));r=r+.08*ed;h=h-.05*sc_
 k=sat(1.3*p.crease+1.2*sat(.86-p.ao)+.28*q.film*step(p.z,300,60)+.22*sat(p.N[...,2])*q.film);c=mix(c,.62*sat(k),(104,92,76));r=r+.15*sat(k);q.dust=q.dust*1.3;return dirt(p,q,c,r,m,h,s)
def tire(p,w):
 a=n(p.S('Rubber004','Roughness',4,3));c=full(p,(88,87,84))*(1+.05*a)[...,None];r=.78+.04*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.02*a;s=p.slope('Rubber004',4,11,4)
 if not w:return c,r,m,h,s
 q=soil(p);f=cl(p,.8,21);big=p.z.max()>300;cy,cz=(-255.,371.5) if big else (float(p.y.mean()),121.6);R=371.5 if big else 121.4;cx=float(np.sign(p.x.mean()))*300.5
 rad=np.hypot(p.y-cy,p.z-cz) if big else np.hypot(np.hypot(p.x-p.x.mean(),p.y-p.y.mean()),p.z-cz);tr=step(rad,R-6,R-1.5);c=c*(1+.05*f)[...,None];c=mix(c,.52*tr*sat(.55+.5*f),(134,127,113));r=r+.08*tr
 an=np.arctan2(p.z-cz,p.y-cy);side=(1-tr);ck=step(n(p.S('PaintedMetal014','Rust',4,42)),.8,1.8)*side;c=mix(c,.5*ck,(44,42,40));h=h-.12*ck;k=side*ga(rad-(R-14),3.)*sat(.4+.6*f);c=mix(c,.45*k,(60,57,52))
 fl=ga(np.angle(np.exp(1j*(an+1.571)))*R,42)*tr;r=r-.12*fl;c=mix(c,.35*fl,(70,67,62));sc_=sat(n(p.S('Scratches003',k=1.8,i=66))*.5);c=mix(c,.35*sc_*side,(130,126,116));return dirt(p,q,c,r,m,h,s)
def chrome(p,w):
 c,r,m,h,s=metal(p,w,(196,197,198),'Metal041A',6.,1.2,.17,.05,.5,.35,.5)
 if w:
  q=soil(p);f=cl(p,1.1,21);k0=p.key.split('/')[0];pit=step(spots(p,5,1.1,.05)+.35*sat(-p.N[...,2])+.25*f-.2,0,.4);c=mix(c,.85*pit,(96,62,40));r=r+.4*pit;m=m*(1-.8*pit);h=h-.12*pit;halo=sat(cv.GaussianBlur(pit,(0,0),1.3*p.s)*1.6-pit);c=mix(c,.4*halo,(134,106,80))
  if k0.startswith('handrim'):hz=sat(.45+.5*f);c=mix(c,.16*hz,(150,146,138));r=r+.09*hz;an=np.arctan2(p.z-371.5,p.y+255);sc_=sat(n(p.S('Scratches003',k=2.4,i=66))*.7)*sat(np.abs(p.N[...,0])+.2);r=r+.13*sc_
  if k0.startswith('shoe'):k=sat(p.crest+.4);c=mix(c,.4*k,(186,185,180));bar=np.cos(p.x*1.25);h=h+.12*np.clip(bar*2,-1,1)
 return c,sat(r),m,h,s
def nickel(p,w):
 c,r,m,h,s=metal(p,w,(170,164,150),'Metal041A',6.,1.2,.30,.05,.6,.4,.5)
 if w and p.seed%3==0:q=soil(p);k=sat(.5+.45*n(p.S('Metal053C','Rust',4,13)));c=mix(c,.75*k,(104,66,42));r=r+.3*k;m=m*(1-.7*k)
 return c,sat(r),m,h,s
def zinc(p,w):
 c,r,m,h,s=metal(p,w,(158,158,152),'Metal041A',5.,2.2,.40,.06,.5,1.2,.8)
 if w:k=step(spots(p,5,2.4,.18),0,.5);c=mix(c,.4*k,(196,195,188));r=r+.2*k;m=m*(1-.5*k)
 return c,sat(r),m,h,s
def alu(p,w):
 c,r,m,h,s=metal(p,w,(152,152,148),'Metal027',4.,3.,.46,.06,.6,.0,.8)
 if w:q=soil(p);k=sat(p.crest*(.6+.5*q.cloud));c=mix(c,.55*k,(196,195,190));r=r-.12*k;sc_=sat(n(p.S('Scratches002',k=2.2,i=66))*.6);c=mix(c,.4*sc_,(186,185,180));h=h-.05*sc_;k=sat(-p.N[...,2])*sat(.4+.5*q.film);c=mix(c,.4*k,(92,84,72));r=r+.15*k
 return c,sat(r),m,h,s
def tread(p,w):
 "Footplate top: twelve cast ribs, black dirt between them."
 c,r,m,h,s=alu(p,w);v=p.v;H=p.t['h'];W=p.t['w'];L=(p.u,p.v) if W>=H else (p.v,p.u);a=np.abs(p.x);u=a if True else 0;rb=np.cos(2*np.pi*(np.abs(p.x)-62)/15.);inn=step(np.minimum(np.minimum(p.u,W-p.u),np.minimum(p.v,H-p.v)),7,10);h=np.clip(h+.17*np.clip(rb*1.7,-1,1)*inn,0,1)
 if w:q=soil(p);g=step(-rb,-.35,.45)*inn*sat(.6+.5*q.cloud);c=mix(c,.78*g,(58,52,44));r=r+.35*g;m=m*(1-.85*g);t=step(rb,.2,.8)*inn*sat(.4+.6*q.cloud);c=mix(c,.5*t,(202,201,196));r=r-.12*t;mud=step(spots(p,21,9.,.16),0,.8)*inn;c=mix(c,.55*mud,(112,98,78));r=r+.3*mud;m=m*(1-.8*mud)
 return c,sat(r),m,h,s
def grip(p,w):
 a=n(p.S('Rubber004','Roughness',4,3));c=full(p,(62,68,73))*(1+.05*a)[...,None];r=.70+.04*a;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.015*a;s=p.slope('Rubber004',4,12,4)
 al=-p.y-430;d=np.hypot(np.abs(p.x)-XT,p.z-1078.6);end=p.y<-576
 h=h-.25*np.where(end,step(d,3.6,2.8),0)
 if w:
  q=soil(p);f=cl(p,1.4,21);T=sat(p.N[...,2])*ga(al-62,46)*sat(.6+.4*f);c=mix(c,.45*T,(66,61,55));r=r-.26*T;s=s*(1-.6*T[...,None]);k=sat(-p.N[...,2])*sat(.4+.7*q.film);c=mix(c,.42*k,(112,104,92));an=np.arctan2(p.z-1078.6,np.abs(p.x)-XT);ck=np.where(end,ga(np.sin(an*2.5+.6)*d,.5)*step(d,4,6),0);c=mix(c,.7*ck,(22,21,20));h=h-.18*ck;return dirt(p,q,c,r,m,h,s)
 return c,r,m,h,s
def ivory(p,w):return plastic(p,w,(196,190,172),.45)
def badge(p,w):
 im=wordmark((206,204,196),64,64,(28,29,31),.78);d=ImageDraw.Draw(im);k=im.width/64;d.rectangle((2.2*k,2.2*k,61.8*k,61.8*k),outline=(170,169,162),width=max(2,int(.8*k)));d.text((32*k,53*k),'WHEELCHAIRS',font=font('arialbd.ttf',int(5.2*k)),fill=(182,180,172),anchor='mm')
 c,r,m,h,s=paperlike(p,im,w,(151,150,146),.34)
 if w:o=np.hypot(p.u-60,p.v-3);k=step(o+2*cl(p,3,9),13,9);c=mix(c,.9*k,(150,144,130));r=r+.3*k;h=h-.05*k;c=mix(c,.6*ga(o+2*cl(p,3,9)-13,1.1),(196,193,184))
 return c,sat(r),m,h,s
def rating(p,w):
 k=30;im=Image.new('RGB',(50*k,15*k),(168,168,163));d=ImageDraw.Draw(im);d.rectangle((k*.6,k*.6,49.4*k,14.4*k),outline=(40,42,48),width=9);d.text((25*k,5*k),'MAX LOAD',font=font('arialbd.ttf',int(4.*k)),fill=(38,40,46),anchor='mm');d.text((25*k,10.2*k),'113 KG / 250 LB',font=font('arialbd.ttf',int(4.6*k)),fill=(38,40,46),anchor='mm');return paperlike(p,im,w,(150,149,145),.36)
if __name__=='__main__':run(globals())
