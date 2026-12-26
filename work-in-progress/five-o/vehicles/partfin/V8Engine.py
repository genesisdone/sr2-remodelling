# Own finishes of the long engine, part by part, each from its own photo (single/...).
def oldiron(p,w,tone,rust=.6,skin=2.6,stain=(120,70,42),**k):
 "Bare iron casting after years under a hood: grainy skin, brown rust lying in clouds and corners, dark oil below."
 c,r,m,h,s=die(p,0,tone,.6,skin,1.4,.5);a=cl(p,.35,81);b=cl(p,1.5,22);n_=noise(p,.7,6)
 if w:
  q=sat(rust*(.55+.35*a+.28*b+.5*p.crease)+.05*n_);c=mix(c,.8*q,stain);r=r+.25*q;m=m*(1-.85*q);h=h+.010*q*n_;k_=sat(q*(.5*sat(cl(p,2.6,7)-.2)));c=mix(c,k_,(168,104,58));c,r,m,h=aged(p,c,r,m,h,**k)
 return c,sat(r),sat(m),sat(h),s
_blackcomp,_cap,_resin,_label,_filter,_flex=blackcomp,capblack,coilresin,coillabel,globals()['filter'],flexplate
# block - engineblock: iron casting brown with rust, black oil film at the lower edge, bright pressed-in core plugs
@of('engine block','blockiron')
def _(p,w):return oldiron(p,w,(122,102,88),.72,2.2,(112,72,48),oil=.75,dust=.4,rub=.25,grime=(34,28,23),streaks=.45)
@of('engine block','plugsteel')
def _(p,w):return ground(p,w,(196,194,188),.40,oil=.25,dust=.2,rub=.3,grime=(88,58,36),streaks=.2)
@of('engine block','boltzinc')
def _(p,w):return ground(p,w,(120,108,94),.5,oil=.8,dust=.4,rub=.4,grime=(70,46,30),streaks=.2)
# heads - engine_heads: pale sand-cast aluminium, a clean open grain, brown runs below every manifold stud
@of('cylinder heads','headalu')
def _(p,w):
 # head_right: rows of cast points along the top edge, upright ribs, raised maker's mark, a step where the front wall begins, brown runs below the studs
 c,r,m,h,s=die(p,0,(196,193,184),.48,2.,1.3);b,z=bankpos(p);y=p.y;sd=1 if '0' in p.t['part'] else -1;out=step(b,86.4,87.4)
 k=out*step(z,316.6,317.4)*(1-step(z,325.6,326.4))*step(np.abs(((y+478)%154)-77),68,67);h=h+.10*k*np.maximum(0,np.cos((y+z)*1.6)*np.cos((y-z)*1.6))
 for a in(-452,-318,-232,-148,-36):k=out*step(np.abs(y-a),2.6,1.6);h=h+.22*k;c=mix(c,.35*out*step(np.abs(np.abs(y-a)-3.4),1.2,.2),(120,112,100))
 k=out*step(y,-466,-467);h=h-.2*k
 t=0*z if not p.key.endswith('/w') else onplane(p,words([('ULTOR',22,5,6.5),('U5W-6049',22,13.4,5.)],44,18,16),44,18,sd*(y+190),z-306)*out;h=h+.16*t;c=mix(c,.25*t,(214,212,206))
 if w:
  c,r,m,h=aged(p,c,r,m,h,oil=.4,dust=.35,rub=.4,grime=(74,60,44),pale=(212,210,202),streaks=.35);g=0.
  for a in(-418,-385,-318,-278,-218,-191,-118,-93):g=np.maximum(g,step(np.abs(y-a+2.*cl(p,.9,4)),7.,1.5)*step(z,312,300))
  k=sat(out*g*(.45+.4*cl(p,1.1,6)));c=mix(c,.7*k,(118,78,48));r=r+.25*k;m=m*(1-.6*k)
 return c,sat(r),sat(m),sat(h),s
