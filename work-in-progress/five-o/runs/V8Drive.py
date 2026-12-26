# belt tensioner - single/tensioner.png: even mid-grey die casting, darker in the pockets, satin black cap, faint raised marks; no lumps anywhere
@of('belt tensioner','castalu')
def _(p,w):return die(p,w,(172,172,171),.34,1.,1.2,oil=.4,dust=.35,rub=.5,pale=(178,178,174),streaks=.15)
@of('belt tensioner','plasticdark')
def _(p,w):
 c,r,m,h,s=enamel(p,w,(21,21,22),.42,.25,chips=.05,oil=.15,dust=.35);R=np.hypot(p.x+114,p.z-60);t=rings(R,1.2,9)*step(np.abs(p.N[...,1]),.7,.9);return c*(1+.05*t)[...,None],sat(r+.02*t),m,h,s
# water pump - single/water_pump0.png: bright silver casting with a satin skin, bare machined flange with turning rings, amber sealer round the polished shaft end
@of('water pump','castalu')
def _(p,w):return die(p,w,(196,201,205),.40,1.1,1.,oil=.4,dust=.3,rub=.5,grime=(60,56,50),pale=(216,218,219),streaks=.3)
@of('water pump','castalu',only='pumpflange')
def _(p,w):
 R=np.hypot(p.x-10.0,p.z-177.0);c,r,m,h,s=die(p,0,(196,199,200),.30,.3,.3,1.);c,r,m,h=turnedoff(p,c,r,m,h,step(np.abs(p.N[...,1]),.8,.93),R,(206,208,209),.19,turn=np.arctan2(p.z-177.0,p.x-10.0));k=step(np.abs(R-19.6),2.4,1.2)*step(-p.N[...,1],.8,.93)
 if w:c,r,m,h=aged(p,c,r,m,h,oil=.3,dust=.2,rub=.3,streaks=0)
 return mix(c,.7*k,(150,98,34)),sat(r+.12*k),sat(m*(1-.7*k)),h,s
@of('water pump','rubber') # water_pump0.png: bare turned steel, a bright ring round a sunk grey end
def _(p,w):
 R=np.hypot(p.x-10.0,p.z-177.0);c,r,m,h,s=die(p,0,(198,200,199),.30,.3,.3,1.);f=step(np.abs(p.N[...,1]),.8,.93);c,r,m,h=turnedoff(p,c,r,m,h,f,R,(198,200,200),.22,seed=8,turn=np.arctan2(p.z-177.0,p.x-10.0));k=f*step(R,13.6,13.0);c=mix(c,.42*k,(96,96,94));r=r+.12*k
 if w:c,r,m,h=aged(p,c,r,m,h,oil=.25,dust=.1,rub=.3,streaks=0)
 return c,sat(r),sat(m),h,s
# alternator - single/alternator0.png: evenly blasted aluminium, mid grey, crisp; what lies behind the fins is almost black
@of('alternator','altcase')
def _(p,w):return die(p,w,(172,172,171),.42,.9,.6,oil=.45,dust=.3,rub=.55,pale=(190,190,187),streaks=.2)
@of('alternator','plasticdark')
def _(p,w):
 c,r,m,h,s=enamel(p,w,(17,16,16),.55,.3,chips=0,oil=.2,dust=.5);return c,r,m,h,s
# power steering pump - single/steering_pump: all of it one coat of black, satin and a little rough on the casting, bright only where a wrench or hose rubbed; a yellow paint dot from the test bench
@of('power steering pump','blackcast','castalu')
def _(p,w):
 c,r,m,h,s=enamel(p,w,(27,26,25),.34,1.,(120,112,102),.34,oil=.35,dust=.4,streaks=.1)
 if p.t['part']=='steerbarrel0':pass
 return c,r,m,h,s
@of('power steering pump','pulley')
def _(p,w): # the belt's grooves stay as the shared pulley has them, the paint is this part's own
 g=pulley(p,w);c,r,m,h,s=enamel(p,w,(23,23,24),.36,.25,(110,106,100),.30,oil=.2,dust=.45);return c,np.maximum(r,.6*g[1]),m,g[3],g[4]
