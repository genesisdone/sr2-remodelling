"""Finishes that only the gearbox and drive shaft have, read off single/gear_right, gear_left, gear_label, gear_pan_under, range_sensor and the drive shaft photos. Loaded after enginepaint.py."""
def castalu(p,w):
 "Case: pale chalky sand casting on top; below a sharp, wandering tide line it is soaked brown with old oil, glossy towards the pan rail; the same at the joints of the housings and at the rear seal (gear_right, gear_left)."
 c,r,m,h,s=cast(p,w,(164,165,160),.7,.45,.6,(104,86,62),lump=.45);g=cl(p,3.2,71);c=c*(1+.035*g)[...,None]
 if w:
  f=cl(p,.55,61);e=cl(p,1.9,62);tide=-18+30*f+9*e;d=tide-p.z;low=step(d,-2.5,3.)*(.45+.4*step(d,10,75));rim=np.exp(-(d/4.)**2)*.18;blot=step(.62*cl(p,.42,63)+.25*e,.62,.72)*.38*step(p.z,130,60)
  seam=np.exp(-((p.y-478)/14)**2)*(.35+.65*sat(.5+.5*f))+step(p.y,690,745)*step(p.y,800,770)*(.4+.6*sat(.5+.5*f));k=sat(np.maximum(np.maximum(low+rim,blot),.5*seam));c=mix(c,k,(78,63,46));m=m*(1-.6*k);r=r*(1-k)+(.36+.14*sat(.5+.3*e))*k
 return c,sat(r),sat(m),h,s
def pansteel(p,w):
 "Pan: light grey steel with thin road dust, dark along its rim where oil creeps out, the maker's name pressed into the raised middle."
 solid(p,11,True);c,r,m,h,s=mach(p,w,(142,142,138),.46,.95,1.,3.,.16,.45,.45);d=sat(-p.N[...,2])
 t=(onplane(p,words([('ULTOR',46,10,11.)],92,20,14),92,20,p.y-322,p.x-12) if np.median(p.N[...,2][p.on.astype(bool)] if p.on.any() else [1])<-.3 else 0*p.x)*step(d,.9,.97)*step(p.z,-170,-174);t2=cv.GaussianBlur(t,(0,0),max(.5,.5*p.s));h=h+.12*t2;c=c*(1+.10*t2)[...,None]
 if w:k=sat(step(p.z,-160,-144)*(.4+.6*sat(.5+cl(p,.8,23))));c=mix(c,.55*k,(58,48,38));m=m*(1-.5*k);r=r+.05*k
 return c,sat(r),sat(m),sat(h),s
def label(p,w):
 "Works label as on gear_label.png: white edge, pale green field, three small codes on the left, a big number on the right, the bar code along the lower edge."
 c,r,m,h,s=plas(p,w,(214,213,204),.55,.12,2.);W,H=p.t['w'],p.t['h']
 if W>40 and H>30 and not p.key.endswith('_low'):
  a,b=p.u-W/2,p.v-H/2;q=step(np.maximum(np.abs(a+3.5)-29,np.abs(b-6)-15.5),.4,-.2);c=mix(c,.9*q*(.86+.14*sat(.5+cl(p,2.,31))),(158,196,142))
  t=onplane(p,words([('AG-4704',18.5,8.5,6.4),('ULTOR 7000',18.,16.2,4.2),('059704',16.,23.4,6.),('10',55,16.5,17.),('S T I L W A T E R',36,49.4,2.1)],70,52,20,face='consolab.ttf'),70,52,a,b);g=np.random.default_rng(59);x=np.cumsum(g.choice((.5,.5,1.,1.5),90));im=Image.new('L',(1160,250),0);dr=ImageDraw.Draw(im);[dr.rectangle((x0*20,0,x1*20,250),fill=255) for x0,x1 in zip(x[::2],x[1::2]) if x1<57.5];bc=onplane(p,im,58,12.5,a,b+15.2)
  c=mix(c,.92*np.maximum(bc,t),(27,28,29))
  if w:k=sat(.35*cl(p,.9,17)+.6*p.crest+.55*step(b,-14,-26)*sat(.4+cl(p,1.4,18)));c=mix(c,.5*k,(116,96,70))
 return c,sat(r),m,h,s
def convertersteel(p,w):
 "Converter: bare welded steel gone brown-grey, darker round the weld."
 solid(p,12,True);c,r,m,h,s=mach(p,w,(126,120,112),.5,.95,1.,4.,.55,.3,.05);t=np.arctan2(p.z,p.x);c=c*(1+.03*np.cos(np.hypot(p.x,p.z)*2.4))[...,None];return c,sat(r),sat(m),h,s
def brushedalu(p,w):
 "Shaft tube: drawn aluminium, dull with road film, a yellow paint stripe round it near the front, brown at the welds."
 solid(p,13,True);c,r,m,h,s=mach(p,w,(166,167,165),.40,1.,.7,2.,0.,.12,.55);g=np.random.default_rng(8);ln=cv.GaussianBlur(g.standard_normal((1,1500)).astype('f'),(0,0),1.2)[0];ln/=ln.std();ln[-1]=ln[0];a=np.interp((np.arctan2(p.z,p.x)+np.pi)*1499/(2*np.pi),np.arange(1500),ln);c=c*(1+.025*a)[...,None];r=r+.02*a
 k=step(np.abs(p.y-1010-3*np.sin(3*np.arctan2(p.z,p.x))),13,11);k=k*(sat(1.15-.5*sat(cl(p,1.6,9))-.5*p.crest) if w else 1.);c=mix(c,.9*k,(196,164,44));m=m*(1-k);r=r*(1-k)+.55*k
 if w:q=sat(step(np.abs(p.y-1594),700,712)*(.6+.4*cl(p,1.,12)));c=mix(c,.6*q,(96,74,54));m=m*(1-.6*q);r=r+.2*q
 return c,sat(r),sat(m),h,s
castiron=lambda p,w:mach(p,w,(98,84,72),.68,.7,1.2,7.,1.05,.3,.2)
rangepale=lambda p,w:plas(p,w,(188,182,164),.5,.25,3.)
trimblack=lambda p,w:mach(p,w,(36,36,37),.40,0.,.7,2.,.14,.3,.25,chip=.4)
sealblack=lambda p,w:rub_(p,w,(27,27,28),.15)
yellow=lambda p,w:cable(p,w,(204,160,34),.22)
exec(compile((Path.cwd().parents[1]/'partfin.py').read_text(encoding='utf8'),'partfin','exec')) # own finishes, part by part
