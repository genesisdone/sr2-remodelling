import json,re
def sub(f,*P):
 s=open(f,encoding='utf8',newline='').read()
 for a,b in P:
  assert s.count(a)==1,(f,s.count(a),a[:80]);s=s.replace(a,b)
 open(f,'w',encoding='utf8',newline='').write(s)
sub('enginelists.py',("['coil[0-9]*','coiltop*','coilneck*','coilear*','coilsocket*','coilbolt*']","['coil[0-9]*','coiltop*','coilneck*','coilbolt*']"),("'coilneck0*','coilear0*','coilsocket0*','coilbolt0*'","'coilneck0*','coilbolt0*'"),
 ("size=[sz('coilsocket00','coil00',wide=.46,tol=.12),sz('coil00',mm=[None,41],tol=.12)],",""),("lv('coil[0-9]*','coilsocket*',4,'can a little higher than its socket',12),lv('coil[0-9]*','coilear*',27,'ear low on the side of the can',9),lv('coilbolt*','coilear*',7,'screw head on the ear',4)","lv('coilbolt*','coil[0-9]*',7,'screw head on the ear',4)"),
 ("('socket on the nose of the can','coilsocket*'),('flat ear with the screw','coilear*')","('plug housing with its latch block on the nose of the can','coil[0-9]*'),('flat ear with the screw and a sloping web','coil[0-9]*')"),
 ("[sz('cranksensorplug',mm=[17,17],tol=.45)],",""),("[sz('camsensorplug',mm=[17,17],tol=.45)],",""),
 ("lv('cranksensorplug','cranksensorneck',2.5,'socket a little wider than the neck',4),lv('cranksensorear','cranksensor',0,'ear and collar are one moulding',6),lv('cranksensorneck','cranksensor',-2,'neck grows out of the collar',6),lv('cranksensorconnector','cranksensorplug',-1.3","lv('cranksensorconnector','cranksensor',-1.3"),
 ("lv('cranksensorbush','cranksensorear',-3,","lv('cranksensorbush','cranksensor',0,"),("lv('camsensorear','camsensor',0,'ear and collar are one moulding',6),lv('camsensorneck','camsensor',-2,'neck grows out of the collar',6),",""),("lv('camsensorbush','camsensorear',-3,","lv('camsensorbush','camsensor',0,"),
 ("('flat ear with a metal bush across the stem','cranksensorear'),('socket at the end, straight on along the stem','cranksensorplug')","('flat ear with a metal bush across the stem','cranksensorbush'),('arm that bends up to the plug housing with its latch rails','cranksensor')"),
 ("('flat ear with a metal bush across the stem','camsensorear'),('socket at the end, straight on along the stem','camsensorplug')","('flat ear with a metal bush across the stem','camsensorbush'),('plug housing straight on along the stem, latch rails on the side away from the ear','camsensor')"),
 ("[sz('oilsensor',mm=[26,24],tol=.12),sz('oilsensorbody','oilsensor',wide=.61,tol=.2)],",""),("('white plastic body with a rib','oilsensorbody'),('rib that finds the plug','oilsensorkey')","('white plastic housing with an open mouth','oilsensorbody'),('raised rail with two grooves that finds the plug','oilsensorbody')"),
 ("sz('timing',mm=[536,None],tol=.12)","sz('timing',mm=[660,None],tol=.04)"))
sub('partforms.py',("('coilear*',20,'round end of the ear')","('coil[0-9]*',18,'round end of the ear')"),("(.254,('cranksensorear',22,","(.254,('cranksensor',22,"),("('cranksensorplug',7,","('cranksensor',7,"),("(.183,('camsensorear',30,","(.183,('camsensor',30,"),("('camsensorplug',9,","('camsensor',9,"))
s=open('partforms.py',encoding='utf8').read()
P=json.load(open('partphotos.json',encoding='utf8'));E=P['V8Engine']
E['ignition coils']['pieces']=['coil00','coiltop00'];E['crankshaft position sensor']['pieces']=['cranksensor','cranksensorbush'];E['camshaft position sensor']['pieces']=['camsensor','camsensorbush'];P['V8Block']['engine mounts']['pieces']=['mountbody0','mountrubber0*','mountstud0']
json.dump(P,open('partphotos.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
C=json.load(open('clash.json',encoding='utf8'))
def ren(o):
 if isinstance(o,dict):return {ren(k):ren(v) for k,v in o.items()}
 if isinstance(o,list):return [ren(v) for v in o]
 return o.replace('coilsocket*','coil[0-9]*') if isinstance(o,str) else o
json.dump(ren(C),open('clash.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
for m,k in(('V8Block','oilsensorkey*'),('V8Engine','coilsocket*')):
 f=m+'/R1/fit.json';F=json.load(open(f,encoding='utf8'))
 for g,v in F.items():
  if isinstance(v,dict) and k in v:
   print(m,g,k,v[k][:120]);w=v.pop(k)
   if k=='coilsocket*':v['coil[0-9]*']=w
 json.dump(F,open(f,'w',encoding='utf8'),indent=1,ensure_ascii=False)
