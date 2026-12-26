"points seen in two or three photos -> place over the coil towers (x, y from the middle, z); one-view points are put on a given height"
exec(open('mfrun.py').read().split('PAIR=')[0])
def tri(**k):
 M=np.zeros((3,3));b=np.zeros(3);L=[]
 for v,q in k.items():C,d=rays(v,'%f,%f'%q);d=d[0];W=np.eye(3)-np.outer(d,d);M+=W;b+=W@C;L.append((C,d))
 X=np.linalg.solve(M,b);return X,[round(float(np.linalg.norm(np.cross(X-C,d))),1) for C,d in L]
def on(v,q,z=None,x=None,y=None):
 C,d=rays(v,'%f,%f'%q);d=d[0];i,w=(2,z) if z is not None else (0,x) if x is not None else (1,y);return C+d*(w-C[i])/d[i]
if __name__=='__main__':
 S=lambda **k:k
 T=dict(hosetop=S(A=(232.5,61),B=(184,134),C=(920,552.5)),post9=S(A=(489,78),B=(336,134.5),C=(745.6,510)),post10=S(A=(305.5,156),B=(219,196),C=(859,461)),L3=S(A=(199,91),C=(929,623)),tab1=S(A=(445,57.5),B=(327.5,113),C=(817,624)),
 xpostL=S(A=(385.5,623),B=(236,526),C=(764,125)),xpostR=S(A=(692,629),B=(429.5,515),C=(589,130)),temp=S(A=(283,749),B=(180,610),C=(805,96)),earF=S(A=(172,850),B=(121,676)),cup=S(A=(847,784),B=(530,608),C=(497,90)),big=S(A=(755,705),B=(480,558),C=(545,130)),ear1=S(A=(757,753),B=(473,592),C=(546,100)),ear2=S(A=(928,799),B=(583,612),C=(448,80)),
 mr2=S(A=(628,234.5),B=(413.5,240)),mr3=S(A=(453.5,342),B=(294,326)))
 for n,k in T.items():X,e=tri(**k);print(n,X.round(1),'miss',e)
 for n,v,q in(('lip A outer','A',(450,610)),('lip A inner','A',(450,592)),('lip C outer','C',(710,143)),('lip C seam','C',(710,157))):print(n,*[ (z,on(v,q,z=z)[1].round(1)) for z in(-10,0,10,20,30,40)])
 for n,v,q in(('nose bottom L','A',(437,814)),('nose bottom R','A',(700,790)),('noseB','B',(350,601))):print(n,on(v,q,z=-60).round(1),on(v,q,z=-90).round(1))
 for n,q in(('tab2',(558,610)),('tab3',(770.5,592)),('rear box corner',(640,648)),('rear box corner2',(720,650)),('blk1',(855,570)),('blk2',(858,622)),('blk3',(945,625)),('blk4',(925,645)),('rearear',(481,655)),('rearear out',(480,682)),('rearear corner',(522,640))):print(n,on('C',q,z=-13).round(1),on('C',q,z=-34).round(1))