@of('cylinder heads','plugsteel')
def _(p,w):return ground(p,w,(186,184,176),.32,oil=.5,dust=.25,rub=.3,grime=(88,62,40),streaks=.2)
# cam covers - camcover_top: black mineral-filled nylon, satin, soft grey sheen on the long face; grooves and label as the shared cover draws them
@of('cam covers','blackcomp')
def _(p,w):return retone(p,_blackcomp(p,w),(27,28,30),-.06)
@of('cam covers','boltzinc')
def _(p,w):return ground(p,w,(166,162,146),.38,oil=.4,dust=.4,rub=.5,streaks=0)
# oil cap - oil_filler_cap0: blue-black polished resin, print mustard yellow
@of('oil filler neck and cap','capblack')
def _(p,w):return retone(p,_cap(p,w),(20,21,23),-.24)
@of('oil filler neck and cap','blackcomp')
def _(p,w):return nylon(p,w,(33,35,39),.40,oil=.5,dust=.5)
# breather - breather: same resin as the cover, shinier on the round arm, dirt in the fields between the ribs
@of('crankcase breather','blackcomp')
def _(p,w):return nylon(p,w,(31,33,36),.32,oil=.4,dust=.4,rub=.2,pale=(80,82,86))
@of('crankcase breather','rubber')
def _(p,w):return nylon(p,w,(26,26,27),.62,oil=.4,dust=.5)
# coils - coil_on: resin fill cream and dull, faint print; black glossy can
@of('ignition coils','coilresin')
def _(p,w):return retone(p,_resin(p,w),(196,190,164),.02)
@of('ignition coils','coillabel')
def _(p,w):return retone(p,_label(p,w),(34,34,36),-.04)
@of('ignition coils','plastic')
def _(p,w):return nylon(p,w,(23,24,26),.20,oil=.1,dust=.08,rub=.08)
@of('ignition coils','rubber')
def _(p,w):return nylon(p,w,(30,29,29),.62,oil=.3,dust=.55)
@of('ignition coils','boltzinc')
def _(p,w):return ground(p,w,(172,162,132),.36,oil=.4,dust=.35,rub=.5,grime=(74,52,30),streaks=0)
# timing cover - enginefront: broad pressure casting, even grey, a film of belt dust, oil weeping from the seams
@of('timing cover','castalu')
def _(p,w):return die(p,w,(150,147,140),.50,1.4,1.2,oil=.8,dust=.6,rub=.35,grime=(52,42,31),streaks=.55)
@of('timing cover','boltzinc')
def _(p,w):return ground(p,w,(150,142,122),.42,oil=.6,dust=.45,rub=.5,streaks=0)
@of('timing cover','rubber')
def _(p,w):return nylon(p,w,(40,30,26),.55,oil=.6,dust=.3)
# crank sensor - crank_sensor0: dull black resin, warm in the light, steel bush
@of('crankshaft position sensor','plastic')
def _(p,w):return nylon(p,w,(25,25,25),.52,oil=.3,dust=.35)
@of('crankshaft position sensor','plasticgrey')
def _(p,w):return nylon(p,w,(50,49,48),.5,oil=.5,dust=.6)
@of('crankshaft position sensor','boltzinc')
def _(p,w):return ground(p,w,(170,164,150),.38,oil=.5,dust=.3,rub=.5,streaks=0)
# cam sensor - cam_sensor0: lighter, charcoal resin with a satin skin
@of('crankshaft position sensor','loom')
def _(p,w):return nylon(p,w,(40,40,41),.55,oil=.4,dust=.4)
@of('camshaft position sensor','loom')
def _(p,w):return nylon(p,w,(42,42,43),.55,oil=.35,dust=.45)
@of('camshaft position sensor','plastic')
def _(p,w):return nylon(p,w,(36,36,36),.44,oil=.3,dust=.35)
@of('camshaft position sensor','plasticgrey')
def _(p,w):return nylon(p,w,(60,58,57),.5,oil=.4,dust=.6)
@of('camshaft position sensor','boltzinc')
def _(p,w):return ground(p,w,(178,178,172),.34,oil=.4,dust=.3,rub=.5,streaks=0)
# oil pan - oil_pan0: pressed steel in smooth gloss black; engineblock shows what the road does to it: chalky grey scour in the middle
@of('oil pan','panblack')
def _(p,w):
 c,r,m,h,s=enamel(p,w,(22,22,23),.18,.9,(118,114,108),.24,oil=.3,dust=.3,streaks=.1)
 if w:k=sat(.8*sat(cl(p,.28,55)-.5)+.12*cl(p,1.8,8))*step(np.abs(p.N[...,0])+sat(-p.N[...,2]),.5,.9)*.4;c=mix(c,k,(92,93,94));r=r+.3*k # road grit has dulled it below, engineblock
 return c,sat(r),m,h,s
