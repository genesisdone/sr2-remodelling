"""python -X utf8 paint.py [sheet names] [clean] [worn]. Steel beaker: drawn and polished stainless, brown film inside, pressed volume lines."""
from pathlib import Path
exec(compile((Path.cwd().parents[2]/'Office/Kit/vessel_paint.py').read_text(encoding='utf8'),'vessel_paint','exec'))
def steel(p,w):
 out=outside(p);z=p.z;a_,R=polar(p);floor=p.key.endswith('/floor');under=p.key.endswith('/under')
 c,r,m,h,s=metal(p,w,(158,157,151),'Metal009',3.,2.0,.27,.05,.16,.0,.7);x=around(p,180.);T=np.zeros(p.shape,'f')
 if not out.all() and not floor:
  g=Print(60,30,150,20)
  for v,q in zip((1000,1500,2000),marks_at((1000,1500,2000))):g.line(-11,q,11,q,.8);g.text(-15,q,str(v),5.,'arialbd.ttf','rm')
  g.text(15,marks_at((2000,))[0],'ml',5.,'arialbd.ttf','lm');k=(np.abs(x)<29.8)&(z>30.2)&(z<149.8)&~out;T=np.where(k,stamp(p,g.im,60,120,np.clip(30-x,0,60),np.clip(z-30,0,120))/255.,0).astype('f') # read from inside: left and right change places
 if under:
  k=30;im=Image.new('L',(60*k,)*2,0);d=ImageDraw.Draw(im)
  for y,t,q in((-6.,'ULTOR',5.2),(1.5,'18-8 STAINLESS',3.6),(8,'2000 ML',3.6)):d.text((30*k,(30+y)*k),t,font=font('arialbd.ttf',int(q*k/.72)),fill=255,anchor='mm')
  T=cv.remap(np.asarray(im)[:,::-1].astype('f'),np.float32((p.x+30)*k),np.float32((30-p.y)*k),cv.INTER_LINEAR,borderValue=0)/255
 T=cv.GaussianBlur(T,(0,0),max(.5,.10*p.s));h=h-.22*T;c=c*(1-.45*T)[...,None];r=r+.12*T
 if w:
  g=patches(p,31,14);f=patches(p,33,5)
  if out.any():
   lo=step(z,66+9*g,8)*sat(.55+.3*g)*out;c=mix(c,.42*lo,(92,78,60));r=r+.13*lo;m=m*(1-.18*lo) # heat and burnt-on film on the lower third, as on the game's beaker
   a0=np.radians((a_+180)%360-180)*R;w_=2.4+.02*(150-z);run_=np.exp(-((a0-3-1.6*np.sin(z/17.)-.8*f)/w_)**2)*step(z,34,60)*(z<150)*out;edge=np.exp(-((np.abs(a0-3-1.6*np.sin(z/17.)-.8*f)-1.5*w_)/.6)**2)*step(z,34,60)*(z<148)*out;c=mix(c,sat(.40*run_+.5*edge),(96,62,36));r=r+.16*run_;m=m*(1-.5*run_)
  inn=~out
  if inn.any():
   ring_=np.exp(-((z-14.5-1.0*f)/1.5)**2)*inn*(not floor)*sat(.7+.4*g);c=mix(c,.75*ring_,(84,56,36));fl=floor*sat(.50+.30*g);fl=np.maximum(fl,step(z,13,6)*inn*sat(.5+.3*g));c=mix(c,.62*fl,(84,56,36));m=m*(1-.55*np.maximum(fl,ring_));r=r+.2*np.maximum(fl,ring_)
   dr=drops(p,71,9,72.,(24,120),(3.,8.))*inn*(not floor);c=mix(c,.8*sat(dr),(92,60,38));r=r+.2*dr;m=m*(1-.5*sat(dr));sp=sat(np.exp(-((a_-0+180)%360-180)**2/60.))*step(z,95,118)*inn*sat(.5+.5*f);c=mix(c,.5*sp,(84,56,36));r=r+.12*sp
  sc_=sat(soil(p).scr*step(g,.0,.9));c=c*(1+.14*sc_[...,None]);r=r+.07*sc_;h=h-.03*sc_
  if out.any():d=np.hypot((around(p,-128)-0)/11.,(z-34)/8.);h=h-.10*np.exp(-d**3)*out;r=r+.05*np.exp(-d**3)*out
 return c,sat(r),sat(m),h,s
if __name__=='__main__':run(globals())
