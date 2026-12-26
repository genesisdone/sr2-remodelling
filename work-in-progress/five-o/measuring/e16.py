import sys,json
sys.path.insert(0,"@TEMP@")
from edx import ed
ed('tonefit.py',[(" old[k]=dict(part=e['part'],on=e['on'],gain=[round(min(8,max(.12,a*b)),3) for a,b in zip(was,e['gain'])])",
""" # a finish is written by hand first; this only brings it the last bit of the way. Black things mirror the room: their tint is never taken off a photo. More than this means the finish or the spot is wrong.
 q=[a*b for a,b in zip(was,e['gain'])];mid=sum(q)/3;tint=0. if e.get('dark') else .12;lim=min(1.6,max(.62,mid));old[k]=dict(part=e['part'],on=e['on'],gain=[round(lim*min(1+tint,max(1-tint,v/mid)),3) for v in q])""")])
ed('partfin/V8Engine.py',[
("oldiron(p,w,(112,92,78),.72,3.,(124,76,48)","oldiron(p,w,(122,102,88),.72,2.2,(112,72,48)"),
("""def _(p,w):
 c,r,m,h,s=die(p,w,(192,189,180),.50,3.4,1.3,oil=.45,dust=.4,rub=.4,grime=(74,60,44),pale=(212,210,202),streaks=.5);return c,r,m,h,s""",
"""def _(p,w):
 # head_right: rows of cast points along the top edge, upright ribs, raised maker's mark, a step where the front wall begins, brown runs below the studs
 c,r,m,h,s=die(p,0,(196,193,184),.48,2.,1.3);b,z=bankpos(p);y=p.y;sd=1 if '0' in p.t['part'] else -1;out=step(b,86.4,87.4)
 k=out*step(z,320,320.6)*(1-step(z,330.4,331))*step(np.abs(((y+478)%154)-77),68,67);h=h+.10*k*np.maximum(0,np.cos((y+z)*1.6)*np.cos((y-z)*1.6))
 for a in(-452,-318,-232,-148,-36):k=out*step(np.abs(y-a),2.6,1.6);h=h+.22*k;c=mix(c,.35*out*step(np.abs(np.abs(y-a)-3.4),1.2,.2),(120,112,100))
 k=out*step(y,-466,-467);h=h-.2*k
 t=onplane(p,words([('ULTOR',22,5,6.5),('U5W-6049',22,13.4,5.)],44,18,16),44,18,sd*(y+190),z-306)*out;h=h+.16*t;c=mix(c,.25*t,(214,212,206))
 if w:
  c,r,m,h=aged(p,c,r,m,h,oil=.4,dust=.35,rub=.4,grime=(74,60,44),pale=(212,210,202),streaks=.35);g=0.
  for a in(-418,-385,-318,-278,-218,-191,-118,-93):g=np.maximum(g,step(np.abs(y-a+2.*cl(p,.9,4)),7.,1.5)*step(z,312,300))
  k=sat(out*g*(.45+.4*cl(p,1.1,6)));c=mix(c,.7*k,(118,78,48));r=r+.25*k;m=m*(1-.6*k)
 return c,sat(r),sat(m),sat(h),s"""),
("retone(p,_blackcomp(p,w),(38,40,44),-.06)","retone(p,_blackcomp(p,w),(27,28,30),-.06)"),
("retone(p,_cap(p,w),(24,25,30),-.18)","retone(p,_cap(p,w),(20,21,23),-.24)"),
("nylon(p,w,(32,35,42),.32,oil=.45,dust=.55,rub=.2,pale=(86,90,98))","nylon(p,w,(31,33,36),.32,oil=.4,dust=.4,rub=.2,pale=(80,82,86))"),
("nylon(p,w,(29,31,34),.28,oil=.2,dust=.55,rub=.1)","nylon(p,w,(23,24,26),.23,oil=.15,dust=.3,rub=.08)"),
("nylon(p,w,(28,27,26),.42,oil=.4,dust=.4)","nylon(p,w,(25,25,25),.52,oil=.3,dust=.35)"),
("nylon(p,w,(48,47,46),.46,oil=.35,dust=.45)","nylon(p,w,(36,36,36),.44,oil=.3,dust=.35)"),
("""enamel(p,w,(24,24,25),.22,.35,(126,122,116),.34,oil=.4,dust=.5,streaks=.15)
 if w:k=sat(1.1*sat(cl(p,.28,55)-.05)+.3*cl(p,1.8,8))*step(np.abs(p.N[...,0])+sat(-p.N[...,2]),.5,.9)*.6;c=mix(c,k,(128,130,132));r=r+.35*k""",
"""enamel(p,w,(22,22,23),.18,.3,(118,114,108),.24,oil=.3,dust=.3,streaks=.1)
 if w:k=sat(.8*sat(cl(p,.28,55)-.5)+.12*cl(p,1.8,8))*step(np.abs(p.N[...,0])+sat(-p.N[...,2]),.5,.9)*.4;c=mix(c,k,(92,93,94));r=r+.3*k # road grit has dulled it below, engineblock"""),
("ground(p,w,(56,56,60),.50,oil=.5,dust=.3,rub=.55,pale=(150,148,144),streaks=0);return c,r,sat(m*.8),h,s","ground(p,w,(62,63,67),.55,oil=.4,dust=.25,rub=.35,pale=(128,127,124),streaks=0);return c,sat(r+.05),m*.12,h,s"),
("nylon(p,w,(206,168,44),.40,oil=.55,dust=.3,rub=.1,pale=(226,206,130)","nylon(p,w,(216,178,42),.36,oil=.4,dust=.12,rub=.05,pale=(226,206,130)"),
("die(p,0,(104,76,66),.74,4.2,1.6,.25)","die(p,0,(92,70,62),.74,3.4,1.6,.25)"),
("retone(p,_flex(p,w),(74,66,60))","retone(p,_flex(p,w),(66,61,57),-.06)"),
("k=step(spots(p,14,3.,.35)+.5*p.crest-.35*sat(p.ao),.45,.6);c=mix(c,.8*k,(122,78,48));r=r+.3*k","k=step(spots(p,14,1.2,.07)*sat(.5+.6*cl(p,.5,3))+.30*p.crest,.55,.8);c=mix(c,.7*k,(128,86,54));k2=sat(.35*cl(p,.45,8)-.12);c=mix(c,.35*k2,(166,140,104));r=r+.3*k"),
("nylon(p,w,(204,203,196),.44,oil=.5,dust=.3,rub=0,grime=(120,96,62))","nylon(p,w,(204,198,146),.38,oil=.3,dust=.2,rub=0,grime=(130,106,60))"),
("k=step(spots(p,17,1.3,.4),.5,.8);c=mix(c,.6*k,(104,84,60));r=r+.25*k;m=m*(1-.5*k)","k=step(spots(p,17,1.1,.06),.5,.8);c=mix(c,.5*k,(104,84,60));r=r+.2*k;m=m*(1-.4*k)"),
("k=sat(1.3*cl(p,.6,8)+.4*cl(p,2.2,9)-.35)*step(spots(p,21,1.6,.5),.4,.7);c=mix(c,.7*k","k=sat(1.3*cl(p,.6,8)+.4*cl(p,2.2,9)-.55)*step(spots(p,21,1.4,.25),.4,.7);c=mix(c,.6*k"),
])
ed('enginepaint.py',[("if p.t['grain']=='round' and p.t['w']>50:","if p.key=='oilcap/b' or (p.t['grain']=='round' and p.t['w']>50):")])
f='partfin/V8Engine.json';d=json.load(open(f,encoding='utf8'))
d['engine block'][0].update(px=[176,176,206,200])
d['oil pan'][0].update(px=[133,78,150,86],what='smooth gloss black paint on steel, where it mirrors nothing bright');d['oil pan'][0].pop('light',None)
d['ignition coils'][1].update(px=[590,40,660,90],what='glossy black of the can and its socket, out of the light') if 0 else None
d['oil pressure switch']=[{'on':['oilsensorbody'],'px':[150,60,200,110],'photo':'shop_6u5z9278d_1','what':'clear yellowish nylon, a little see-through, off its own photo','tinted':True,'shine':'half gloss'}]
json.dump(d,open(f,'w',encoding='utf8'),indent=1,ensure_ascii=False)
