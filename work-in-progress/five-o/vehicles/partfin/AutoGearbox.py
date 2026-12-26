# Own finishes of the gearbox and drive shaft, part by part, each from its own photo (single/gear_*, driveshaft*, joint_*, converter_real).
_case,_pan,_glabel,_conv,_shaft=castalu,pansteel,label,convertersteel,brushedalu
def sandcast(p,w,tone,oily=.6,skin=3.2,**k):
 "Open-grained sand casting, chalky where dry; oil sits in the grain and in every corner."
 k={**dict(dust=.5,rub=.35,grime=(58,46,34),pale=(206,206,200),streaks=.4),**k};c,r,m,h,s=die(p,w,tone,.56,skin,1.5,oil=oily,**k)
 if w:q=sat(oily*(.55*sat(cl(p,.45,61))+.35*sat(cl(p,1.7,62))));c=mix(c,.55*q,(96,82,62));r=r-.10*q
 return c,sat(r),m,h,s
def silver(p,w,tone,shared,wet=.5,tide=None):
 "The gearbox casting as the photos show it: dull bare aluminium that still shines under a thin brown film; the film is thicker below the tide line and in corners, and never covers the metal like paint."
 c,r,m,h,s=die(p,w,tone,.50,1.5,1.2,oil=.55*wet+.2,dust=.25,rub=.45,grime=(74,62,48),pale=(206,207,204),streaks=.3);h=sat(h+.45*(shared[3]-.5));s=.35*shared[4]
 if w:
  low=step(p.z+9*cl(p,.35,71),*(tide or (-20,-130)));k=sat(wet*(.62*low+.25*sat(cl(p,.5,72))*low+.35*sat(.85-p.ao)));c=c*(1-.62*k[...,None]*(1-np.array([150,124,92],'f')/255));m=m*(1-.16*k);r=r-.05*k
 return c,sat(r),sat(m),h,s
# bell - gear_mouth: chalky grey casting, inside wetter and browner below; the tide line of the shared casting stays
@of('gearbox case','boltzinc')
def _(p,w):return ground(p,w,(148,142,126),.42,oil=.6,dust=.45,rub=.5,streaks=0)
# inspection plug - gear_plug_under: grey-black rubber, greenish with age, in a pale smooth boss
@of('inspection plug','rubber')
def _(p,w):return nylon(p,w,(40,41,40),.70,oil=.35,dust=.25,rub=.1,pale=(84,85,80))
# converter - converter_real: bare drawn steel, bluish where it is bright, dry brown film toward the hub and at the welds
@of('torque converter','convertersteel')
def _(p,w):
 R=np.hypot(p.x,p.z);c,r,m,h,s=die(p,0,(186,185,183),.34,.3,.4);c,r,m,h=turnedoff(p,c,r,m,h,step(np.abs(p.N[...,1]),.5,.8),R,(188,188,187),.27,seed=11,turn=np.arctan2(p.z,p.x))
 if w:c,r,m,h=aged(p,c,r,m,h,oil=.35,dust=.15,rub=.3,grime=(78,56,42),streaks=.1);k=sat(.55*step(R,100,60)+.18*sat(cl(p,.6,9))+.3*p.crease);c=mix(c,.45*k,(124,92,70));r=r+.10*k;m=m*(1-.12*k)
 return c,sat(r),sat(m),h,s
@of('torque converter','plugsteel')
def _(p,w):return ground(p,w,(120,104,90),.44,oil=.5,dust=.2,rub=.5,grime=(74,50,36),streaks=0)
# case - gear_left, gear_right: the same sand casting, pale and chalky high up, soaked brown below the tide line
@of('gearbox case','castalu')
def _(p,w):return silver(p,w,(180,181,177),_case(p,w),.8)
# taps - gearbox_right: black oxide plugs, corners rubbed bare
@of('pressure taps','boltzinc')
def _(p,w):return ground(p,w,(40,40,41),.36,oil=.5,dust=.3,rub=.5,streaks=0)
# label - gear_label: printed by the shared recipe, paper greasy and lifting at the corners
@of('case label','label')
def _(p,w):return _glabel(p,w)
@of('case label','castalu')
def _(p,w):return die(p,w,(96,90,80),.5,1.2,1.,oil=.7,dust=.2,rub=.6)
# pan - gear_pan_under: light greenish grey steel, clean dust film, dark rim; the pressed name stays
@of('fluid pan','pansteel')
def _(p,w): # zinc-coated steel sheet: even satin, a thin pale dust film on top, dark specks of road oil
 q=_pan(p,w);c,r,m,h,s=die(p,w,(188,190,186),.44,.5,.6,oil=.35,dust=.3,rub=.4,grime=(70,62,50),streaks=.2);k=sat(p.crest*0+(np.asarray(q[3])<.42)*.4) if w else 0
 return c,sat(r),sat(m),sat(.5+.8*(q[3]-.5)+.4*(h-.5)),q[4]
