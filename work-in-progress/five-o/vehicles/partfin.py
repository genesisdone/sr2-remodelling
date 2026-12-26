"""Own finishes for single parts. enginepaint.py (and later the others) runs this last. A model's file partfin/<Model>.py says, part by part,
  @of('water pump','castalu')            the pieces of this part that the shape calls castalu
  def _(p,w): ...                        -> color 0-255, roughness, metal, height, slope
so no two parts have to share a look. OF keeps the list; parttex.py draws each part beside its own photo."""
import fnmatch as _fn
OF={};_dr=json.loads((D/'drawings.json').read_text(encoding='utf8')) if (D/'drawings.json').exists() else [];_dr=_dr['parts'] if isinstance(_dr,dict) else _dr
_own={}
for _k,_t in I.items():_own.setdefault(next((q['part'] for q in _dr if any(_fn.fnmatchcase(_t['part'],w) for w in q['pieces'])),None),[]).append(_t)
_TF=D.parents[1]/"partfin"/f'{CFG["name"]}.tone.json';_tone=json.loads(_TF.read_text(encoding="utf8")) if _TF.exists() else []
def toned(name,f):
 "The finish brought onto the color measured on its photo (tonefit.py): red, green and blue times a factor, in linear light."
 def g(p,w):
  q=f(p,w);k=next((e["gain"] for e in _tone if e["part"]==OF[name][0] and any(t["kind"]==name and any(_fn.fnmatchcase(t["part"],o) for o in e["on"]) for t in _own[e["part"]])),None)
  if k is None:return q
  x=np.clip(np.asarray(q[0],"f")/255,0,1);x=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)*np.asarray(k,"f");x=np.where(x>.6,.6+.27*np.tanh((x-.6)/.27),x);x=255*np.where(x<=.0031308,12.92*x,1.055*np.maximum(x,1e-9)**(1/2.4)-.055);return (np.float32(x),*q[1:])
 return g
def of(part,*kinds,only=None):
 "Finish for these kinds on the pieces of one part; only = piece names, when just some of them."
 assert part in _own,f'no part called {part}'
 def put(f):
  name='own_%d'%len(OF);OF[name]=(part,kinds);globals()[name]=toned(name,f);hit=0
  for t in _own[part]:
   if t.get('kind0',t['kind']) in kinds and (only is None or any(_fn.fnmatchcase(t['part'],w) for w in only.split())):t.setdefault('kind0',t['kind']);t['kind']=name;hit+=1
  assert hit,f'{part}: nothing made of {kinds} {only or ""}';return f
 return put
def noise(p,mm,seed):
 "Even noise laid through the part, grains about this many mm wide, -3..3."
 g=np.random.default_rng(p.sseed+seed);a=cv.GaussianBlur(g.standard_normal(p.shape,dtype='f'),(0,0),max(.45,mm*p.s/2.4));return np.clip((a-a.mean())/(a.std()+1e-6),-3,3)
def aged(p,c,r,m,h,oil=.4,dust=.4,rub=.4,grime=(40,34,27),pale=(196,195,190),streaks=.2):
 "What years under a hood do, the same way on everything but in the measure each photo shows: oil film low and in corners, dust on top, edges rubbed bare, a few runs."
 q=soil(p);far=cl(p,.45,81);f2=cl(p,1.4,22)
 k=sat(rub*p.crest*(.55+.5*q.cloud));c=mix(c,.6*k,pale);r=r-.08*k;m=np.maximum(m,.8*k)
 n_=sat(m*1.6-.6);k=sat(oil*(1.5*sat(.88-p.ao)+1.0*p.crease*(.55+.5*q.film)+(1-.88*n_)*(.30*sat(far)*q.film+.14*sat(f2))));c=mix(c,(.8-.34*n_)*k,grime);m=m*(1-(.75-.55*n_)*k);r=r*(1-k)+((.42+.22*q.speck)*(1-n_)+np.minimum(r,.30+.10*q.speck)*n_)*k # oil on bare metal is a clear dark film: the metal still shines through it
 k=sat(streaks*fall(p,.9)*(.4+.5*q.cloud));c=mix(c,.4*k,(92,80,62));r=r+.06*k
 k=sat(dust*(1-.72*sat(m*1.6-.6))*sat(p.N[...,2])*(.35+.55*q.film+.3*q.speck)*sat(p.ao*1.3));c=mix(c,.62*k,(146,134,112));m=m*(1-.75*k);r=r*(1-k)+.88*k
 k=.4*sat(q.scr*(.3+.4*q.cloud));c=c*(1+.10*k)[...,None];r=r-.04*k
 return c,sat(r),sat(m),sat(h)
def die(p,w,tone,rough=.45,fine=1.,flow=1.,met=1.,**k):
 "Pressure-cast aluminium: even matt skin like fine sandpaper, never lumps; faint cloudy flow marks in tone and shine only."
 if met>.8 and rough<.55:rough=max(.30,rough-.07) # bare aluminium is dull only next to polished steel
 solid(p);a=noise(p,.5,1);b=noise(p,1.1,2);f=cl(p,.8,31);g=cl(p,2.6,32);c=full(p,tone)*(1+.020*a+.014*b+flow*(.030*f+.020*g))[...,None];r=rough+.02*a+flow*(.018*f+.018*g);m=full(p,(met,)*3)[...,0];h=.5+fine*(.0038*a+.0015*b);s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,**k)
 return c,sat(r),sat(m),sat(h),s
