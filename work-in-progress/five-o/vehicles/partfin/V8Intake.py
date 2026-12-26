# Own finishes of the intake, part by part, each from its own photo (single/...). The shared recipes stay in enginepaint.py.
# intake manifold - intake_runners: satin black nylon, a soft grey sheen along the top of each pipe
@of('intake manifold','plasticmatt')
def _(p,w):return nylon(p,w,(31,32,34),.33,oil=.2,dust=.45,streaks=.1)
@of('intake manifold','sealred')
def _(p,w):
 solid(p);b=noise(p,.6,2);c=full(p,(152,62,48))*(1+.04*b)[...,None];r=.46+.03*b;m=np.zeros(p.shape,'f');h=.5+.001*b;s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,oil=.4,dust=.25,rub=0)
 return c,sat(r),m,h,s
@of('intake manifold','boltyellow')
def _(p,w):return ground(p,w,(178,166,124),.36,oil=.35,dust=.45,rub=.5,streaks=0)
@of('intake manifold','castalu')
def _(p,w):return die(p,w,(168,169,167),.44,1.,1.,oil=.6,dust=.5,rub=.4)
# water crossover - intake_crossover: pale bare die casting, almost white in the light, machined rings at the thermostat
@of('water crossover','castalu')
def _(p,w):return die(p,w,(198,200,200),.38,.45,.5,oil=.35,dust=.35,rub=.5,pale=(214,215,213),streaks=.25)
@of('water crossover','boltzinc')
def _(p,w):return ground(p,w,(168,166,154),.38,oil=.4,dust=.35,rub=.5,streaks=0)
# coolant sensor: brass hexagon, grey plug, in the crossover's own casting
@of('coolant temperature sensor','castalu')
def _(p,w):return die(p,w,(192,194,194),.42,1.,.7,oil=.5,dust=.4,rub=.4)
@of('coolant temperature sensor','brass')
def _(p,w):return ground(p,w,(186,150,82),.32,oil=.45,dust=.3,rub=.5,grime=(66,48,24),streaks=0)
@of('coolant temperature sensor','plasticgrey')
def _(p,w):return nylon(p,w,(84,85,86),.5,oil=.4,dust=.5)
# thermostat neck - thermostat_housing: cast iron dipped black, glossy and lumpy; the pipe yellow-zinc plated, dull towards the hose
@of('thermostat housing and neck','blackcast')
def _(p,w):
 c,r,m,h,s=enamel(p,w,(15,15,16),.20,.8,(112,104,94),.36,oil=.2,dust=.4,streaks=.15);a=noise(p,1.5,4);return c,sat(r+.03*a),m,sat(h+.003*a),s
@of('thermostat housing and neck','pipemouth')
def _(p,w):
 q=pipemouth(p,w);c,r,m,h,s=ground(p,w,(176,158,104),.30,oil=.4,dust=.3,rub=.5,streaks=.2);k=sat(.5+.5*cl(p,.8,6));c=mix(c,.4*k,(176,176,170));d=(q[0].mean(2)<14)
 c[d]=q[0][d];r[d]=q[1][d];m[d]=q[2][d];h=np.where(d,q[3],h);return c,r,m,h,s
@of('thermostat housing and neck','boltzinc')
def _(p,w):return ground(p,w,(166,162,146),.38,oil=.4,dust=.3,rub=.5,streaks=0)
def printed(p,rows,W,H,a,b,k=14):
 "Print laid over the part: rows as for words(), a and b = place of every texel on it in mm, from the left and from the top."
 t=np.asarray(words(rows,W,H,k),'f');t=t/max(1.,t.max());return cv.remap(t,np.asarray(a*k,'f'),np.asarray(b*k,'f'),cv.INTER_LINEAR,borderValue=0.)
def bars_(a,b,w,h,seed):
 "Bar code w mm wide, h high, from its upper left corner."
 g=np.random.default_rng(seed).random(400)>.5;i=np.clip((a/.34).astype(int),0,399);return (g[i]&(a>0)&(a<w)&(b>0)&(b<h)).astype('f')
def oval_(a,b,w,h,t):
 "Line of an oval, w wide and h high."
 q=np.hypot(a/(w/2),b/(h/2));return sat(1-np.abs(q-1)*(h/2)/t)