@of('oil pan','boltzinc')
def _(p,w):return ground(p,w,(140,130,110),.46,oil=.8,dust=.4,rub=.4,streaks=0)
# drain plug - oil_drain_plug0: phosphated black steel, matt, with its molded seal
@of('oil drain plug','boltzinc')
def _(p,w):
 c,r,m,h,s=ground(p,w,(62,63,67),.55,oil=.4,dust=.25,rub=.35,pale=(128,127,124),streaks=0);b=noise(p,.7,4);return c*(1+.08*b)[...,None],sat(r+.05+.03*b),m*.12,h+.014*b,s
@of('oil drain plug','rubber')
def _(p,w):return nylon(p,w,(27,27,29),.6,oil=.6,dust=.3)
# dipstick - engineside: tube bare steel dulled and brown-spotted, handle yellow and greasy
@of('dipstick with its tube','plugsteel','galv')
def _(p,w):
 c,r,m,h,s=ground(p,w,(126,124,118),.46,oil=.5,dust=.4,rub=.4,grime=(84,56,36),streaks=.3);return c,r,m,h,s
@of('dipstick with its tube','capyellow')
def _(p,w):return nylon(p,w,(204,184,70),.36,oil=.4,dust=.12,rub=.05,pale=(214,196,120),grime=(74,54,22))
# exhaust manifolds - exhaust_manifold0: iron burnt to dark plum-brown, orange rust at the flange, ash-grey where it was hottest
@of('exhaust manifolds','ironrust')
def _(p,w):
 c,r,m,h,s=die(p,0,(92,70,62),.74,3.4,1.6,.25);n_=noise(p,.7,6)
 if w:
  q=sat(.30+.45*cl(p,.5,8)+.8*p.crease+.05*n_);c=mix(c,.55*q,(160,92,46));q=sat(.9*sat(cl(p,.45,12)-.25)+.3*p.crest);c=mix(c,.45*q,(146,112,100));q=sat(cl(p,1.8,19)-.5);c=mix(c,.4*q,(56,44,42));h=h+.008*n_*q
 return c,sat(r+.05*n_*.3),m,sat(h),s
