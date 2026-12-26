"""Finishes of the doors, for FiveODoors and FiveODoorsRear. Run by their paint.py after carpaint.py.
Lettering: place and size from the original (POLICE runs over both doors), redrawn sharp; colours from dcl_policelogo."""
from PIL import ImageChops
_L={}
def lettering():
 "Three pictures, 3 px a mm: blue, light edge, black. 1562 x 352 mm."
 if _L:return _L
 k=2;W,H=1562*k,352*k;S=3
 def text(t,face,w,h,shear,x,y):
  f=font(face,600);b=f.getbbox(t);im=Image.new('L',(b[2]-b[0]+1100,b[3]-b[1]+80),0);ImageDraw.Draw(im).text((540-b[0],40-b[1]),t,font=f,fill=255);q=im.height;im=im.transform(im.size,Image.AFFINE,(1,shear,-shear*q/2,0,1,0),Image.BICUBIC);im=im.crop(im.getbbox()).resize((int(w*k),int(h*k)),Image.LANCZOS);o=Image.new('L',(W,H),0);o.paste(im,(int(x*k),int(y*k)));return o
 big=text('POLICE','ariblk.ttf',1512,232,.22,8,92);small=text('STILWATER','timesbi.ttf',592,72,.05,18,2);from PIL import ImageFilter
 edge=big.filter(ImageFilter.MaxFilter(17));sh=ImageChops.offset(edge,int(30*k*.9),int(24*k*.8));sh=ImageChops.lighter(sh,ImageChops.offset(edge,int(14*k),int(10*k)))
 _L.update(blue=big,edge=edge,black=ImageChops.lighter(sh,small));return _L
def dirtup(p,k0=1.):
 "Road dirt thrown up along the bottom of the doors, streaks below the mouldings and handles."
 z=p.z;q=soil(p);far=cl(p,.35,81);f2=cl(p,1.4,22);k=sat((560-z)/300)**1.6*(.55+.35*far+.25*f2+.2*q.speck);return sat(k*k0)
def carpaint_(p,w,tone,letters=False):
 a=n(p.S('Plastic010','Color',9,3)) if False else 0;c=full(p,tone);g=np.random.default_rng(p.sseed);pe=n(cv.GaussianBlur(g.standard_normal(p.shape,dtype='f'),(0,0),max(.6,.9*p.s)));r=np.full(p.shape,.16,'f')+.012*pe;m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f')+.0016*pe;s=np.zeros((*p.shape,2),'f')
 on=p.on.astype(bool);sd=1 if on.any() and p.x[on].mean()>0 else -1
 if letters and on.any() and np.median(p.N[...,0][on]*sd)>.2:
  u=(p.y-170)*sd;v=p.z-614;L=lettering();b=[onplane(p,L[i],1562,352,u,v) for i in('black','edge','blue')];d=np.maximum.reduce(b)
  ck=step(np.abs(p.y-118),64,63.4)*step(np.abs(p.z-346),48,47.4);cb=((p.y>118)^(p.z>346)).astype('f')
  if w:
   wear=sat(1-.9*step(spots(p,16,2.2,.35)+.25*p.crest,.55,.8));b=[i*wear for i in b];ck=ck*wear
  c=mix(c,b[0],(17,17,18));c=mix(c,b[1],(206,210,214));c=mix(c,b[2],(38,68,132));c=mix(c,ck,(204,204,200));c=mix(c,ck*cb,(18,18,19));lay=np.maximum(d,ck);h=h+.02*lay;r=r+.10*lay
 if not w:return c,sat(r),m,h,s
 q=soil(p);far=cl(p,.35,81);f2=cl(p,1.4,22);white=sum(tone)>300
 r=r+.05*sat(.5+.4*far)+.10*q.scr*(.4+.5*q.cloud);c=c*(1-(.03 if white else -.05)*sat(.5+.5*far))[...,None]
 k=step(spots(p,31,.9,.12)+.28*p.crest*sat(.2+f2),.62,.74);c=mix(c,.85*k,(70,66,62) if white else (122,118,112));h=h-.03*k;r=r+.3*k # stone chips
 k=sat(q.scr*sat(far+.2))*.35;c=mix(c,k,(236,236,232) if not white else (170,170,166))
 k=dirtup(p);c=mix(c,.72*k,(122,108,88));r=r*(1-k)+.82*k;h=h+.01*k*f2
 k=sat(p.crease*(.7+.4*q.film)+.8*sat(.85-p.ao)*q.film);c=mix(c,.62*k,(66,58,48));r=r+.35*k
 k=sat(.10+.10*far+.12*q.film);c=mix(c,.35*k,(140,130,114));r=r+.10*k
 return c,sat(r),sat(m),sat(h),s
pwhite=lambda p,w:carpaint_(p,w,(214,214,209),True)
jamb=lambda p,w:carpaint_(p,w,(20,20,22))
def grain(p,w,tone,rough,size=1.,deep=1.,dirt=.3,shine=.0):
 "Moulded trim: leather grain in height and colour, shiny where hands and arms rub, dust in the grain."
 c,r,m,h,s=bedplastic(p,w,tone,rough,relief=10.*deep);g=n(p.S('Plastic010','Displacement',6./size,17)) if False else cl(p,9./size,17);h=h+.035*deep*g;c=c*(1+.05*g)[...,None]
 if not w:return c,sat(r),m,sat(h),s
 q=soil(p);far=cl(p,.6,51);k=sat(p.crest*.8+shine*sat(.5+.6*far));r=r-.13*k;c=c*(1-.05*k)[...,None];k=sat(dirt*(.45+.5*far+.4*q.film+.7*p.crease-.35*g));c=mix(c,.55*k,(104,92,74));r=r+.10*k
 k=sat(q.scr*(.3+.6*q.cloud))*.5;c=c*(1+.13*k)[...,None];k=sat(.55*sat(p.N[...,2])*(.4+.5*q.film+.3*q.speck));c=mix(c,.45*k,(150,142,126));r=r+.12*k
 return c,sat(r),m,sat(h),s