def paper(p,w,num,date,seed,a,b,W,H):
 "White paper label with its number, a date and a bar code, as on the head and the throttle (plenum_4611.png, plenum_4647.png)."
 solid(p);k=np.maximum(printed(p,[(num,W*.24,H*.30,H*.30),(date,W*.22,H*.74,H*.20),('*C12*',W*.62,H*.80,H*.20)],W,H,a,b),bars_(a-W*.48,b-H*.12,W*.44,H*.42,seed));f=cl(p,1.2,7)
 c=full(p,(214,210,198))*(1+.02*f)[...,None];c=mix(c,.92*k,(24,24,26));r=.46+.02*f+.06*k;m=np.zeros(p.shape,'f');h=.5+0*r;s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,oil=.35,dust=.35,rub=.1,pale=(196,190,176))
 return c,sat(r),m,h,s
# cast intake head - intake_head: light sand casting, fine open grain, warm grey; plated bolts and one brass-colored stud
@of('cast intake head','castalu')
def _(p,w):
 c,r,m,h,s=die(p,w,(184,183,181),.50,2.6,1.,oil=.35,dust=.4,rub=.45,pale=(206,205,202),streaks=.3);y=p.y+209.5;z=p.z-431;on=(y<-15)&(p.N[...,1]<-.25) # raised letters of the mould along the front, places read through the solved camera of plenum_4611.png
 u=np.arctan2(z,-y)*44 # up along the round side
 t=printed(p,[('UBCI',7,3.4,5.6)],14,7,p.x-68.,3.5-(u-3.5));t=np.maximum(t,printed(p,[('CAST',5,2,3.)],10,4,p.x-42.6,2-(u-14.)));a,b=p.x-96,u+.3;t=np.maximum(t,np.maximum(oval_(a,b,11,11,.5),oval_(a,b,4,4,.5)));a,b=p.x-28,u-9;t=np.maximum(t,np.maximum(oval_(a,b,23,9.5,.5),printed(p,[('ULTOR',10,3,4.6)],20,6,a+10,3-b)));t=t*on
 return sat(c*(1+.10*t[...,None])/255)*255,sat(r-.05*t),m,sat(h+.10*t),s
@of('cast intake head','label')
def _(p,w):return paper(p,w,'YW7E-AA','041300  3',3,-181.-p.y,127.2-p.x,51,12)
@of('cast intake head','brightsteel')
def _(p,w):return ground(p,w,(178,174,160),.28,oil=.35,dust=.3,rub=.4,streaks=0)
@of('cast intake head','hose')
def _(p,w):return nylon(p,w,(26,26,27),.62,oil=.25,dust=.55,rub=.1)
@of('cast intake head','boltyellow')
def _(p,w):return ground(p,w,(186,156,86),.34,oil=.4,dust=.3,rub=.5,streaks=0)
# throttle cable bracket - head_in_car, head_in_car_left: pressed steel in black e-coat with a soft gloss, dust along the folds; yellow bolts
@of('throttle cable bracket','bracketblack')
def _(p,w):return enamel(p,w,(19,19,21),.34,.4,(118,116,112),.34,oil=.2,dust=.5,streaks=.1)
@of('throttle cable bracket','boltyellow')
def _(p,w):return ground(p,w,(176,154,92),.36,oil=.45,dust=.4,rub=.5,streaks=0)
# fuel rail guard - crash_bracket_top, crash_bracket_side: thicker pressing in glossier black e-coat, long bolt in dull zinc, black wire hooks
@of('fuel rail guard','bracketblack')
def _(p,w):return enamel(p,w,(17,17,19),.27,.5,(122,120,116),.36,oil=.25,dust=.5,streaks=.1)
@of('fuel rail guard','boltyellow','boltzinc')
def _(p,w):return ground(p,w,(150,142,118),.40,oil=.45,dust=.45,rub=.5,grime=(66,50,32),streaks=0)
@of('fuel rail guard','plastic')
def _(p,w):return nylon(p,w,(22,22,23),.40,oil=.2,dust=.5)
# throttle body - plenum_4611, plenum_4647, plenum_4652: warm grey sand-like casting that sparkles, yellow lever, blue spring, black cam, brass-grey flap
@of('throttle body','throttlealu')
def _(p,w):
 c,r,m,h,s=die(p,w,(160,154,148),.46,2.2,1.,oil=.45,dust=.35,rub=.5,pale=(188,184,176),streaks=.3);y=p.y+209.5;z=p.z-431;u=np.arctan2(y,z)*36.5;a,b=u-(-2.4),p.x-169 # cast oval on top of the mouth, paper label below it
 t=np.maximum(oval_(a,b,30,13,.6),printed(p,[('ULTOR',12,4,6.4)],24,8,12-a,4-(-b)))*((z>20)&(np.hypot(y,z)>33));c=sat(c*(1+.10*t[...,None])/255)*255;r=r-.05*t;h=h+.10*t
 u=np.arctan2(y,-z)*36.5;a,b=u+25,190.5-p.x;k=((a>0)&(a<50)&(b>0)&(b<11.5)&(z<-15)&(np.hypot(y,z)>33)).astype('f');q=paper(p,w,'F8ZU-AE','041300  2',5,a,b,50,11.5);k3=k[...,None]
 return c*(1-k3)+q[0]*k3,sat(r*(1-k)+q[1]*k),sat(m*(1-k)),sat(h),s