def rings(R,mm,seed,wide=.08):
 "Fine turning marks: one value per radius, a coarser swing over the finest lines."
 g=np.random.default_rng(seed);x=np.asarray(R,'f')/mm;a=cv.GaussianBlur(g.standard_normal((1,6000)).astype('f'),(0,0),.7);b=cv.GaussianBlur(g.standard_normal((1,6000)).astype('f'),(0,0),6.);t=a/a.std()+wide*b/b.std();return cv.remap(t,np.float32(x%5990),np.zeros_like(np.float32(x)),cv.INTER_LINEAR)
def turnedoff(p,c,r,m,h,on,R,tone,rough=.24,seed=3,turn=None):
 "Machined face inside a casting: brighter, smoother, with rings. Each ring tilts the light a little: that draws the bright fan over a turned face; turn = the angle round the middle: two opposite sectors a little brighter and smoother, as fine rings throw the light."
 t=rings(R,max(.45,1.5/p.s),seed);on=np.asarray(on,'f');fan=0. if turn is None else np.cos(np.asarray(turn,'f')-.6)**6-.31;c=mix(c,on,(0,0,0))+full(p,tone)*(1+.02*t+.34*fan)[...,None]*on[...,None];r=r*(1-on)+(np.clip(rough+.02*t-.10*fan,.11,1))*on;m=m*(1-on)+on;h=h*(1-on)+(.5+.012*t)*on;return c,r,m,h
def crowned(p,h,wide=1.,up=.12):
 "Edges of a small flat piece bent down a little, as real bars and hexagons are: they catch the light somewhere from every side."
 W,H=p.t['w'],p.t['h'];d=np.minimum(np.minimum(p.u,W-p.u),np.minimum(p.v,H-p.v));q=sat(1-np.asarray(d,'f')/wide);return h-up*q*q
def enamel(p,w,tone,rough=.25,peel=.6,under=(96,92,86),chips=.3,**k):
 "Black paint or dip coat on steel or iron: smooth, soft orange-peel, chipped to metal on edges."
 solid(p);a=noise(p,3.,1);b=noise(p,.6,2);f=cl(p,1.2,31);c=full(p,tone)*(1+.03*b+.05*f)[...,None];r=rough+.03*f+.015*b;m=np.zeros(p.shape,'f');h=.5+peel*(.007*a+.003*b);s=np.zeros((*p.shape,2),'f')
 if w:
  e=step(chips*(1.35*p.crest*(.5+.45*cl(p,.8,12))+.2)+.22*spots(p,11,1.4,.35)-.62,0,.10);c=mix(c,.85*e,under);m=m*(1-e)+.7*e;r=r*(1-e)+.45*e;h=h-.05*e;c,r,m,h=aged(p,c,r,m,h,**{**k,'rub':0})
 return c,sat(r),sat(m),sat(h),s
def moulded(p,w,tone,rough,**k):
 "Phenolic resin of belt wheels: glassy where the mould was polished, a grey film in every ring, the running face worn dull and even."
 solid(p);b=noise(p,.7,2);f=cl(p,1.,31);c=full(p,tone)*(1+.02*b+.04*f)[...,None];r=rough+.02*b+.03*f;m=np.zeros(p.shape,'f');h=.5+.0015*b;s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,**{'rub':.15,'pale':(70,69,68),**k})
 return c,sat(r),m,h,s
def ground(p,w,tone,rough,mm=.45,**k):
 "Turned or ground steel: fine lines round the shaft, a little brown in the corners."
 solid(p);a=noise(p,.35,1);f=cl(p,1.6,31);q=np.asarray(p.v,'f');t=rings(np.abs(q)+3,max(mm,1.5/p.s),5)*min(1.,max(.15,(mm*p.s-.3)/1.2));c=full(p,tone)*(1+.022*t+.015*a+.025*f)[...,None];r=rough+.03*t+.03*f;m=np.ones(p.shape,'f');h=.5+.014*t;s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,**{'grime':(70,48,30),**k})
 return c,sat(r),sat(m),h,s
def nylon(p,w,tone,rough,sheen=.0,**k):
 "Glass-filled nylon: smooth and dark, a cloudy sheen, a mould's fine orange peel, dust where it faces up."
 solid(p);a=noise(p,2.2,1);b=noise(p,.6,2);f=cl(p,.7,31);c=full(p,tone)*(1+.03*b+.06*f)[...,None];r=rough+.05*f+.02*b;m=np.zeros(p.shape,'f');h=.5+.004*a+.0015*b;s=np.zeros((*p.shape,2),'f')
 if w:c,r,m,h=aged(p,c,r,m,h,**{'rub':.15,'pale':(74,73,72),**k})
 return c,sat(r),m,h,s
def retone(p,q,tone,rough=0.):
 "A shared recipe that carries print or grooves, brought to this part's own ground tone; the print keeps its color."
 c,r,m,h,s=q;on=p.on if p.on.any() else np.ones(p.shape,bool);z=np.median(c[on],0);g=np.abs(c.mean(2)-z.mean());k=sat((60-g)/30);return c*(1+k[...,None]*(np.asarray(tone,'f')/np.maximum(z,4)-1)),sat(r+rough),m,h,s
_f=D.parents[1]/'partfin'/f'{CFG["name"]}.py'
if _f.exists():exec(compile(_f.read_text(encoding='utf8'),str(_f),'exec'))