trimgrey=lambda p,w:grain(p,w,(128,131,134),.56,1.,1.,.34)
def vinylgrey(p,w):
 "Padded vinyl: coarser grain, a stitched-looking welt pressed along the rim, hand grease in the middle."
 c,r,m,h,s=grain(p,w,(134,137,140),.50,.75,1.4,.30,.35);return c,r,m,h,s
trimblack=lambda p,w:grain(p,w,(33,34,35),.52,1.3,.7,.42)
plasticdark=lambda p,w:grain(p,w,(38,39,41),.48,1.4,.6,.22,.3)
switchblack=lambda p,w:grain(p,w,(24,24,25),.40,2.,.25,.16,.6)
def markwhite(p,w):
 c,r,m,h,s=plas(p,w,(214,216,212),.42,.05,1.)
 return (c*(1-.18*sat(.4+.5*cl(p,3.,4)))[...,None] if w else c),r,m,h,s
def speaker(p,w):
 "Woven grille: threads over and under with dark holes, 1.7 mm apart, dust in the holes."
 c,r,m,h,s=plas(p,w,(92,95,98),.66,.15,2.);u,v=p.y,p.z;a=2*np.pi/1.7
 if p.s>1.2:
  t=.5+.5*np.cos(u*a);z=.5+.5*np.cos(v*a);hole=sat((1-t)*(1-z)*1.6);over=np.where((np.floor(u/1.7)+np.floor(v/1.7))%2>0,t,z);c=c*(1-.78*hole)[...,None]*(1+.10*(over-.5))[...,None];h=h-.22*hole+.05*over;r=r+.15*hole
 else:c=c*.80
 if w:q=soil(p);k=sat(.20+.3*cl(p,.7,5)+.3*q.film);c=mix(c,.4*k,(132,122,104))
 return c,sat(r),m,sat(h),s
def lampred(p,w):
 "Red reflector lens: fine upright ribs and prism dots, dust along the frame."
 c=full(p,(150,20,16));u=p.y;v=p.z;rb=np.abs(((u/2.6)%1)-.5)*2;pr=np.maximum(np.abs(((v/2.6)%1)-.5)*2,rb);c=c*(.72+.5*pr)[...,None];h=np.full(p.shape,.5,'f')+.09*pr;r=np.full(p.shape,.16,'f');m=np.zeros(p.shape,'f')
 if w:q=soil(p);k=sat(.12+.22*cl(p,.8,5)+.5*p.crease+.35*q.film);c=mix(c,.5*k,(120,100,80));r=r+.35*k+.14*q.scr
 return c,sat(r),m,sat(h),np.zeros((*p.shape,2),'f')
def goldzinc(p,w):
 "Yellow chromate: straw with green and pink clouds, black grease round the mouth."
 c,r,m,h,s=mach(p,w,(176,152,92),.36,1.,1.,3.,.18,.55,.06);a=cl(p,1.1,7);b=cl(p,.9,19);c=c*(1+np.stack([.06*b,.05*a,-.10*b+.04*a],-1));return np.clip(c,0,255),r,m,h,s
blacksteel=lambda p,w:mach(p,w,(28,28,29),.46,0.,1.,5.,.16,.15,.3,chip=.55)
def cagemesh(p,w):
 "Steel kick plate, scuffed by shoes along its lower half."
 c,r,m,h,s=mach(p,w,(40,41,42),.5,0.,1.,5.,.14,.15,.25,chip=.5)
 if w:q=soil(p);k=sat((620-p.z)/260)*sat(.35+.6*cl(p,.8,33))*(.35+.65*q.scr);c=mix(c,.7*k,(118,114,106));r=r+.12*k
 return c,sat(r),sat(m),h,s
def mirror(p,w):
 c=full(p,(222,226,228));r=np.full(p.shape,.03,'f');m=np.ones(p.shape,'f');h=np.full(p.shape,.5,'f')
 if w:q=soil(p);k=sat(.05+.12*q.film+.10*q.speck+.35*p.crease);c=mix(c,.5*k,(140,132,118));r=r+.35*k
 return c,sat(r),m*(1-.0),h,np.zeros((*p.shape,2),'f')
chrome=lambda p,w:chromed(p,w,.4)
def glass(p,w):
 "Tinted window glass: faint green grey, wiped arcs of dust, dried drops, dirt held along the rubber."
 c=full(p,(26,34,32));r=np.full(p.shape,.04,'f');m=np.zeros(p.shape,'f');h=np.full(p.shape,.5,'f');a=np.full(p.shape,.30,'f')
 if w:
  q=soil(p);far=cl(p,.35,71);edge=1-step(cv.distanceTransform(np.pad(p.on.astype('u1'),1),cv.DIST_L2,5)[1:-1,1:-1]/max(p.s,.1),4,46);k=sat(.05+.07*sat(far)+.07*q.film+.34*edge*(.5+.5*q.film)+.10*spots(p,51,2.4,.06)+.10*q.scr);c=mix(c,sat(2.2*k),(132,126,112));a=sat(a+.75*k);r=r+.55*k
 return c,sat(r),m,h,np.zeros((*p.shape,2),'f'),a
keysteel=lambda p,w:mach(p,w,(168,166,160),.34,1.,.7,2.,.05,.5,.06)