@of('throttle body','brassplate')
def _(p,w):return ground(p,w,(150,138,112),.34,oil=.4,dust=.15,rub=.3,grime=(60,46,28),streaks=0)
@of('throttle body','bracketgold','boltyellow')
def _(p,w):return ground(p,w,(178,156,98),.34,oil=.4,dust=.3,rub=.5,grime=(70,50,24),streaks=0)
@of('throttle body','plugsteel')
def _(p,w):return ground(p,w,(150,146,138),.34,oil=.4,dust=.2,rub=.5,streaks=0)
@of('throttle body','plastic')
def _(p,w):return nylon(p,w,(22,22,23),.36,oil=.3,dust=.5)
@of('throttle body','springblue')
def _(p,w):return enamel(p,w,(24,34,72),.36,.2,(110,112,120),.15,oil=.4,dust=.35)
# throttle position sensor - tps: glossy black resin, nearly mirror-like on the plug, two yellow-plated screws
@of('throttle position sensor','plastic')
def _(p,w):return nylon(p,w,(15,15,17),.15,oil=.12,dust=.12,rub=.1)
@of('throttle position sensor','plasticgrey')
def _(p,w):return nylon(p,w,(104,100,94),.5,oil=.3,dust=.5,rub=.1,pale=(140,136,130))
@of('throttle position sensor','boltzinc')
def _(p,w):return ground(p,w,(190,160,92),.32,oil=.4,dust=.25,rub=.5,grime=(70,50,24),streaks=0)
# idle valve - idle_valve: bright drawn can with paint dots, plated bent pipe, warm grey casting, glossy black end
@of('idle control valve','castalu')
def _(p,w):return die(p,w,(172,169,166),.44,1.6,1.,oil=.4,dust=.35,rub=.5,pale=(200,198,194),streaks=.3)
@of('idle control valve','brightsteel')
def _(p,w):
 c,r,m,h,s=ground(p,w,(186,190,194),.20,oil=.3,dust=.25,rub=.3,streaks=.15);return c,r,m,h,s
@of('idle control valve','plastic')
def _(p,w):return nylon(p,w,(17,17,19),.26,oil=.15,dust=.4,rub=.1)
@of('idle control valve','loom')
def _(p,w):return nylon(p,w,(50,49,49),.6,oil=.3,dust=.6)
@of('idle control valve','boltyellow')
def _(p,w):return ground(p,w,(184,156,90),.34,oil=.4,dust=.3,rub=.5,grime=(70,50,24),streaks=0)
# exhaust return valve 5W7Z-9D475-AA - egrvalve_side, _front, _below, _top: zinc plated pressed can with a pale rainbow, satin black sensor and solenoid housings with their printed numbers, dark iron body with bare machined mouth and seat
@of('exhaust gas return valve','zincsheet')
def _(p,w):
 c,r,m,h,s=ground(p,w,(206,208,204),.20,.35,oil=.2,dust=.3,rub=.3,grime=(84,76,60),streaks=0);a=cl(p,1.,5)[...,None];c=c*(1+a*np.array([.025,.01,-.05],'f'));return c,r,m,h,s
