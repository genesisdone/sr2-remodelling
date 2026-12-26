import sys,json,re
sys.path.insert(0,"@TEMP@");from edx import ed
ed('drivetrain.py',[
(" if n=='V8Drive':return beltdrive()"," if n=='V8Drive': # drawn round a belt plane at y -616; the hub of the pump stands 65.4 mm off the block (Airtex AW4128, hub height), whose front face is at -484: everything goes back by 66.6\n  beltdrive()\n  for q in V:q[1]+=BELT\n  for g in GROUPS.values():g['at'][1]+=BELT\n  return (D/'art/groups.json').write_text(json.dumps(GROUPS,indent=0)) if not lod else None".replace('\n','\r\n' if b'\r\n' in open('drivetrain.py','rb').read() else '\n')),
("def beltdrive():","BELT=66.6\ndef beltdrive():".replace('\n','\r\n' if b'\r\n' in open('drivetrain.py','rb').read() else '\n')),
("disc('idlerpost','castalu',(-174,-566,246),[(0,0),(24,0),(18,30),(14,48.2),(0,48.2)]","disc('idlerpost','castalu',(-174,-603.6,246),[(0,0),(22,0),(18,3),(15,10.6),(0,10.6)]"),
("disc('seal','rubber',(0,-597.5,0),[(50,-2),(50,11),(42,11),(39,4),(0,4)]","disc('seal','rubber',(0,-546,0),[(50,-2),(50,11),(42,11),(39,4),(0,4)]"),
("a=j*pi/3;bolt(f'flexbolt{j}',Fr((34*cos(a),16.4,34*sin(a))","a=radians(47.5+60*j);bolt(f'flexbolt{j}',Fr((39.5*cos(a),16.4,39.5*sin(a))"),
])
s=open('engineparts.py',encoding='utf8',newline='').read()
def r(a,b,c=1):
 global s
 assert s.count(a)==c,(a,s.count(a));s=s.replace(a,b)