@of('fluid pan','castalu')
def _(p,w):return sandcast(p,w,(150,146,134),.8)
@of('fluid pan','boltzinc')
def _(p,w):return ground(p,w,(164,162,150),.44,oil=.6,dust=.5,rub=.5,streaks=0)
# rear housing - gear_tail: pale grey, runs of oil from the vent and the seams, machined neck
@of('rear housing','castalu')
def _(p,w):return silver(p,w,(184,184,180),_case(p,w),.55)
@of('rear housing','sealblack')
def _(p,w):return nylon(p,w,(28,27,26),.55,oil=.8,dust=.4)
@of('rear housing','boltzinc')
def _(p,w):return ground(p,w,(150,144,126),.42,oil=.6,dust=.4,rub=.5,streaks=0)
# mount - gear_mount: plate black-grey with undercoat and road film, rubber gone grey
@of('gearbox mount','trimblack')
def _(p,w):return enamel(p,w,(78,76,70),.62,1.4,(120,98,74),.30,oil=.4,dust=.6,streaks=.2)
@of('gearbox mount','rubber')
def _(p,w):return nylon(p,w,(38,37,36),.74,oil=.4,dust=.7,rub=.1)
@of('gearbox mount','castalu')
def _(p,w):return sandcast(p,w,(160,157,146),.7)
@of('gearbox mount','boltzinc')
def _(p,w):return ground(p,w,(140,132,112),.46,oil=.6,dust=.5,rub=.5,streaks=0)
# speed sensor - gear_speed_sensor: soft black resin, clamp in clear yellow zinc
@of('speed sensor','plasticdark')
def _(p,w):return nylon(p,w,(38,37,37),.44,oil=.4,dust=.45)
@of('speed sensor','bracketgold')
def _(p,w):return ground(p,w,(206,190,112),.34,oil=.35,dust=.25,rub=.35,grime=(84,66,30),streaks=0)
@of('speed sensor','castalu')
def _(p,w):return sandcast(p,w,(168,164,152),.7)
@of('speed sensor','boltzinc')
def _(p,w):return ground(p,w,(160,154,136),.40,oil=.5,dust=.35,rub=.5,streaks=0)
# output sensor - gear_out_sensor: black resin wet with oil, almost no grain left
@of('output shaft sensor','plasticdark')
def _(p,w):return nylon(p,w,(26,26,25),.30,oil=.7,dust=.25)
@of('output shaft sensor','castalu')
def _(p,w):return sandcast(p,w,(150,148,136),.8)
@of('output shaft sensor','boltzinc')
def _(p,w):return ground(p,w,(178,174,160),.36,oil=.45,dust=.3,rub=.5,streaks=0)
# position sensor - range_sensor: jet black gloss resin, rivets and square bushes bare metal, the ring pale green nylon
@of('gear position sensor','plasticdark')
def _(p,w):return nylon(p,w,(14,14,15),.18,oil=.12,dust=.28,rub=.1)
@of('gear position sensor','rangepale')
def _(p,w):
 if not p.t['part'].startswith('rangering'):return ground(p,w,(204,204,202),.30,oil=.3,dust=.2,rub=.4,streaks=0)
 return nylon(p,w,(190,206,142),.40,oil=.35,dust=.2,rub=0,grime=(96,92,54))
