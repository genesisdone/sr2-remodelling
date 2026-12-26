import sys,re,os
sys.path.insert(0,"@TEMP@")
from edx import ed
ed('partfin.py',[(" solid(p);a=noise(p,.35,1);f=cl(p,1.6,31);q=np.asarray(p.v,'f');t=rings(np.abs(q)+3,max(mm,1.5/p.s),5);"," solid(p);a=noise(p,.35,1);f=cl(p,1.6,31);q=np.asarray(p.v,'f');t=rings(np.abs(q)+3,max(mm,1.5/p.s),5)*min(1.,max(.15,(mm*p.s-.3)/1.2));")]) # lines finer than a texel are not drawn as broad waves
ed('enginetop.py',[
("slab('mouthplate','plasticmatt',L*1.02,14 if lod<3 else 18,Fr((0,MY,386)),b=1.5);slab('mouthseal','sealred',inset(L,-.6),2.5,Fr((0,MY,400)),b=0,upto=2)",
"o_,i_=ring(84,64,25,(6,3,2,1)[lod]),ring(75,55,21,(6,3,2,1)[lod]);slab('mouthplate','plasticmatt',L*1.02,14 if lod<3 else 18,Fr((0,MY,386)),b=1.5,holes=[i_] if lod<2 else [])\n slab('mouthseal','sealred',o_,2.5,Fr((0,MY,400)),b=0,holes=[i_] if lod<2 else [],upto=2) # intake_runners: a red ring let into the top round the open mouth, the rest of the plate is the same black moulding")])
f='partfin/V8Intake.py';s=open(f,encoding='utf8',newline='').read()
def r(a,b,n=1):
 global s;assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
r("nylon(p,w,(25,26,28),.36,oil=.2,dust=.62,streaks=.1)","nylon(p,w,(31,32,34),.33,oil=.2,dust=.45,streaks=.1)")
r("(20,20,20),.24,2.2,(112,104,94),.42","(15,15,16),.20,.8,(112,104,94),.36");r("sat(h+.010*a),s","sat(h+.003*a),s")
r("die(p,w,(196,198,198),.40,1.,.7","die(p,w,(198,200,200),.38,.45,.5")
r("enamel(p,w,(26,26,28),.52,.5","enamel(p,w,(21,21,23),.46,.4")
r("die(p,w,(140,136,134),.52,3.0,1.2,oil=.5","die(p,w,(166,163,160),.44,1.,1.,oil=.45",2)
r("nylon(p,w,(17,17,20),.24,oil=.15,dust=.35","nylon(p,w,(15,15,17),.20,oil=.12,dust=.12")
r("nylon(p,w,(22,24,30),.20,oil=.15,dust=.3","nylon(p,w,(17,18,22),.18,oil=.12,dust=.12")
r("enamel(p,w,(19,18,18),.15","enamel(p,w,(14,14,14),.13")
r("die(p,w,(74,66,64),.52,2.6,1.4,.6","die(p,w,(56,50,50),.50,1.6,1.2,.6")
r("ground(p,w,(204,196,166),.36,.6","ground(p,w,(212,204,174),.24,.6")
r("nylon(p,w,(33,33,37),.42,oil=.2","nylon(p,w,(27,27,30),.38,oil=.2")
r("c=full(p,(29,28,28))","c=full(p,(23,22,22))")
r("nylon(p,w,(104,99,92),.56,oil=.45,dust=.8","nylon(p,w,(128,122,113),.56,oil=.45,dust=.5")
r("c,r,m,h,s=_split(p,w);c=c*1.35","c,r,m,h,s=_split(p,w);c=c*1.7")
open(f,'w',encoding='utf8',newline='').write(s)
f='partfin/AutoGearbox.py';s=open(f,encoding='utf8',newline='').read()
r("nylon(p,w,(66,70,66),.72,oil=.35,dust=.35,rub=.1,pale=(104,106,100))","nylon(p,w,(40,41,40),.70,oil=.35,dust=.25,rub=.1,pale=(84,85,80))")
r("sandcast(p,w,(104,92,72),1.,grime=(38,28,18),pale=(150,140,120),dust=.2)","sandcast(p,w,(84,77,64),1.,2.2,grime=(34,27,20),pale=(134,126,110),dust=.2)")
r("(146,138,122),.75,oil=.65,dust=.35","(146,138,122),.42,oil=.55,dust=.3")
r("h=h+.05*noise(p,1.3,41)+.04*noise(p,3.,42)","h=h+.014*noise(p,1.3,41)+.014*noise(p,3.,42)")
r("def _(p,w):return ground(p,w,(120,114,98),.42,oil=.75,dust=.3,rub=.4,grime=(52,40,24),streaks=.3)","def _(p,w):return enamel(p,w,(24,24,23),.40,.4,(120,112,96),.30,oil=.6,dust=.35,streaks=.2) # the line itself is coated black")
open(f,'w',encoding='utf8',newline='').write(s)
os.remove('partfin/V8Intake.tone.json') # my own fit file, hand tones replace it
