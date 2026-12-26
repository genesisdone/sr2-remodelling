"""python -X utf8 paint.py [sheet names] [clean] [worn]. Specimen bottle: polyethylene, write-on label filled in by hand, pen number on the cap, clear tape."""
from pathlib import Path
exec(compile((Path.cwd().parents[2]/'Office/Kit/vessel_paint.py').read_text(encoding='utf8'),'vessel_paint','exec'))
def picture(W,H,bg,k=22):im=Image.new('RGB',(int(W*k),int(H*k)),bg);d=ImageDraw.Draw(im);return im,d,k
def put(im,d,k,H,x,z,t,h,col,f='arial.ttf',anchor='lm',track=0):
 "Text x mm from the left, z mm above the lower edge, capitals h mm high."
 d.text((x*k,(H-z)*k),t,font=font(f,int(h*k/.72)),fill=col,anchor=anchor)
def logo(im,k,H,x,z,W,h,col,bg):a=wordmark(col,W,h,bg,1.).resize((int(W*k),int(h*k)),Image.LANCZOS);im.paste(a,(int(x*k),int((H-z-h/2)*k)))
FRONT=0.
G=(58,150,76);INK=(38,44,92)
def label_():
 W,H=70.,43.6;im,d,k=picture(W,H,(230,228,217));t=lambda x,z,s_,h,f='arial.ttf',c=(34,60,42),a='lm':put(im,d,k,H,x,z,s_,h,c,f,a);w_=(243,245,238)
 d.rectangle([0,0,W*k,12.6*k],fill=G);d.rectangle([0,(H-8.4)*k,W*k,H*k],fill=G);t(3,39.4,'10% Neutral Buffered Formalin',3.,'arialbd.ttf',w_);t(3,35.6,'For in vitro diagnostic use.',1.3,'arial.ttf',w_);t(3,33.2,'For fixation of pathology specimens.',1.3,'arial.ttf',w_)
 for z,q in((25.8,'PATIENT NAME'),(20.6,'DATE'),(15.4,'SPECIMEN ID'),(10.2,'DOCTOR')):t(3,z+.9,q,1.25,'arialbd.ttf');d.line([20*k,(H-z)*k,67*k,(H-z)*k],fill=(110,122,112),width=5)
 for z,x,q,h in((26.6,22,'B. Osei',3.1),(21.3,23,'10-9-06',2.8),(16.1,22.5,'#14   L. arm',2.8),(10.9,24,'Dr. Hale',2.9)):t(x,z+1.2,q,h,'segoepr.ttf',INK)
 logo(im,k,H,3,4.2,16,5,w_,G);t(24,5.2,'POISON - contains formaldehyde',1.5,'arialbd.ttf',w_);t(24,2.6,'120 mL    Store at room temperature',1.2,'arial.ttf',w_);return im,W,H
_h=hdpe
def hdpe(p,w):
 bare(p,FRONT,81,11,54.6)
 c,r,m,h,s=_h(p,w,FRONT,46.,25,(211,209,200));c,h=under_marks(p,c,h,7);x=around(p,175.);k=np.exp(-((x/9.)**2+((p.z-33)/9.)**2)**1.5);h=h-.10*k;c=c*(1-.035*k)[...,None];return c,r,m,h,s
def form(p,w):im,W,H=label_();return sheetlabel(p,w,im,W,H,np.clip(np.radians((polar(p)[0]-FRONT+180)%360-180)/np.radians(162)*W+W/2,0,W),np.clip(p.z-11,0,H),(150,142,120),((61,1.4,22.),),((W,0,2.6),),seed=35)
def cap(p,w):return capwhite(p,w,11.6,91.,pen=('14',35.,8.),seed=19,dirt_=(140,132,112))
def tape(p,w):
 p.ao[...]=1.;c=full(p,(226,222,205));g=patches(p,3,3.);r=np.full(p.shape,.20,'f');a=np.full(p.shape,.16,'f');h=np.full(p.shape,.5,'f')+.01*g;e=np.minimum(p.u-p.u.min(),p.t['w']-p.u) if p.t['w']<p.t['h'] else np.minimum(p.v,p.t['h']-p.v);k=np.exp(-np.maximum(e,0)/.35);a=a+.35*k
 if w:b=step(g,.5,.9)*(p.z>60);a=a+.22*b;c=mix(c,.5*b,(206,200,182));r=r+.2*b;d=k*sat(.6+.4*g);c=mix(c,.6*d,(150,140,118));a=a+.2*d
 return c,sat(r),np.zeros(p.shape,'f'),h,p.slope('Plastic010',2,3.,64),sat(a)
if __name__=='__main__':run(globals())