@of('exhaust manifolds','boltrust')
def _(p,w):return oldiron(p,w,(96,74,62),.85,2.,(138,80,44),oil=.2,dust=.2,rub=.3)
# mounts - engine_mount0: pressed steel in grey-green primer paint, dull and even; road dirt on the ledges
@of('engine mounts','frame')
def _(p,w):return enamel(p,w,(88,95,92),.46,.5,(122,92,66),.42,oil=.5,dust=.45,streaks=.3)
@of('engine mounts','castiron')
def _(p,w):return oldiron(p,w,(104,96,88),.55,2.4,(120,76,48),oil=.6,dust=.4,rub=.3)
@of('engine mounts','rubber')
def _(p,w):return nylon(p,w,(30,29,28),.7,oil=.5,dust=.6)
@of('engine mounts','boltzinc')
def _(p,w):return ground(p,w,(146,136,114),.44,oil=.6,dust=.4,rub=.4,streaks=0)
# damper - crank_pulley0: black coated iron, dull; hub ring bare machined steel; the grooves as the shared pulley has them
@of('crankshaft damper','pulley')
def _(p,w):
 g=pulley(p,w);c,r,m,h,s=enamel(p,w,(31,29,29),.48,.6,(118,92,70),.36,oil=.4,dust=.5)
 if w:k=sat(.55*sat(cl(p,.7,9))+.5*p.crease)*.7;c=mix(c,k,(112,68,44));r=r+.2*k
 return c,sat(np.maximum(r,.6*g[1])),m,g[3],g[4]
@of('crankshaft damper','plugsteel')
def _(p,w):return ground(p,w,(184,178,168),.26,oil=.4,dust=.2,rub=.3,grime=(88,60,38),streaks=0)
@of('crankshaft damper','boltzinc')
def _(p,w):return ground(p,w,(120,112,98),.44,oil=.6,dust=.4,rub=.5,streaks=0)
# flexplate - flywheel0: brown-black pressed steel; tabs and slots as the shared plate draws them
@of('flexplate','flexplate')
def _(p,w):
 c,r,m,h,s=retone(p,_flex(p,w),(66,62,59),-.08);z=np.median(c[p.on.astype(bool)],0) if p.on.any() else 60.;k=np.abs(c-z).max(2)<34;c=np.where(k[...,None],z+(c-z)*.45,c);return c,r,m,.5+(h-.5)*np.where(np.abs(h-.5)<.08,.35,1.),s
@of('flexplate','boltzinc')
def _(p,w):return ground(p,w,(120,114,104),.42,oil=.5,dust=.3,rub=.5,streaks=0)
# oil filter - oil_filter_on: white enamel gone ivory, chips of rust at the bottom rim, print as the shared can has it
@of('oil filter with its adapter','filter')
def _(p,w):
 c,r,m,h,s=retone(p,_filter(p,w),(204,203,194),.02)
 if w:k=step(spots(p,14,1.2,.07)*sat(.5+.6*cl(p,.5,3))+.30*p.crest,.55,.8);c=mix(c,.7*k,(128,86,54));k2=sat(.35*cl(p,.45,8)-.12);c=mix(c,.35*k2,(166,140,104));r=r+.3*k
 return c,sat(r),m,h,s
