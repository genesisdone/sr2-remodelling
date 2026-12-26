"""python -X utf8 paint.py [sheet names] [clean] [worn]. Police wheel: pursuit tire with raised lettering and cut tread, black steel rim with road salt and brake dust, chrome cap."""
from pathlib import Path
exec(compile((Path.cwd().parents[1]/'carpaint.py').read_text(encoding='utf8'),'carpaint','exec'))
def ringtext(rows,k=8):
 "Strip that runs once round the sidewall, 1728 x 44 mm at radius 272."
 W=1728;im=Image.new('L',(W*k,44*k),0);d=ImageDraw.Draw(im)
 for t,x,y,hh,f in rows:d.text((x*k,y*k),t,font=font(f,int(hh*k*1.36)),fill=255,anchor='mm')
 return np.asarray(im).astype('f')/255
TXT=[('ULTOR',432,18,22,'ariblk.ttf'),('PURSUIT RS',1296,18,20,'ariblk.ttf'),('P225/60R16',864,18,13,'arialbd.ttf'),('97V  M+S',34+1694,18,13,'arialbd.ttf'),('97V  M+S',0,18,13,'arialbd.ttf'),
 ('MAX LOAD 730 kg (1609 LBS)  MAX PRESS 300 kPa (44 PSI)',640,37,4.4,'arialbd.ttf'),('TREADWEAR 260  TRACTION A  TEMPERATURE A',1100,37,4.4,'arialbd.ttf'),('TUBELESS  STEEL BELTED RADIAL',1530,37,4.4,'arialbd.ttf'),('DOT U9KR 4406',210,37,5.,'arialbd.ttf')]
def tyre(p,w):
 c,r,m,h,s=rubberlike(p,0,(37,37,38),.5);x=p.x;R=np.hypot(p.y,p.z);th=np.arctan2(p.z,p.y);sg=np.where(p.N[...,0]>0,-1.,1.);arc=(th*sg)%(2*np.pi)*R;q=soil(p) if w else None
 side=step(np.abs(p.N[...,0]),.45,.62);tread=step(R,318,324);u=((th*sg)%(2*np.pi))/(2*np.pi)
 T=ringtext(TXT);f=min(1.,p.s*1.6/8);T=cv.resize(T,None,fx=f,fy=f,interpolation=cv.INTER_AREA);t=cv.remap(T,np.float32(u*T.shape[1]-.5),np.float32((294-R)/44*T.shape[0]-.5),cv.INTER_LINEAR,borderMode=cv.BORDER_CONSTANT)*side
 h=h+.10*t;c=c*(1+.32*t)[...,None];r=r-.05*t
 R=np.maximum(R,1.);k=(ga(R-300,.7)+ga(R-250,.6)+ga(R-232,.7)+ga(R-228,.6))*side;h=h+.05*k;serr=side*step(R,300,302)*step(R,322,318)*(.5+.5*np.sin(arc/3.2*2*np.pi*300/R));h=h+.03*serr
 # tread: slanted cuts across the ribs, open slots on the shoulders, wear bars
 a=th*330;rib=np.abs(x)<66;cut=lambda ph,sl,pit,wd:step(np.abs(((a+sl*x+ph)%pit)-pit/2),wd,wd*.45);g=(1-side)*step(R,316,320)
 z=np.where(rib,np.maximum(cut(0,.55*1,2*np.pi*330/72,.8)*(np.abs(((x+15)%30)-15)<12.5),0),cut(7,.18,2*np.pi*330/60,2.7))*g*(np.abs(x)<104);h=h-.42*z;c=c*(1-.55*z)[...,None]
 if 'far' in p.key.split('/')[-1]:k=np.max([step(np.abs(x-X),6.5,4.) for X in(-62,-30,0,30,62)],0);c=mix(c,.8*k,(13,13,13));h=h-.3*k;tread=tread*(1-k)
 if w:
  far=cl(p,.5,81);k=tread*(1-z)*sat(.45+.2*far);c=mix(c,.38*k,(92,89,84));r=r+.05*k # scrubbed top of the ribs
  k=side*sat(.40+.16*far+.25*(q.film-.4)+.5*step(R,232,214))*(1-.45*t);c=mix(c,.36*k,(92,82,69));r=r+.08*k # dried road film on the walls
  k=sat(z*(.5+.4*q.film));c=mix(c,.45*k,(104,92,75));k=step(spots(p,33,2.2,.02),0,.4)*g;c=mix(c,.7*k,(140,134,122))
  gg=np.random.default_rng(p.seed)
  for _ in range(5):A0,L_,R0=gg.uniform(0,6.28),gg.uniform(.10,.5),gg.uniform(302,316);d=np.abs((th-A0+np.pi)%(2*np.pi)-np.pi);k=ga(R-R0-1.5*cl(p,2,9),2.6)*step(d,L_,L_*.5)*side*sat(.5+.5*q.cloud);c=mix(c,.5*k,(122,118,110));h=h-.02*k # curb rub
 return c,sat(r),m,sat(h),s
def steelwheel(p,w):
 c,r,m,h,s=mach(p,w,(43,43,44),.42,0.,.8,2.,.20,.0,.16,chip=.45,under=(112,88,68));R=np.hypot(p.y,p.z)
 if w:q=soil(p);k=sat(.26+.12*cl(p,.7,5)+.3*q.film*step(R,150,120)+.5*p.crease+.6*sat(.8-p.ao));c=mix(c,.42*k,(84,73,60));r=r+.18*k
 return c,sat(r),sat(m),h,s
def steelback(p,w):return mach(p,w,(42,42,42),.6,0.,1.,3.,.5,.15,.85)
def chrome(p,w):
 c,r,m,h,s=chromed(p,w,.5);d=np.hypot(p.y,p.z);t=onplane(p,logo('lockup',30,14),30,14,p.y,p.z)*(p.N[...,0]>.9);h=h+.05*t;e=sat(cv.GaussianBlur(t,(0,0),.5*p.s)*1.6-t*.7);c=c*(1-.35*e)[...,None];return c,sat(r+.12*t),m,h,s
lead=lambda p,w:mach(p,w,(118,120,122),.55,.8,1.,3.,.05,.1,.5)
if __name__=='__main__':run(globals())
