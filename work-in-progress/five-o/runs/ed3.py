exec(open('@TEMP@/ed1.py',encoding='utf8').read().split("ed(V+'partfin.py'")[0])
t=open(V+'gearbox.py',encoding='utf8',newline='').read();i=t.index(" k=f(-92,22,34);c1=A(k[0]+4,122,k[2]-4)");j=t.index("def lines():");print(repr(t[j-40:j]))
new=''' k=f(-92,22,34);b=Fr((0,82,-118),(0,1,0),(0,0,1))
 # cable bracket traced from its photo (single/gear_cable_bracket.png six times enlarged, .107 mm a pixel): strap with two round lobes on the bell, a neck under it, a plate folded in below the cable, a lip at its front end that holds the cable
 uv=lambda *P:np.array([(-29+(x-180)*.107,-3-(y-250)*.107) for x,y in P])
 slab('cableplate','bracketblack',rounded(uv((62,170),(120,132),(745,48),(875,62),(897,160),(868,262),(745,268),(655,268),(112,385),(68,290)),[7,5,8,8,7,8,5,3,3,8],2),5,b.at(0,0,197),b=1)
 box('cablefoot0','castalu',b(-29,-4,176),20,20,22,4,x=b.x,y=b.y,upto=1);box('cablefoot1','castalu',b(38,5,140),20,20,58,4,x=b.x,y=b.y,edge=2 if lod<1 else 0,n=2 if lod<1 else 1,low=True)
 for j,a_ in enumerate(((-29,-3),(38,5))):bolt(f'cablebolt{j}',b.at(*a_,202),10,7,True,'boltzinc',0)
 p0,p1=uv((255,505),(590,420));e_=unit(b(*p1,0)-b(*p0,0));w_=np.cross(b.z,e_);h_=unit(w_*cos(.70)+b.z*sin(.70));o_=b(*p0,193.);g_=Fr(o_,e_,h_);dn=lambda P:np.stack([((b(*q,193.)-o_)@e_,((b(*q,193.)-o_)@w_)/cos(.70)) for q in P])
 with part('cablefold',3):
  pass
 slab('cablefold','bracketblack',rounded(dn(uv((255,500),(590,415),(760,385),(803,520),(395,800),(190,935),(160,650),(272,640)))[::-1],[2,2,4,4,8,4,3,4],1),3.5,g_,b=.8)
 slab('cableneck','bracketblack',rounded(uv((285,322),(640,247),(716,320),(592,384),(590,424),(255,512),(190,400)),[2,2,4,4,2,2,4],1),3.5,b.at(0,0,192.8),b=.8 if lod<1 else 0,upto=2)
 a0,a1=[g_(*q,0) for q in dn(uv((163,665),(188,925)))];l_=unit(a1-a0);n_=np.cross(e_,l_);n_=unit(-g_.z-l_*(-g_.z@l_));L_=float(np.linalg.norm(a1-a0));q_=Fr(a0,l_,n_);c1=q_(L_*.5,21,0)
 slab('cablelip','bracketblack',rounded([(0,0),(L_,0),(L_-3,40),(3,40)],[2,2,8,8],2),3.5,q_,b=.8 if lod<1 else 0,upto=2)
 for j in(0,1):
  m0,m1=[g_(*q,3.2) for q in dn(uv(*(((395,560),(300,745)),((585,480),(520,640)))[j]))];r_=unit(m1-m0);slab(f'cablerib{j}','bracketblack',rounded([(0,-3.4),(float(np.linalg.norm(m1-m0)),-3.4),(float(np.linalg.norm(m1-m0)),3.4),(0,3.4)],[3.3]*4,1),2.2,Fr(m0,r_,np.cross(g_.z,r_)),b=1.,upto=0)
 d_=unit(c1-k);tube('cableend','plugsteel',[k+d_*4,k+d_*20],5,n=8,k=4,upto=2);tube('cablebellows','cableblack',[k+d_*17,c1-d_*10],15,n=14,k=20,ribs=(9,.24),upto=3);disc('cableferrule','plasticdark',c1-d_*12,[(13,-2),(13,8),(17,9),(17,24),(0,24)],d_,18,upto=2)
 tube('shiftcable','cableblack',[c1+d_*8,c1+d_*26,c1+d_*44+A(22,0,4),A(252,18,-120),A(268,40,-40),A(276,54,60),A(268,92,140)],7,n=8,k=14)
'''.replace(" with part('cablefold',3):\n  pass\n","").replace('\n','\r\n' if '\r\n' in t else '\n')
old=t[i:j];assert "xb=" in old;xb=old[old.index("xb="):].splitlines()[0];print(xb);rest=t[j:]
new+=" "+xb+('\r\n' if '\r\n' in t else '\n') if t[j:].split('def ')[1].count('xb') else ''
open(V+'gearbox.py','w',encoding='utf8',newline='').write(t[:i]+new+t[j:])
ed(V+'gearlists.py',("['cableplate','cablefoot*','cablebolt*','cablefold','cablegusset']","['cableplate','cablefoot*','cablebolt*','cablefold','cableneck','cablelip','cablerib*']"),("'folded plate, two bolts into the bell'","'strap with two lobes on two bolts into the bell, plate folded in under the cable, lip at its front end that holds the cable'"))
import json
f=V+'partfin/AutoGearbox.json';s=open(f,encoding='utf8').read();assert s.count('"cablegusset"')==1;s=s.replace('"cablegusset"','"cableneck"');open(f,'w',encoding='utf8').write(s)
f=V+'AutoGearbox/R1/pieces.json';J=json.load(open(f,encoding='utf8'));D=J.get('pieces',J);print(D['cablegusset']);g=D.pop('cablegusset')
print(json.dumps(D['cablefold']))
