"""Old dull galvanized steel in the old picture's dark warm grey: zinc flakes, soft clouds, a rubbed top rail, brown only at the welds and the feet. See guide/paint.md."""
from painter import *
from math import pi
ga=lambda a,b:np.exp(-(a/b)**2)
def full(p,c):return np.broadcast_to(np.array(c,'f'),(*p.shape,3)).copy()
def soft(seed,u,v):
 "Soft random field, u and v already divided by the size wanted."
 t=np.pad(np.random.default_rng(seed).standard_normal((512,512),dtype='f'),8,'wrap');t=cv.GaussianBlur(t,(0,0),1.1)[8:-8,8:-8];t=np.pad(t/t.std(),(0,1),'wrap');return cv.remap(t,np.float32((u*2+256)%512),np.float32((v*2+256)%512),cv.INTER_LINEAR)
def grain(p,seed,mm):
 "Laid out by real position so it runs on from piece to piece."
 o=np.zeros(p.shape,'f')
 for ax in range(3):a,b=[(p.y,p.z),(p.x,p.z),(p.x,p.y)][ax];o+=np.abs(p.N[...,ax])*soft(seed,a/mm,b/mm)
 return o
def folds(p,H):
 "Relief of a height field in millimetres."
 gy,gx=np.gradient(cv.GaussianBlur(H.astype('f'),(0,0),.6));return np.stack([-gx,gy],-1)*p.s
LX,LOW,HZ=1756.,213.,922.
BARS=(-1302.,-723.,2.,727.,1306.)
def joint(p):
 "Distance to the nearest weld, in mm."
 d=np.full(p.shape,1e4,'f')
 for x in BARS:
  for z in(LOW+17,HZ-55):d=np.minimum(d,np.sqrt((p.x-x)**2+p.y**2+(p.z-z)**2)-17)
 for s in(-1,1):d=np.minimum(d,np.sqrt((p.x-s*1724)**2+p.y**2+(p.z-LOW)**2)-17)
 return np.maximum(d,0)
def steel(p,w):
 G=[grain(p,i,g) for i,g in((3,420),(5,130),(7,42),(9,12),(11,4.5),(12,1.9),(13,.9))]
 sp=.55*np.round(1.5*G[4])/1.5+.45*G[5];fl=step(G[5]+.6*G[6],1.3,1.9) # fine zinc speckle with single bright flecks, as on g11-pf-weldhole
 c=full(p,(95,94,87))*(1+.05*sp+.035*G[6]+.03*G[3]+.02*G[2]+.025*G[1]+.02*G[0])[...,None]
 c=mix(c,.28*fl,(140,140,133));H=.010*G[3]+.014*G[4]+.014*G[5]+.02*G[2];r=.56+.035*sp+.03*G[2]+.02*G[4];m=np.full(p.shape,.12,'f');s=folds(p,H)+.45*p.slope('Plastic004',2.,8.,3)
 if not w:return c,r,m,.5+.04*H,s
 p.ao=np.maximum(p.ao,.5)
 k=step(G[1]+.6*G[2]+.25*G[3],.6,1.9);c=mix(c,.12*k,(114,113,105));r=r+.05*k # pale dull zinc
 k=step(-G[1]+.6*G[2]+.4*G[0],.6,2.);c=mix(c,.10*k,(66,65,59));r=r+.03*k # darker clouds
 sc=step(soft(31,p.u/60.,p.v/1.1)+.5*G[2],1.9,2.4)+step(soft(32,p.u/1.1,p.v/60.)+.5*G[2],1.9,2.4);c=mix(c,.35*sat(sc),(136,135,128));r=r-.08*sat(sc) # rub marks
 k=step(G[4]+.6*G[2]+.5*G[5],2.6,3.1);c=mix(c,.6*k,(98,64,42));m=m*(1-.7*k);r=r+.14*k # freckles of rust
 up=sat(p.N[...,2])*step(p.z,880,930);k=up*step(G[1]+.5*G[2]+.3*G[3],-.8,1.2);c=mix(c,.18*k,(126,125,118));r=r-.05*k # rubbed by hands
 d=joint(p);k=ga(d,13)*(.75+.25*G[3]);c=mix(c,.5*sat(k),(54,47,40));r=r+.12*sat(k);m=m*(1-.5*sat(k)) # burnt zinc
 k=ga(d,20)*step(G[2]+.7*G[3]+.3*G[4],.5,1.6);c=mix(c,.6*k,(80,55,37));m=m*(1-.7*k);r=r+.12*k
 f=np.maximum(p.z,0);k=step(75-f+22*G[2]+10*G[3],0,75);c=mix(c,.45*k,(62,51,41));m=m*(1-.5*k);r=r+.14*k # damp foot
 q=soil(p);q.dust=.4*q.dust;q.grime=.7*q.grime
 return dirt(p,q,c,sat(np.clip(r,.3,.95)),sat(m),.5+.04*H,s,grime=(56,54,48),dust=(118,115,106))
def weld(p,w):
 "Rippled bead, a bit darker than the tubes."
 a=np.where(np.abs(p.x)>1600,np.arctan2(p.y,p.z-LOW),0);e=np.array(BARS)[np.abs(np.median(p.x)-np.array(BARS)).argmin()]
 if np.abs(np.median(p.x))<1600:a=np.arctan2(p.y,p.x-e)
 G2,G3,G4=grain(p,21,24),grain(p,22,6),grain(p,23,2.4);H=.07*np.cos(a*24+.9*G3)+.06*G3+.03*G4;c=full(p,(80,76,68))*(1+.07*G2+.04*G3+.10*H)[...,None];r=.56+.04*G3;m=np.full(p.shape,.12,'f');s=folds(p,H)
 if not w:return c,r,m,.5+.04*H,s
 p.ao=np.maximum(p.ao,.5);k=step(G2+.5*G3,.3,1.5);c=mix(c,.5*k,(80,56,38));m=m*(1-.6*k);r=r+.12*k
 q=soil(p);q.dust=.3*q.dust;q.grime=.6*q.grime;return dirt(p,q,c,sat(np.clip(r,.3,.95)),sat(m),.5+.04*H,s,grime=(42,38,33),dust=(118,115,106))
if __name__=='__main__':run(globals())