@of('exhaust gas return valve','plastic')
def _(p,w):
 "Numbers read from above, plug to the right (egrvalve_top.png): two lines along the solenoid, two glossy fields on the lid; the maker's name is Ultor."
 c,r,m,h,s=nylon(p,w,(24,24,25),.42,oil=.12,dust=.4,rub=.1);x,y=p.x,p.y+209.5;up=p.N[...,2]>.8;name=p.key.split('/')[0]
 if name=='canistercoil':
  t=printed(p,[('5W7E-9Y456-AA',19,3.4,4.4),('1C17A C1080 ULTOR',19,9.2,3.7)],40,13,19-y-0.*x,-55.4-x+1.)*up;d=.75 if w else 1.;c=mix(c,d*t,(150,132,82))
 if name=='canisterlid':
  a,b=-95.7-x,y+20.9;f=((a>2.6)&(a<12.6)|(a>14.6)&(a<28))&(b>8)&(b<30)&up;f=f.astype('f');t=np.maximum(printed(p,[('1B24A',11,5,4.)],22,10,30-b,a-2.6),printed(p,[('10355',11,4.4,3.8),('4196102',11,9.6,3.8)],22,14,30-b,a-14.6))*f;c=mix(c,.6*f,(12,12,13));r=r*(1-f)+.2*f;c=mix(c,.8*t,(176,152,92))
 return c,sat(r),m,h,s
@of('exhaust gas return valve','rubber')
def _(p,w):
 solid(p);a=noise(p,.7,3);f=cl(p,.8,17);c=full(p,(30,28,28))*(1+.05*a+.06*f)[...,None];r=.40+.04*a;m=np.zeros(p.shape,'f');h=.5+.004*a;s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,oil=.2,dust=.5,rub=.1,pale=(84,80,76))
 return c,sat(r),m,h,s
@of('exhaust gas return valve','returnsteel')
def _(p,w):return ground(p,w,(186,182,170),.24,oil=.3,dust=.25,rub=.4,grime=(80,62,40),streaks=0)
@of('exhaust gas return valve','castiron')
def _(p,w):
 c,r,m,h,s=die(p,w,(96,93,90),.50,1.8,1.2,.6,oil=.35,dust=.35,rub=.5,grime=(44,34,26),pale=(120,114,106),streaks=.2)
 if w:k=sat(.6*sat(cl(p,.8,9)-.3)+.5*p.crease);c=mix(c,.4*k,(126,82,52));r=r+.12*k;m=m*(1-.5*k)
 return c,sat(r),sat(m),h,s
@of('exhaust gas return valve','boltyellow','boltzinc')
def _(p,w):return ground(p,w,(190,192,190),.30,oil=.4,dust=.3,rub=.5,grime=(70,54,34),streaks=0)
# exhaust return pipe - egr_tube, egr_tube_fitting, egr_tube_nut, plenum_4668: bare bent steel gone straw brown at the valve, black braided glass sleeve, plated collar and nut
@of('exhaust return pipe','returnsteel')
def _(p,w):
 c,r,m,h,s=ground(p,w,(172,166,154),.30,oil=.4,dust=.3,rub=.4,grime=(74,52,32),streaks=0)
 if w:k=sat(.45+.3*cl(p,.9,9));c=mix(c,.4*k,(142,108,68));r=sat(r+.08*k)
 return c,r,m,h,s
@of('exhaust return pipe','braid')
def _(p,w):
 solid(p);a=np.asarray(p.u,'f');b=np.asarray(p.v,'f');g=np.maximum(np.sin((a+b)*2*np.pi/3.2)*(np.sin((a-b)*np.pi/3.2)>0),np.sin((a-b)*2*np.pi/3.2)*(np.sin((a-b)*np.pi/3.2)<=0));f=cl(p,.7,3) # flat strands over and under each other
 c=full(p,(25,24,23))*(1+.18*g+.10*f)[...,None];r=.74+.05*f;m=np.zeros(p.shape,'f');h=.5+.05*g;s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,oil=.3,dust=.6,rub=.15,pale=(84,80,74))
 return c,sat(r),m,sat(h),s
@of('exhaust return pipe','boltyellow','boltzinc')
def _(p,w):return ground(p,w,(176,170,150),.34,oil=.45,dust=.3,rub=.5,grime=(66,48,26),streaks=0)
# fuel rails - fuel_rail0: pale yellow-zinc pressing, cloudy with the plating's rainbow, black cups below, dark rubber-lined holes
@of('fuel rails','raildull')
def _(p,w):
 c,r,m,h,s=ground(p,w,(212,204,174),.20,.35,oil=.25,dust=.3,rub=.35,grime=(88,72,44),streaks=0);a=cl(p,1.1,5);c=c*(1+a[...,None]*np.array([.03,.0,-.06],'f'));return c,r,m,crowned(p,h,1.2,.16),s