@of('oil filter with its adapter','galv')
def _(p,w):return ground(p,w,(172,172,164),.32,oil=.5,dust=.3,rub=.4,streaks=0)
@of('oil filter with its adapter','castalu')
def _(p,w):return die(p,w,(156,153,146),.48,1.8,1.2,oil=.85,dust=.4,rub=.3,grime=(46,36,26),streaks=.5)
# oil pressure switch - oil_pressure_switch0: milky nylon body in a bright zinc hexagon
@of('oil pressure switch','plasticwhite')
def _(p,w):return nylon(p,w,(204,198,146),.38,oil=.3,dust=.2,rub=0,grime=(130,106,60))
@of('oil pressure switch','galv')
def _(p,w):return ground(p,w,(186,190,194),.28,oil=.35,dust=.2,rub=.3,streaks=0)
# starter - full_starter, full_starter2007: drum in dull zinc plate, cloudy, brown specks bitten in; cast nose grey and dusty; bright bearing cup; maker's paper label lying along the drum
@of('starter motor','galv')
def _(p,w):
 c,r,m,h,s=ground(p,w,(178,180,170),.32,.8,oil=.4,dust=.3,rub=.3,grime=(84,64,42),streaks=.4);a=cl(p,.9,5);c=c*(1+a[...,None]*np.array([.03,.015,-.03],'f'))
 if w:k=sat(1.3*cl(p,.6,8)+.4*cl(p,2.2,9)-.55)*step(spots(p,21,1.4,.25),.4,.7);c=mix(c,.6*k,(92,70,48));r=r+.3*k;m=m*(1-.6*k)
 W,H=p.t['w'],p.t['h']
 if p.t['part']=='starter' and min(W,H)>50:
  x,y=(H/2-p.v,p.u-W*.5) if W>H else (p.u-W/2,p.v-H*.5);b=step(np.maximum(np.abs(x+6)-27,np.abs(y)-8.6),.3,0);t=onplane(p,words([('ULTOR',27,3.4,3.6),('U1T-11000-AA',20,8.,3.4),('EE83A 12V',16,12.,2.8),('2006062002',17,15.6,2.4)],54,17,24),54,17,x+6,y);q=((np.floor((x-14)/1.1)*7+np.floor(y/1.1)*13+np.floor((x-14)/1.1)*np.floor(y/1.1)*5)%3<1.4)*(np.abs(x-14)<4.6)*(np.abs(y)<4.6)
  c=mix(c,b,(206,186,166));c=mix(c,b*sat(t+q),(44,38,36));r=r*(1-b)+.55*b;m=m*(1-b);h=h+.05*b
  if w:k=b*sat(.5*cl(p,.7,31));c=mix(c,.4*k,(128,102,78))
 return c,sat(r),m,h,s
@of('starter motor','castalu')
def _(p,w):return die(p,w,(160,156,148),.46,1.6,1.,oil=.55,dust=.5,rub=.4,pale=(196,194,188),grime=(84,68,50),streaks=.35)
@of('starter motor','brightsteel')
def _(p,w):return ground(p,w,(196,200,204),.20,oil=.2,dust=.15,rub=.2,streaks=0)
@of('starter motor','boltzinc')
def _(p,w):return ground(p,w,(170,178,186),.32,oil=.4,dust=.3,rub=.5,streaks=0)
@of('starter motor','plasticdark','rubber')
def _(p,w):return nylon(p,w,(46,47,49),.55,oil=.35,dust=.5)
@of('starter motor','cablered')
def _(p,w):return nylon(p,w,(116,54,40),.46,oil=.4,dust=.4)
@of('starter motor','cableyellow')
def _(p,w):return nylon(p,w,(204,192,84),.42,oil=.35,dust=.3)
@of('starter motor','loom')
def _(p,w):return retone(p,loom(p,w),(50,50,52),.04)
# solenoid - full_solenoid: zinc-plated can, broad soft light over it, a few brown specks; black stepped resin cap; dark red soft rubber boot; dull tinned braid
@of('starter solenoid','galv')
def _(p,w):
 c,r,m,h,s=ground(p,w,(184,184,170),.31,.7,oil=.3,dust=.25,rub=.3,grime=(90,74,52),streaks=.3);a=cl(p,1.1,5);c=c*(1+a[...,None]*np.array([.025,.015,-.03],'f'))
 if w:k=step(spots(p,17,1.1,.06),.5,.8);c=mix(c,.5*k,(104,84,60));r=r+.2*k;m=m*(1-.4*k)
 return c,sat(r),m,h,s
@of('starter solenoid','plastic','plasticdark')
def _(p,w):return nylon(p,w,(34,36,42),.36,oil=.3,dust=.35)
@of('starter solenoid','rubberred')
def _(p,w):return nylon(p,w,(116,24,32),.40,oil=.3,dust=.3,pale=(170,70,76))
@of('starter solenoid','braid')
def _(p,w):
 c,r,m,h,s=ground(p,w,(160,158,146),.42,oil=.5,dust=.3,rub=.3,streaks=0);k=.5+.5*np.cos((p.u+p.v)*2.4)*np.cos((p.u-p.v)*2.4);return c*(.7+.4*k)[...,None],r,m,sat(h+.12*k),s