# alternator bracket - single/alternator bracket photo: pressed steel, glossy blue-black dip coat, scuffed along the folds
@of('alternator bracket with heat shield','bracketblack')
def _(p,w):return enamel(p,w,(15,20,29),.19,.35,(126,122,116),.34,oil=.12,dust=.18,streaks=.05)
# compressor - single/a_c_compressor: pale grey-green tinted casting, smooth as an egg shell, seams and flange machined a little brighter, coil and clutch black
@of('air conditioning compressor','castalu')
def _(p,w):
 c,r,m,h,s=die(p,w,(166,170,163),.47,.8,1.,oil=.45,dust=.5,rub=.45,pale=(198,200,194),streaks=.35);return c,r,m,h,s
# the blocks the pump's bolts go into belong to the engine: the timing cover's casting, not the pump's black
@of('power steering pump','castalu',only='steerfoot*')
def _(p,w):return die(p,w,(150,149,145),.5,1.2,1.,oil=.9,dust=.5,rub=.3,streaks=.5)
# drive belt - single/drive_belt0: dead black rubber, grey only where the ribs have run; the ribs stay as the shared belt draws them
@of('drive belt','belt')
def _(p,w):
 c,r,m,h,s=belt(p,w);g=c.mean(2,keepdims=True)/max(1.,float(np.median(c.mean(2))));return np.clip(g,.55,1.7)*full(p,(29,28,28)),sat(r+.06),m,h,s
# tensioner bolt - enginefront: yellow zinc gone dull
@of('belt tensioner bolt','boltyellow')
def _(p,w):return ground(p,w,(158,140,96),.42,oil=.5,dust=.5,rub=.5,streaks=0)
# tensioner pulley - single/tensioner2_back2: deep glossy black cup, ochre bearing seal, clean satin hexagon
@of('tensioner pulley','plastic')
def _(p,w):return moulded(p,w,(19,19,20),.27,oil=.15,dust=.45)
@of('tensioner pulley','orangeseal')
def _(p,w):
 solid(p);b=noise(p,.6,2);c=full(p,(206,152,48))*(1+.03*b+.05*cl(p,1.2,3))[...,None];r=.42+.03*b;m=np.zeros(p.shape,'f');h=.5+.001*b;s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,oil=.35,dust=.25,rub=0,grime=(96,62,22))
 return c,sat(r),m,h,s
@of('tensioner pulley','castalu')
def _(p,w):return die(p,w,(156,156,155),.44,1.,.8,oil=.5,dust=.3,rub=.4)
@of('tensioner pulley','brightsteel','boltzinc')
def _(p,w):
 c,r,m,h,s=ground(p,w,(186,187,186),.20,oil=.2,dust=.1,rub=.3,streaks=0);return c,r,m,crowned(p,h,3.,.25),s
# idler - single/idlerpulley: black with a violet cast, grey dust lying in its two rings, rim polished by the belt, red seal round a white-bright race
@of('idler pulley','plastic')
def _(p,w):
 c,r,m,h,s=moulded(p,w,(24,23,27),.30,oil=.2,dust=.5);R=np.hypot(p.x+174,p.z-246);on=step(-p.N[...,1],.6,.9)
 if w:k=on*sat(step(np.abs(R-23.6),2.6,1.2)+.6*step(np.abs(R-31.5),2.,.8))*(.55+.35*cl(p,.9,7));k=sat(k);c=mix(c,.5*k,(104,100,108));r=r+.3*k
 return c,sat(r),m,h,s
@of('idler pulley','sealred')
def _(p,w):
 solid(p);b=noise(p,.6,2);c=full(p,(142,50,38))*(1+.04*b)[...,None];r=.5+.03*b;m=np.zeros(p.shape,'f');h=.5+.001*b;s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,oil=.4,dust=.35,rub=0)
 return c,sat(r),m,h,s
@of('idler pulley','brightsteel')
def _(p,w):return ground(p,w,(206,206,202),.22,oil=.15,dust=.1,rub=.2,streaks=0)
@of('idler pulley','boltyellow')
def _(p,w):return ground(p,w,(166,146,98),.40,oil=.4,dust=.45,rub=.5,streaks=0)
@of('idler pulley','castalu')
def _(p,w):return die(p,w,(146,145,142),.5,1.1,1.,oil=.8,dust=.4)
# water pump pulley - single/water_pump_pulley1: thick glossy black dip coat, mirror-like in the cup, chipped at the rolled lips
@of('water pump pulley','pulleygloss')
def _(p,w):return enamel(p,w,(17,17,17),.15,.30,(120,116,110),.38,oil=.12,dust=.28,streaks=.1)
@of('water pump pulley','boltzinc')
def _(p,w):return ground(p,w,(166,150,108),.38,oil=.4,dust=.35,rub=.6,streaks=0)
# alternator pulley - alternator200_side: bright turned steel, grooves dark at the bottom from belt dust
@of('alternator pulley','brightsteel')
def _(p,w):
 c,r,m,h,s=ground(p,w,(178,179,180),.24,oil=.3,dust=.2,rub=.4,streaks=0);R=np.hypot(p.x,p.z-332);k=step(R,30.6,28.6)*step(R,26,27.6)*step(-p.y,614,617)*step(-p.y,641,637)
 return mix(c,.75*k,(40,38,36)),sat(r+.3*k),sat(m-.5*k),h,s