@of('fuel rails','brassplate')
def _(p,w):return ground(p,w,(176,142,78),.34,oil=.4,dust=.3,rub=.5,grime=(70,50,24),streaks=0)
@of('fuel rails','plasticmatt')
def _(p,w):return nylon(p,w,(27,27,29),.40,oil=.3,dust=.6)
@of('fuel rails','boltyellow')
def _(p,w):return ground(p,w,(174,156,104),.38,oil=.4,dust=.35,rub=.5,streaks=0)
# rail hose - rail_hose: black fuel hose with a matt cloth-like skin and grey dust on top
@of('fuel rail hose','rubber')
def _(p,w):
 solid(p);a=noise(p,.8,1);f=cl(p,.8,31);c=full(p,(23,22,22))*(1+.04*a+.06*f)[...,None];r=.62+.03*a;m=np.zeros(p.shape,'f');h=.5+.003*a;s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,oil=.2,dust=.6,rub=.1,pale=(80,78,75))
 return c,sat(r),m,h,s
# rail pressure sensor - ford_cm5229: black glass-filled nylon with a fine spark-eroded grain, turned brass bushes, grey plug
@of('fuel pressure sensor','plastic')
def _(p,w):return nylon(p,w,(27,27,30),.38,oil=.2,dust=.35)
@of('fuel pressure sensor','plasticgrey')
def _(p,w):return nylon(p,w,(104,99,92),.56,oil=.35,dust=.6,rub=.1,pale=(140,136,130))
@of('fuel pressure sensor','loom')
def _(p,w):return nylon(p,w,(50,49,49),.6,oil=.3,dust=.6)
@of('fuel pressure sensor','brassplate')
def _(p,w):return ground(p,w,(214,178,96),.26,oil=.25,dust=.25,rub=.5,streaks=0)
@of('fuel pressure sensor','boltzinc')
def _(p,w):return ground(p,w,(170,164,146),.36,oil=.4,dust=.3,rub=.5,streaks=0)
# injectors - shop_5w7z9f593aa_2: slim charcoal body, dull red band under the rail, bright steel nose going into the manifold
@of('fuel injectors','plasticmatt')
def _(p,w):
 c,r,m,h,s=nylon(p,w,(40,40,42),.42,oil=.25,dust=.45);t=.998*(348.2-p.z)+.06*(175.5-np.abs(p.x));b=step(np.abs(t-19.6),1.9,1.5);n_=step(t,58.5,58.8);d=.85 if w else 1.
 c=mix(c,d*b,(158,58,48));q=ground(p,w,(176,172,164),.24,oil=.25,dust=.25,rub=.5,streaks=0);c=c*(1-n_[...,None] if c.ndim>n_.ndim else 1-n_)+q[0]*(n_[...,None] if c.ndim>n_.ndim else n_);r=r*(1-n_)+q[1]*n_;m=m*(1-n_)+q[2]*n_;return c,sat(r),sat(m),sat(h),s
# injector plugs - injplug_front, _side, _rear (new part from Ford) with the dust of coil_plugs: light grey nylon, violet-blue wire seals, orange-red locking wedges, black wires
@of('injector plugs','plasticgrey')
def _(p,w):return nylon(p,w,(172,171,164),.46,oil=.45,dust=.5,rub=.1,pale=(186,182,172))
@of('injector plugs','sealblue')
def _(p,w):return nylon(p,w,(48,40,96),.42,oil=.3,dust=.35,rub=.1)
@of('injector plugs','plasticorange')
def _(p,w):return nylon(p,w,(206,74,40),.42,oil=.3,dust=.3,rub=.1)
@of('injector plugs','plasticmatt')
def _(p,w):return nylon(p,w,(44,43,44),.46,oil=.35,dust=.6)
@of('injector plugs','cableblack')
def _(p,w):return nylon(p,w,(50,48,47),.55,oil=.3,dust=.6)
# loom - loom: split sleeve, grey with road dust, tape at its ends
_split=loom
@of('engine wiring loom','loom')
def _(p,w):
 c,r,m,h,s=_split(p,w);c=c*1.7
 if w:k=sat(.35+.5*sat(p.N[...,2])+.3*cl(p,.7,4));c=mix(c,.55*k,(112,106,97));r=sat(r+.15*k)
 return c,r,m,h,s
@of('engine wiring loom','plasticgrey')
def _(p,w):return nylon(p,w,(88,88,90),.55,oil=.4,dust=.7,rub=.1,pale=(130,128,124))
@of('engine wiring loom','plastic')
def _(p,w):return nylon(p,w,(38,38,39),.5,oil=.3,dust=.65)
@of('engine wiring loom','cableblack')
def _(p,w):return nylon(p,w,(50,48,47),.55,oil=.3,dust=.65)
