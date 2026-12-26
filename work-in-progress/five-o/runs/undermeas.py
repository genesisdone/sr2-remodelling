import re
s=open('undercam.py').read().replace("(None,.95,1.1,1.3)","(1.0,1.2)").replace("((171,443,-166),(551,216),2),((-171,443,-166),(765,232),2),","");s=s.replace("np.save('undercam.npy',q)","pass")
s+='''
 c=q[4:7]*1000;r=R.from_rotvec(q[1:4]).as_matrix()
 def at(u,v,zc): # point of the picture on the plane z=zc (car), engine origin set so that the wheels stand at -1456.5
  d=np.array([(u-605.5)/(q[0]*1000),(v-454)/(q[0]*1000),1.])@r;k=(zc-414-c[2])/d[2];p=c+d*k;return [round(p[0]),round(p[1]-1456.5-q[7]*1000)]
 for n,u,v,zs in(('tongue stud L',650,205,(270,290)),('tongue stud R',702,206,(270,290)),('tongue tip',680,232,(270,290)),('gear beam front edge x400',300,162,(265,)),('gear beam rear edge x300',330,72,(265,)),('gear beam mid rear',620,70,(290,)),('gear beam hole',343,117,(270,)),('hole R',985,160,(270,)),
  ('engine xmember lens L',477,628,(180,220,260)),('lens R',716,630,(180,220,260)),('foot L low edge',452,690,(180,220,260)),('beam front edge mid',590,662,(200,260)),('beam rear edge mid',590,615,(200,260)),('mount stud L',362,590,(200,260)),('mount stud R',799,590,(200,260)),('rack bar mid',560,690,(200,260)),('lower arm rear bush L',336,425,(230,280)),('R',873,437,(230,280)),('ball joint L',222,643,(150,200)),('R',940,650,(150,200)),('sump front',597,615,(200,)),('radiator hose cooler',560,762,(250,)),('bumper low edge',540,872,(200,)),('cat L front',425,360,(260,)),('cat L rear',435,175,(260,)),('cat R rear',885,200,(260,)),('cat L width a',363,270,(230,)),('b',503,270,(230,))):print(n,[(zz,at(u,v,zz)) for zz in zs])
'''
open('undermeas_.py','w').write(s)
