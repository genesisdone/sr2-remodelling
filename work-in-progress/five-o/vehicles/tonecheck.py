"""tonecheck.py NAME group|own : colour and skin of the same surface in the photo and on the part, from patches picked in both pictures (x0 y0 x1 y1 of the 900 pictures; view 0 or 1).
colour = distance in Lab; skin = how busy the surface is (spread of what is finer than 1/60 of the picture, in % of its brightness)."""
import sys,json,numpy as np,cv2 as cv
P=json.load(open(sys.argv[1]+'/R1/tones.json'))
def look(i,b):
 a=i[b[1]:b[3],b[0]:b[2]];L=cv.cvtColor(np.float32(a)/255,cv.COLOR_BGR2LAB);g=cv.cvtColor(a,cv.COLOR_BGR2GRAY).astype('f');f=g-cv.GaussianBlur(g,(0,0),7);return np.median(L.reshape(-1,3),0),100*np.std(f)/(np.mean(g)+18)
R=[]
for k in sys.argv[2:]:
 t=[]
 for q in P:
  i=cv.imread(f'{sys.argv[1]}/R1/proof/{"tex_group" if k=="group" else "tex"}/{q["file"]}.jpg');a,s=look(i,q['photo']);x=910*(1+q['view']);b=q['own'];c,u=look(i,[b[0]+x,b[1],b[2]+x,b[3]]);d=float(np.linalg.norm(a-c));t.append((d,max(s,u)/max(min(s,u),.4)));print(f"{k:6}{q['name']:34} colour off {d:5.1f}  (L {a[0]:.0f}/{c[0]:.0f})  skin photo {s:4.1f} part {u:4.1f}")
 t=np.array(t);print(k,'mean colour off',t[:,0].mean().round(1),' mean skin factor',t[:,1].mean().round(2))
