import json
from PIL import Image
S='@PHOTOS@/single/';J=json.load(open(S+'single.json',encoding='utf8'))
for k,p,b,w in(('alternator200_grille','alternator200_back',(150,125,285,250),'close-up of the regulator grille from behind'),('alternator200_boot','alternator200_back',(85,0,155,130),'close-up of the cable boot and its threaded post from behind'),('alternator200_hooks','alternator200_front',(40,235,315,357),'close-up of the two hooks from the front')):
 i=Image.open(S+p+'.png').convert('RGB').crop(b);i=i.resize((i.width*3,i.height*3),3);i.save(S+k+'.png');J[k]=dict(file=S+k+'.png',source=J[p]['source'],shows=w,size=list(i.size))
json.dump(J,open(S+'single.json','w',encoding='utf8'),indent=1)
s=open('enginelists.py',encoding='utf8').read()
def r(a,b,n=1):
 global s
 if s.count(a)!=n:print(s.count(a),a[:70])
 s=s.replace(a,b)
r("ten bright bars over the regulator','alternator200_back'","ten bright bars over the regulator','alternator200_grille'")
r("straight up for the cable eye','alternator200_back'","straight up for the cable eye','alternator200_boot'")
r("two open hooks below round the long bolts','alternator200_front'","two open hooks below round the long bolts','alternator200_hooks'")
r("[sz('altear[01]',mm=[158,None],tol=.06),sz('altfoot*','altear[01]',wide=.78,tol=.1)]","[sz('altfoot*',mm=[119,None],tol=.08),sz('altarch','altfoot*',wide=.67,tol=.2)]")
r("[sz('altshell','altear*',wide=.88,tol=.12)]","[sz('altshell','altear*',wide=.88,tol=.12),sz('altseat2',mm=[18,18],tol=.25)]")
r("[sz('altcup','altboot',wide=.9,tol=.12)]","[sz('altcup','altboot',wide=.9,tol=.12),sz('altpost','altcup',wide=.29,tol=.2)]")
r("('three pins','altpin*')]","('three pins','altpin*')],level=[lv('altplug','altrear',6,'socket stands over the plate',10),lv('altplugkey','altplug',-8,'tongue sunk in the socket',7)]")
r("[sz('altplug',mm=[27,20],tol=.3)]","[sz('altplug',mm=[27,None],tol=.3),sz('altplugkey','altplug',wide=.55,tol=.3)]")
r("[sz('templug','tempsensor_hex',wide=.8,tol=.5)]","[sz('templug','tempsensor_hex',wide=.8,tol=.5),sz('tempsensor_hex',mm=[20,20],tol=.5)],level=[lv('tempsensor_hex','tempboss',5,'body screwed into the boss',5),lv('templug','tempsensor_hex',14,'socket stands on the body',12)]")
r("[sz('neck','neckdome',high=.72,tol=.2)]","[sz('neck','neckdome',high=.72,tol=.2),sz('neck','neckflange',wide=.95,tol=.3)]")
r("[sz('cablebracket','cablebracket',wide=1,tol=.1)]","[sz('cablebracket',mm=[270,None],tol=.12),sz('cablegutter','cablebracket',wide=.32,tol=.2)]")
r("[sz('regulator','regulator',wide=1,tol=.2)]","[sz('regulator',mm=[36,68],tol=.15),sz('regnozzle','regulator',wide=.3,tol=.5)],level=[lv('regulator','regbody',2,'body stands on the other side of the plate',4)]")
open('enginelists.py','w',encoding='utf8').write(s)
