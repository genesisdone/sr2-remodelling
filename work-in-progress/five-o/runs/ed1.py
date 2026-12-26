V='@MODELS@/Vehicles/';X='@TOOL@/'
def ed(f,*R):
 t=open(f,encoding='utf8',newline='').read()
 for a,c in R:assert t.count(a)==1,(f[-30:],a[:70],t.count(a));t=t.replace(a,c)
 open(f,'w',encoding='utf8',newline='').write(t)
ed(V+'partfin.py',
("k=sat(dust*(1-.45*sat(m*1.6-.6))*","k=sat(dust*(1-.72*sat(m*1.6-.6))*"),
("(1-.7*n_)*(.30*sat(far)*q.film+.14*sat(f2))","(1-.88*n_)*(.30*sat(far)*q.film+.14*sat(f2))"),
("r=rough+.03*a+flow*(.045*f+.03*g);","r=rough+.02*a+flow*(.018*f+.018*g);"),
("def turnedoff(p,c,r,m,h,on,R,tone,rough=.24,seed=3):","def turnedoff(p,c,r,m,h,on,R,tone,rough=.24,seed=3,turn=None):"),
("draws the bright fan over a turned face.\"\n","draws the bright fan over a turned face; turn = the angle round the middle: two opposite sectors a little brighter and smoother, as fine rings throw the light.\"\n"),
("t=rings(R,.45,seed);on=np.asarray(on,'f');","t=rings(R,.45,seed);on=np.asarray(on,'f');fan=0. if turn is None else np.cos(np.asarray(turn,'f')-.6)**6-.31;"),
("full(p,tone)*(1+.055*t)[...,None]*on","full(p,tone)*(1+.03*t+.10*fan)[...,None]*on"),
("(rough+.035*t)*on","(rough+.025*t-.05*fan)*on"),
("(.5+.020*t)*on","(.5+.012*t)*on"))
ed(V+'partfin/V8Drive.py',("R,(212,215,216),.17)","R,(214,216,217),.20,turn=np.arctan2(p.z-168,p.x-4))"),("f,R,(206,208,208),.18,seed=8)","f,R,(206,208,208),.22,seed=8,turn=np.arctan2(p.z-168,p.x-4))"))
ed(X+'kit/partshot.py',
("_s=_N('MixRGB',blend_type='ADD');_s.inputs[0].default_value=1;_W.links.new(_up,_s.inputs[1]);_W.links.new(_side,_s.inputs[2])",
"_card=_ramp(_half(_x.outputs[2]),[(0,.0),(.78,.0),(.95,.42),(1,.5)]);_a=_N('MixRGB',blend_type='ADD');_a.inputs[0].default_value=1;_W.links.new(_up,_a.inputs[1]);_W.links.new(_side,_a.inputs[2]);_s=_N('MixRGB',blend_type='ADD');_s.inputs[0].default_value=1;_W.links.new(_a.outputs[0],_s.inputs[1]);_W.links.new(_card,_s.inputs[2])"),
("a dark floor and a dark room behind the camera,","a dark floor, a dark room and a soft white card behind the camera (without it every flat face turned to the camera is black),"))
ed(X+'checks/paint_check.py',
("there only the brightness counts, and roughly. tinted:","its own paint is a fact of the metal (steel, zinc, aluminium), so it only has to lie in the range such metals have; shine and dirt carry the rest. tinted:"),
("return np.array([float(np.clip(c[0],50 if shine=='satin metal' else 58,PALE)),own[1],own[2]])","return np.array([float(np.clip(own[0],50 if shine=='satin metal' else 58,92)),own[1],own[2]])"))
ed(V+'partfin/AutoGearbox.py',
("# bell - gear_mouth","""def silver(p,w,tone,shared,wet=.5,tide=None):
 "The gearbox casting as the photos show it: dull bare aluminium that still shines under a thin brown film; the film is thicker below the tide line and in corners, and never covers the metal like paint."
 c,r,m,h,s=die(p,w,tone,.50,1.5,1.2,oil=.55*wet+.2,dust=.25,rub=.45,grime=(74,62,48),pale=(206,207,204),streaks=.3);h=sat(h+.45*(shared[3]-.5));s=.35*shared[4]
 if w:
  low=step(p.z+9*cl(p,.35,71),*(tide or (-20,-130)));k=sat(wet*(.62*low+.25*sat(cl(p,.5,72))*low+.35*sat(.85-p.ao)));c=c*(1-.62*k[...,None]*(1-np.array([150,124,92],'f')/255));m=m*(1-.16*k);r=r-.05*k
 return c,sat(r),sat(m),h,s
# bell - gear_mouth"""),
("def _(p,w):return retone(p,_case(p,w),(168,166,157))","def _(p,w):return silver(p,w,(182,183,180),_case(p,w),.6)"),
("def _(p,w):return retone(p,_case(p,w),(164,162,152))","def _(p,w):return silver(p,w,(180,181,177),_case(p,w),.8)"),
("def _(p,w):return retone(p,_case(p,w),(176,172,160))","def _(p,w):return silver(p,w,(184,184,180),_case(p,w),.55)"),
("c,r,m,h,s=ground(p,w,(146,140,134),.40,1.,oil=.45,dust=.2,rub=.4,grime=(78,56,42),streaks=.2);R=np.hypot(p.x,p.z)","R=np.hypot(p.x,p.z);c,r,m,h,s=die(p,0,(186,185,183),.34,.3,.4);c,r,m,h=turnedoff(p,c,r,m,h,step(np.abs(p.N[...,1]),.5,.8),R,(188,188,187),.27,seed=11,turn=np.arctan2(p.z,p.x))"),
("k=sat(.55*step(R,112,70)+.45*sat(cl(p,.6,9))+.3*p.crease);c=mix(c,.7*k,(104,76,60));r=r+.22*k;m=m*(1-.6*k)","c,r,m,h=aged(p,c,r,m,h,oil=.35,dust=.15,rub=.3,grime=(78,56,42),streaks=.1);k=sat(.55*step(R,100,60)+.18*sat(cl(p,.6,9))+.3*p.crease);c=mix(c,.45*k,(124,92,70));r=r+.10*k;m=m*(1-.12*k)"))