r("def crankdamper(r=89.5,Y=-616):","def crankdamper(r=89.5,Y=-549.4):")
r("(0,2),(38,2),(38,18),(36,20),(27,21),(26,24),(0,24)","(0,8.5),(38,8.5),(38,18),(36,20),(27,21),(26,24),(0,24)");r("(0,2),(38,2),(38,18),(27,21),(26,24),(0,24)","(0,8.5),(38,8.5),(38,18),(27,21),(26,24),(0,24)");r("(0,2),(38,2),(38,19),(26,24),(0,24)","(0,8.5),(38,8.5),(38,19),(26,24),(0,24)")
r("(23.8,-12.8),(23.8,-3),(33,-3),(33,3)]","(23.8,-12.8),(23.8,3),(33,3),(33,9)]");r("(23.8,-12.8),(23.8,-3),(33,-3),(33,3),(0,3)]","(23.8,-12.8),(23.8,3),(33,3),(33,9),(0,9)]")
# tensioner: its drum ends level with the back of the pulley, as tensioner2_back and _side show
r("[(0,-51.2),(16,-51),(36,-51),(38,-48),(38,-14),(35.5,-12),(35.5,-4),(0,-4)]","[(0,-11.2),(16,-11),(36,-11),(38,-8),(38,7),(35.5,8.4),(35.5,17),(0,17)]")
r("[(34,-11.8),(37.2,-11.8),(37.2,-4.2),(34,-4.2)]","[(34,8.4),(37.2,8.4),(37.2,16),(34,16)]");r("[(0,-7.5),(16,-4.5),(39,-4.5),(39.6,-3),(39.6,26.5),(0,26.5)]","[(0,13),(16,15.8),(39,15.8),(39.6,17.2),(39.6,26.5),(0,26.5)]")
r("b=Fr(f(0,0,-50.05),-f.x,f.y)","b=Fr(f(0,0,-10.05),-f.x,f.y)")
# timing cover: 54 deep at its corner bosses, seat of the seal 72 before the block (longblock_left/right.png)
r("(i(14),76),(i(18),80)]","(i(14),50),(i(18),54)]");r("(i(15),80)]","(i(15),54)]");r("(inset(q_,11.),80)]","(inset(q_,11.),54)]")
r("(0,-540,0),[(0,0),(62,0),(62,24),(57,30),(54,58),(0,58)]","(0,-530,0),[(0,0),(60,0),(60,18),(57,22),(54,26),(0,26)]")
r("lug(f'tlug{j}','castalu',f.at(x,z,0),10,66,","lug(f'tlug{j}','castalu',f.at(x,z,0),10,53,");r("bolt(f'tbolt{j}',f.at(x,z,66)","bolt(f'tbolt{j}',f.at(x,z,53)")
r("a=A(s*a[0],-564,a[1]);b=A(s*b[0],-564,b[1])","a=A(s*a[0],-538,a[1]);b=A(s*b[0],-538,b[1])")
r("(-112,-564,-14)","(-112,-538,-14)");r("(226,-560,196)","(226,-534,196)")
r("[(-158,-612,-42),(-168,-606,-10),(-164,-590,24),(-161,-574,50),(-162,-570,90),(-170,-572,118),(-194,-574,146),(-204,-576,214),(-208,-577,246),(-198,-576,280),(-172,-542,306)","[(-158,-586,-42),(-168,-580,-10),(-164,-566,24),(-161,-552,50),(-162,-549,90),(-170,-550,118),(-194,-551,146),(-204,-553,214),(-208,-553,246),(-198,-550,280),(-172,-525,306)")
r("[(234,-636,218),(224,-632,248),(226,-608,288),(238,-552,318)","[(234,-610,218),(224,-606,248),(226,-585,288),(238,-538,318)")
open('engineparts.py','w',encoding='utf8',newline='').write(s)
s=open('beltparts.py',encoding='utf8',newline='').read()
# hooks: rear face 91.6 mm behind the end of the pulley (alternator200_side.png, 141 px at the pulley's 94 px = 61 mm), 29 mm thick; 110 mm apart, since they stand farther from the camera than the pulley
r("[(47+12.4*cos(q)","[(55+12.4*cos(q)");r("(18,-63),(30,-68)","(22,-63),(36,-68)");r("(47-5.9*cos(q)","(55-5.9*cos(q)");r("(62.5,-46),(63.5,-28),(44,-48)","(68.5,-46),(66,-28),(46,-48)")
r("loopz(L),18,f.at(0,0,-42)","loopz(L),29,f.at(0,0,-58.4)");r("f.at(s*47,-78,-24)","f.at(s*55,-78,-29.4)");r("f(s*47,-78,-24),[(0,-20),(5,-20)","f(s*55,-78,-29.4),[(0,-29),(5,-29)")
open('beltparts.py','w',encoding='utf8',newline='').write(s)
s=open('intakeparts.py',encoding='utf8',newline='').read()
r("P=[(-140,-462,272),(-135.5,-461,288),(-126,-459.5,303),(-113,-458,316),(-98,-457,328),(-80,-457,342),(-52,-457,350),(0,-457,351),(52,-457,350),(77,-456,339),(93,-455,316),(101,-455,294),(112,-461,278),(127,-470,271)]","P=[(-140,-462,272),(-135.5,-461,288),(-126,-458,303),(-114,-450,316),(-102,-430,328),(-86,-406,342),(-60,-393,350),(0,-390.4,351),(60,-393,350),(82,-406,339),(96,-428,316),(103,-448,294),(112,-460,278),(127,-470,271)]")
r("(x,-459,350)","(x,-392.4,350)")
open('intakeparts.py','w',encoding='utf8',newline='').write(s)
s=open('partfin/V8Drive.py',encoding='utf8',newline='').read()
r("step(-p.y,614,617)*step(-p.y,641,637)","step(66.6-p.y,614,617)*step(66.6-p.y,641,637)");r("np.abs(p.x)-47,p.z-254","np.abs(p.x)-55,p.z-254");r("step(-p.y,590,592)","step(66.6-p.y,644,646)*0")
open('partfin/V8Drive.py','w',encoding='utf8',newline='').write(s)
s=open('cast/v8block.py',encoding='utf8',newline='').read()
r("for x,y in((486,262),(655,262)):a,b=FR(x,y);C.add(cyl((a,-486,b),(a,-458,b),10,1.5),4);C.cut(cyl((a,-492,b),(a,-470,b),4.2,.3),.5)","for a,b in((-55,254),(55,254)):C.add(cyl((a,-491,b),(a,-458,b),11,1.),4);C.cut(cyl((a,-496,b),(a,-470,b),4.2,.3),.5) # the hooks of the alternator lie against these two")
open('cast/v8block.py','w',encoding='utf8',newline='').write(s)
f=json.load(open('V8Drive/R1/fit.json',encoding='utf8'))
for k in('far','loose','facets'):
 for x in f.get(k,[]):x['at'][1]=round(x['at'][1]+.0666,4)
json.dump(f,open('V8Drive/R1/fit.json','w',encoding='utf8'),indent=1)
m=json.load(open('V8Drive/R1/model.json',encoding='utf8'))
for v in m.get('views',{}).values():v[1][1]=round(v[1][1]+.0666,4)
json.dump(m,open('V8Drive/R1/model.json','w',encoding='utf8'),indent=1)