@of('gear position sensor','castalu')
def _(p,w):return sandcast(p,w,(150,148,138),.8)
@of('gear position sensor','plugsteel','boltzinc')
def _(p,w):return ground(p,w,(162,160,152),.36,oil=.5,dust=.3,rub=.5,streaks=0)
# lever - gear_lever: pressed steel in black, glossy, chipped at the eye, pin bright
@of('gear lever arm','trimblack')
def _(p,w):return enamel(p,w,(24,25,26),.28,.5,(122,112,98),.45,oil=.35,dust=.35)
@of('gear lever arm','boltzinc')
def _(p,w):return ground(p,w,(156,158,146),.36,oil=.45,dust=.25,rub=.5,streaks=.2)
# cable end - gear_cable_under: black rubber bellows grey with road dust, zinc eye
@of('shift cable end','cableblack')
def _(p,w):return nylon(p,w,(48,47,46),.66,oil=.2,dust=.75,rub=.25,pale=(92,90,87))
@of('shift cable end','plasticdark')
def _(p,w):return nylon(p,w,(42,42,42),.56,oil=.25,dust=.7)
@of('shift cable end','plugsteel')
def _(p,w):return ground(p,w,(166,162,148),.40,oil=.4,dust=.4,rub=.4,streaks=0)
# cable bracket - gear_cable_bracket: thick black paint, oily, bare bright steel where it was knocked
@of('shift cable bracket','bracketblack')
def _(p,w):return enamel(p,w,(30,30,28),.36,.8,(146,138,122),.42,oil=.55,dust=.3,streaks=.2)
@of('shift cable bracket','castalu')
def _(p,w):return sandcast(p,w,(120,110,90),.95,grime=(42,32,20))
@of('shift cable bracket','boltzinc')
def _(p,w):return enamel(p,w,(44,43,40),.40,.4,(140,132,118),.6,oil=.6,dust=.3)
# cooler lines - gear_cooler_fittings: steel tube olive-brown with oil, fittings worn bright on the corners
@of('cooler lines','plugsteel')
def _(p,w):return enamel(p,w,(22,22,21),.34,.4,(120,112,96),.30,oil=.5,dust=.2,streaks=.1) # the line itself is coated black
@of('cooler lines','boltzinc')
def _(p,w):return ground(p,w,(140,130,98),.34,oil=.8,dust=.15,rub=.7,grime=(56,44,24),pale=(196,188,166),streaks=0)
@of('cooler lines','castalu')
def _(p,w):return sandcast(p,w,(120,108,84),1.,grime=(44,32,18))
# socket - gear_socket: jet black plug, wet; casting round it brown
@of('wiring socket and loom','plasticdark')
def _(p,w):return nylon(p,w,(15,15,15),.24,oil=.5,dust=.15)
@of('wiring socket and loom','loom')
def _(p,w):return retone(p,loom(p,w),(36,35,34))
@of('wiring socket and loom','castalu')
def _(p,w):return sandcast(p,w,(110,98,76),1.,grime=(42,31,18))
# dipstick - gear_dipstick: tube in black gloss paint, cap and ring lemon yellow
@of('fluid dipstick and filler tube','trimblack')
def _(p,w):return enamel(p,w,(25,25,26),.27,.4,(120,112,100),.34,oil=.3,dust=.4)
@of('fluid dipstick and filler tube','yellow')
def _(p,w):return nylon(p,w,(222,192,64),.40,oil=.35,dust=.2,rub=0,grime=(96,72,28))
@of('fluid dipstick and filler tube','castalu')
def _(p,w):return sandcast(p,w,(156,152,140),.7)
# shaft - driveshaft photos of the car: drawn aluminium, road film, the painted stripe of the shared recipe
@of('drive shaft','brushedalu')
def _(p,w):return retone(p,_shaft(p,w),(164,164,160))
@of('drive shaft','plugsteel')
def _(p,w):return ground(p,w,(150,146,138),.42,oil=.3,dust=.4,rub=.5)
# slip joint - driveshaft_yoke: ground sleeve bright and slightly pink, forks forged and dark grey
@of('slip joint','plugsteel')
def _(p,w):return ground(p,w,(204,194,184),.22,.7,oil=.4,dust=.15,rub=.2,grime=(84,64,48),streaks=0)
@of('slip joint','castiron')
def _(p,w):return oldiron_(p,w,(72,70,70),.42)
def oldiron_(p,w,tone,rust,**k):
 c,r,m,h,s=die(p,0,tone,.6,2.6,1.4,.5);n_=noise(p,.7,6)
 if w:q=sat(rust*(.55+.35*cl(p,.35,81)+.28*cl(p,1.5,22)+.5*p.crease)+.05*n_);c=mix(c,.8*q,(112,74,54));r=r+.25*q;m=m*(1-.85*q);h=h+.010*q*n_;c,r,m,h=aged(p,c,r,m,h,**{**dict(oil=.4,dust=.4,rub=.4),**k})
 return c,sat(r),sat(m),sat(h),s
# joints - joint_cross: forged steel, warm grey, ground pins
@of('shaft joints','castiron')
def _(p,w):return ground(p,w,(140,134,126),.36,.8,oil=.55,dust=.3,rub=.5,grime=(66,46,32),streaks=0)
@of('shaft joints','rubber')
def _(p,w):return nylon(p,w,(30,29,29),.62,oil=.6,dust=.5)
# caps - joint_caps: ground cups, satin bright
def _capfin(p,w):
 "Drawn steel cup: smooth, blue-grey to straw where it was hardened, brown in the seam."
 c,r,m,h,s=ground(p,w,(166,165,164),.30,.35,oil=.5,dust=.2,rub=.4,grime=(78,56,40),streaks=0);a=cl(p,2.2,51);b=noise(p,1.4,52);c=c*(1+a[...,None]*np.array([.07,.045,.0],'f')+.035*b[...,None]);return c,sat(r+.02*b),m,h,s
@of('bearing caps of the joints','plugsteel')
def _(p,w):return _capfin(p,w)
# flange - shaft_flange: bare forging rusted right through to a red-brown crust, worn metal on the lip
@of('shaft flange','castiron')
def _(p,w):
 c,r,m,h,s=oldiron_(p,w,(98,84,76),.8,oil=.3,dust=.2,rub=.25,pale=(150,132,118));h=h+.008*noise(p,1.3,41)+.006*noise(p,3.,42)
 if w:k=sat(.55+.4*cl(p,1.2,33));c=mix(c,.45*k,(108,76,60));c=mix(c,.5*sat(noise(p,1.6,43)-.6),(58,40,32));r=sat(r+.1*k);m=m*(1-.6*k)
 return c,r,m,h,s
@of('shaft flange','boltzinc')
def _(p,w):return oldiron_(p,w,(120,104,90),.7,oil=.3,dust=.3,rub=.6)
