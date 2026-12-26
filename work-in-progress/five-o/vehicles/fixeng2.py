exec(open('fixeng.py',encoding='utf8').read().split("ed('engineparts.py'")[0])
import json,re
from PIL import Image
S='@PHOTOS@/single/';J=json.load(open(S+'single.json'))
i=Image.open(J['engineblock_left']['file']).convert('RGB').crop((235,40,345,215));i.save(S+'belt_side.png');J['belt_side']=dict(file=S+'belt_side.png',source=J['engineblock_left']['source'],shows='ribbed belt on the pulleys at the front of the engine, seen from the side',size=list(i.size));json.dump(J,open(S+'single.json','w'),indent=1)
# alternator back after alternator2.png (1.15 mm a pixel, middle at 115,92)
s=open('engineparts.py',encoding='utf8').read()
a=s.index("q=rounded([(-19,-15),(19,-15),(19,15),(-19,15)],[3]*4,3);g=b.at(-16,38,0,.35);solid('altreg'");b_=s.index(" # four long screws through both shells")
new='''q=rounded(np.array([(3,16),(26,9),(36,-18),(56,-26),(66,2),(62,34),(50,53),(6,54)],float),[4,6,5,8,8,10,8,6],3 if lod<1 else 1);g=b.at(0,0,0);solid('altreg','plasticgrey',g,[(q,-6),(q,7),(inset(q,1.5) if lod<1 else q*.98,8.5)],2)
 if lod<2:
  box('altplug','plasticdark',g(49,-4,10),20,34,9,3,x=g.x,y=g.y,n=1,upto=1);w=ring(26,30,4,2);solid('altregcap','plasticgrey',g.at(32,33,8),[(w,-1),(w,2.4),(w*.93,3.4)],1)
  for j,(x,y) in enumerate(((11,49),(-7,22),(36,-14),(57,-19))):lug(f'altregboss{j}','altcase',g.at(x,y,0),5.5,9.,10,1,shut=True);bolt(f'altregscrew{j}',g.at(x,y,9.),7,4,False,'boltzinc',0,8)
  q=ring(17,32,8,3);solid('altcap','altcase',b.at(-31,-50,0,-.25),[(q,-6),(q,6),(q*.9,8)],1);lug('altstud','altcase',b.at(-34,6,0),8.,7.,12,1,shut=True)
 p=b.at(17,-52,0);disc('altboot','bootred',p.o,[(0,-6),(17,-6),(17,8),(15,13),(9,16),(0,17)],p.z,18,upto=2)
 if lod<2:
  tube('altspout','bootred',[p(3,-4,8),p(14,-17,9),p(30,-36,11)],8.,n=8,k=5,upto=1);disc('altspoutring','bootred',p(19,-23,9.7),[(8,-3),(9.6,-2),(9.6,2),(8,3)],unit(p(30,-36,11)-p(14,-17,9)),10,upto=0);disc('altpost','brass',p(30,-36,11),[(3,-2),(3,9),(0,9)],unit(p(30,-36,11)-p(14,-17,9)),8,upto=0)
'''
s=s[:a]+new+s[b_:];open('engineparts.py','w',encoding='utf8').write(s);compile(s,'e','exec')
s=open('drivetrain.py',encoding='utf8').read()
s=s.replace("extr('block','castalu'","extr('block','blockiron'").replace("extr('blockflange','castalu'","extr('blockflange','blockiron'").replace("extr(f'webb{n}{j}','castalu'","extr(f'webb{n}{j}','blockiron'").replace("lofted(f'head{n}','castalu'","lofted(f'head{n}','headalu'");open('drivetrain.py','w',encoding='utf8').write(s)
s=open('engineparts.py',encoding='utf8').read()
s=s.replace("disc('altwind','copper'","disc('altwind','wound'").replace("lug(f'sidepad{n}{j}','castiron'","lug(f'sidepad{n}{j}','blockiron'").replace("slab(f'headpad{n}{j}','castalu'","slab(f'headpad{n}{j}','headalu'").replace("B(s,a,86,300)","B(s,a,90,300)");open('engineparts.py','w',encoding='utf8').write(s)
s=open('enginepaint.py',encoding='utf8').read().replace("('ULTOR',28,14.5,6.),('5W-20',28,45,5.6)","('ENGINE',28,14.5,6.4),('OIL',28,45,7.)");open('enginepaint.py','w',encoding='utf8').write(s)
ed('enginelists.py',[
("'enginefront',F,sz('belt',mm=[455,None],tol=.15)","'belt_side',L,sz('belt',mm=[21.4,None],tol=.1)"),
("sz('idler_n','idler',wide=.38,tol=.3)","sz(['idler_n','idler_n_hex'],'idler',wide=.27,tol=.25)"),
("sz('pumpnose',mm=[92,None],tol=.3)","sz('pumpnose','pump',wide=.27,tol=.2)"),
("'alternator0',F,sz('althub','alternator',wide=.16,tol=.4)","'alternator0',F,sz('altpulley','altband',wide=.42,tol=.3)"),
("[sz('altreg',mm=[62,None],tol=.35)],level=[lv('altregscrew*','altreg*',3,'screw heads stand on the bosses',4),lv('altreg','altrear',12,'flat body on the end cover',12)]","[sz('altreg',mm=[66,82],tol=.15)],level=[lv('altregscrew*','altregboss*',4,'screw heads stand on the bosses',2),lv('altregboss*','altreg',1,'bosses end nearly level with the black body',3),lv('altreg','altrear',9,'flat body on the end cover',4),lv('altregboss*','altrear',9,'bosses as tall as the body',4),lv('altregcap','altreg',3,'raised field on the body',2),lv('altreg','altdome',-4,'round bearing cap stands a little higher',5),lv('altregboss*','altdome',-4,'round bearing cap stands a little higher',5)]"),
("[sz('altboot',mm=[24,24],tol=.6)],level=[lv('altplug','altregboss*',4,'plug stands out beside the screw',14),lv('altboot','altcap',2,'cap over the stud',14)]","[sz('altboot',mm=[37,37],tol=.15)],level=[lv('altplug','altreg',5,'socket stands a little out of the regulator',3),lv('altplug','altregboss*',5,'socket a little higher than the screw bosses',4),lv('altboot','altrear',16,'red cap stands on the end cover',5),lv('altboot','altspout',0,'spout leaves the cap level',4),lv('altpost','altspout',-4,'bare end thinner than the rubber',4),lv('altcap','altrear',8,'cast hump on the end cover',3),lv('altspoutring','altspout',2,'raised ring round the spout',2)]"),
("[sz('drainplug_hex','drainseal',wide=.75,high=.75,tol=.25)],level=[lv('drainplug','drainseal',2,'collar presses on the ring',2)]","[sz('drainplug_hex','drainplug',wide=.8,tol=.2)],level=[lv('drainplug','drainseal',1.5,'collar presses on the ring',1.5),lv('drainplug_hex','drainplug',8,'hexagon stands on its collar',2.5),lv('drainseal','pan',3,'ring lies on the sump',2)]"),
("into the back of the sump with a sealing ring','oil_drain_plug0',R","into the side of the sump with a sealing ring','oil_drain_plug0',L"),
("'crankshaft_position_sensor0',L","'crankshaft_position_sensor0',[-.6,0,-.8]"),("'camshaft_position_sensor0',L","'camshaft_position_sensor0',[.8,0,-.6]"),
("sz('solenoid','starter',wide=.6,high=.62,tol=.25)","sz('solenoid',['starter','startercap'],wide=.67,high=.6,tol=.2)"),
("sz('injector00',mm=[24,66],tol=.3)","sz('injector00',mm=[24,None],tol=.3)"),
("TOP=[-.707,0,.707]","TOP=[.707,0,.707]"),
("'engineblock_left',L,[sz('plug00',mm=[44,44],tol=.15)],level=[","'engineblock_left',L,[sz('plug00',mm=[44,44],tol=.15)],box=[300,160,560,250],level=["),
("lv('web*','block',5,'low upright webs',5)","lv('web*','block',14,'upright webs at the skirt, partly behind the filter',8)"),
])