# alternator rear shell - alternator200_back: the same blasted alloy as the front, sooty between the fins, copper winding almost black behind the slots
@of('alternator rear shell','altcase')
def _(p,w):
 c,r,m,h,s=die(p,w,(164,165,164),.43,1.,.5,oil=.35,dust=.35,rub=.6,pale=(192,192,189),streaks=.15)
 if w:k=sat(1.35*(.72-p.ao));c=mix(c,.6*k,(46,43,40));r=r+.15*k
 return c,sat(r),m,h,s
@of('alternator rear shell','plasticdark')
def _(p,w):return enamel(p,w,(18,17,17),.6,.3,chips=0,oil=.2,dust=.5)
@of('alternator rear shell','boltzinc')
def _(p,w):return ground(p,w,(150,150,146),.36,oil=.4,dust=.3,rub=.5,streaks=0)
# regulator grille - alternator200_grille: cooling bars left bright as polished tin, field round them evenly blasted
@of('alternator regulator grille','altcase')
def _(p,w):return die(p,w,(160,161,160),.45,1.2,.5,oil=.3,dust=.3,rub=.5,pale=(190,190,187),streaks=.1)
@of('alternator regulator grille','brightsteel')
def _(p,w):
 c,r,m,h,s=ground(p,w,(222,223,222),.17,oil=.08,dust=.08,rub=.2,streaks=0);return c,r,m,crowned(p,h,.85,.2),s
@of('alternator regulator grille','plasticdark')
def _(p,w):return enamel(p,w,(15,15,15),.6,.3,chips=0,oil=.1,dust=.4)
# plug seat - alternator200_plug: dark grey glass-filled nylon, edges a little lighter
@of('alternator plug seat','plasticdark')
def _(p,w):
 c,r,m,h,s=moulded(p,w,(40,40,42),.46,oil=.15,dust=.4);k=sat(p.crest)*.35;return mix(c,k,(96,95,94)),r,m,h,s
# cable boot - alternator200_boot: soft black rubber with a satin bloom, greyer on the round cap
@of('alternator cable boot','rubber')
def _(p,w):
 solid(p);b=noise(p,1.2,2);f=cl(p,1.4,31);c=full(p,(45,44,44))*(1+.03*b+.09*f)[...,None];r=.55+.05*f+.02*b;m=np.zeros(p.shape,'f');h=.5+.002*b;s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,oil=.25,dust=.5,rub=.2,pale=(84,83,81))
 return c,sat(r),m,h,s
# blocks and hooks - alternator200_hooks: same alloy as the shell, hook faces machined and gone dark grey
@of('alternator blocks and hooks','altcase')
def _(p,w):
 c,r,m,h,s=die(p,w,(166,166,165),.43,.9,.6,oil=.45,dust=.35,rub=.55,pale=(190,190,187),streaks=.25);R=np.hypot(np.abs(p.x)-47,p.z-254);k=step(-p.N[...,1],.8,.93)*step(R,13.2,12.6)*step(-p.y,590,592);c=mix(c,.7*k,(98,98,99));r=r-.08*k;return c,sat(r),m,h,s
# compressor clutch - single/ac_clutch: everything black with a blue sheen, grooves as the shared pulley has them
@of('compressor clutch','pulley')
def _(p,w):
 g=pulley(p,w);c,r,m,h,s=enamel(p,w,(17,21,27),.32,.25,(110,108,104),.30,oil=.15,dust=.35);return c,np.maximum(r,.6*g[1]),m,g[3],g[4]
@of('compressor clutch','plugsteel','rubber')
def _(p,w):return enamel(p,w,(24,28,34),.36,.3,(128,124,118),.36,oil=.2,dust=.45)
