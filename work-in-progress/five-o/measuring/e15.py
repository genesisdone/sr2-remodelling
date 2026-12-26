import sys
sys.path.insert(0,"@TEMP@")
from edx import ed
ed('partfin.py',[("t=rings(R,.45,seed);on=np.asarray(on,'f')","t=rings(R,max(.45,1.5/p.s),seed);on=np.asarray(on,'f')"),
("(1+.03*t+.26*fan)","(1+.02*t+.34*fan)"),("(rough+.025*t-.08*fan)","(np.clip(rough+.02*t-.10*fan,.11,1))"),
("t=rings(np.abs(q)+3,mm,5)","t=rings(np.abs(q)+3,max(mm,1.5/p.s),5)"),
("def enamel(","def crowned(p,h,wide=1.,up=.12):\n \"Edges of a small flat piece bent down a little, as real bars and hexagons are: they catch the light somewhere from every side.\"\n W,H=p.t['w'],p.t['h'];d=np.minimum(np.minimum(p.u,W-p.u),np.minimum(p.v,H-p.v));q=sat(1-np.asarray(d,'f')/wide);return h-up*q*q\ndef enamel(")])
ed('partfin/V8Drive.py',[("def _(p,w):return ground(p,w,(222,223,222),.26,oil=.12,dust=.12,rub=.2,streaks=0)","def _(p,w):\n c,r,m,h,s=ground(p,w,(222,223,222),.17,oil=.08,dust=.08,rub=.2,streaks=0);return c,r,m,crowned(p,h,.85,.2),s"),
("def _(p,w):return ground(p,w,(176,177,176),.30,oil=.3,dust=.15,rub=.3,streaks=0)","def _(p,w):\n c,r,m,h,s=ground(p,w,(186,187,186),.20,oil=.2,dust=.1,rub=.3,streaks=0);return c,r,m,crowned(p,h,3.,.25),s"),
("die(p,w,(158,158,157),.44,1.,.8,oil=.55","die(p,w,(168,168,167),.37,1.,1.2,oil=.5"),
("(200,202,203),.20,turn=","(206,208,209),.19,turn=")])
s=open('partfin.py',encoding='utf8').read();print([l for l in s.splitlines() if '__all__' in l][:2])
