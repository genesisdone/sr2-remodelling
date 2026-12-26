"""Ward: 4 oz white specimen bottle with a write-on label, a pen number on the cap and a strip of clear tape over it. Millimetres, origin in the middle of the foot, label toward +x as the green block in the game.
Outer size and taper from the game mesh; neck, cap and label from the photographed white HDPE bottles and the maker's formalin sheet."""
exec(compile((K/"steel_file.py").read_text(encoding="utf8"),"steel_file.py","exec"))
exec(compile((K/"vessel.py").read_text(encoding="utf8"),"vessel.py","exec"))
PROF=[(12,2.6,0),(17.5,2.4,1),(21,0,3),(26,2.2,1),(28.5,8.4,3),(21.9,54,3),(20,60.8,1),(14.6,67.6,2),(10.2,74.4,3),(10.2,75.3,1),(12.6,76,1),(10.2,76.7,1),(10.2,78.3,3)]
def strip():
 "Clear tape: up one side, over the cap, down the other. It lies on the cap ribs and spans the gap above the shoulder."
 o=(0,.5,.5,.6)[lod];s=[(15.6,66.6),(13.9,71.8),(12.95,75.4),(12.45+o,77.4),(12.35+o,81.2),(11.95+o,90.),(10.9,91.2)];u=np.linspace(-6.35,6.35,5);a=np.radians(35)
 P=[[(k*np.sqrt(r*r-v*v),v,z) for v in u] for k,S_ in((-1,s),(1,s[::-1])) for r,z in S_];P=np.array(P);return np.stack([P[...,0]*cos(a)-P[...,1]*sin(a),P[...,0]*sin(a)+P[...,1]*cos(a),P[...,2]],-1)
def model():
 g=Vessel(PROF,rim=78.3,n=24)
 with part('bottle'):g.skin('wall','hdpe',1.6)
 ribbed('cap',11.6,78,91,60,.7)
 g.wrap('label','form',LAB-81,LAB+81,11,54.6,off=.15,dens=2.6)
 with part('tape',2,face=(0,0,1)):P=strip();sheet('t','tape',P,mat='Clear',even=True,rows=(range(14),(0,2,3,4,6,7,9,10,11,13),(0,2,4,6,7,9,11,13),(0,2,3,5,8,10,11,13))[lod],cols=((0,1,2,3,4),(0,2,4),(0,2,4),(0,2,4))[lod],dens=2.)
LAB=90
