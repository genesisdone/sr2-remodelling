import re
def sub(f,*P):
 s=open(f,encoding='utf8',newline='').read()
 for a,b in P:
  assert s.count(a)==1,(f,s.count(a),a[:80]);s=s.replace(a,b)
 open(f,'w',encoding='utf8',newline='').write(s)
def cut(f,a,b,new):
 s=open(f,encoding='utf8',newline='').read();i=s.index(a);j=s.index(b,i);assert s.count(a)==1;open(f,'w',encoding='utf8',newline='').write(s[:i]+new+s[j:])
cut('enginetop.py',' f,d=coilframe(s,j);L=loopz(',' if lod<3:\n  q=L',""" f,d=coilframe(s,j);L=loopz(drop(20.5,(1.5,-24.),5.,(12,10,7,6)[lod]));castpart(f'coil{n}{j}','plastic',f'coilbody{int(s>0)}',place=lambda P:f(P[:,0],P[:,1],P[:,2])) # can, shoulder, ear with its web and plug housing are one moulding: cast/sensors.py
""")
cut('enginetop.py'," if lod<3:slab(f'coilear{n}{j}'"," bolt(f'coilbolt{n}{j}'","")
sub('enginetop.py',("True,'boltzinc',0,12);y=np.cross(d,f.x)\n socket(f'coilsocket{n}{j}','plastic',Fr(f(0,-13,10),f.x,y),19,15,44,2.4,11)","True,'boltzinc',0,12)"),("q=L[:-1]*(.892 if lod<1 else .925)","q=L[:-1]*(.905 if lod<1 else .925)"))
cut('engineparts.py',"  disc(n,'plastic',f.o,[(a*K,b*K)","disc(n+'bush','boltzinc',f(19*K","  castpart(n,'plastic',n,place=lambda P:f(P[:,0],P[:,1],P[:,2]));")
sub('engineparts.py',("q=p-f.x*21*K;tube(n+'neck','plastic',[p,p-f.x*15*K,q,q+d*8*K],6.1*K,n=8,k=6,upto=3);g=","q=p-f.x*21*K;g="),("q=p+d*4*K;tube(n+'neck','plastic',[p,q],7.9*K,n=8,k=2,upto=3);g=","q=p+d*4*K;g="),
 ("g=g if g.z@d>0 else Fr(g.o,-g.x,g.y);socket(n+'plug','plastic',g,*(K*v for v in ((17,14,19,2.,9) if not k else (15,13,19,2.,9))),2 if k else 3);box(","g=g if g.z@d>0 else Fr(g.o,-g.x,g.y);box("))
cut('engineparts.py'," q_=[(ring(w,h,r,(3,2,1,1)[lod]),c) for w,h,r,c in(((13,","\nd","")if 0 else None
s=open('engineparts.py',encoding='utf8',newline='').read();i=s.index(" q_=[(ring(w,h,r,(3,2,1,1)[lod]),c) for w,h,r,c in(((13,11.6");j=s.index("n=1,upto=2)",s.index("box('oilsensorkey'"))+len("n=1,upto=2)");s=s[:i]+" castpart('oilsensorbody','plasticwhite','oilsensorbody',place=lambda P:f(P[:,0],P[:,1],P[:,2]+11))"+s[j:];open('engineparts.py','w',encoding='utf8',newline='').write(s)
