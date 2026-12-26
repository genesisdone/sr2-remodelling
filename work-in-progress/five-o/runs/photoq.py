import json,cv2 as cv,numpy as np
from pathlib import Path
V=Path('@MODELS@/Vehicles');n=0
def fine(i):
 "smallest detail really in the picture, in pixels: how far it can be shrunk and blown up again before it changes"
 g=cv.cvtColor(i,cv.COLOR_BGR2GRAY).astype('f');g=(g-g.min())/max(np.percentile(g,99)-g.min(),1);e0=np.abs(g-cv.GaussianBlur(g,(0,0),8)).mean()+1e-6
 for s in(1.5,2,3,4,6,8):
  h,w=g.shape;q=cv.resize(cv.resize(g,(max(2,int(w/s)),max(2,int(h/s))),interpolation=cv.INTER_AREA),(w,h),interpolation=cv.INTER_CUBIC)
  if np.abs(g-q).mean()/e0>.10:return s
 return 9
for m in('V8Engine','V8Intake','V8Drive','AutoGearbox','FiveODoors','FiveODoorsRear'):
 f=V/m/'R1/drawings.json'
 if not f.exists():continue
 R=[]
 for q in json.load(open(f,encoding='utf8'))['parts']:
  ma=q.get('match') or {};p=ma.get('photo') or (q.get('own_photo') or {}).get('file')
  if not p or not Path(p).exists():R.append((0,0,0,q['part'],'none'));continue
  i=cv.imread(p);b=ma.get('box')
  if b:i=i[int(b[1]):int(b[1]+b[3]) if len(b)==4 and b[3]<=i.shape[0] else None,int(b[0]):]
  s=fine(i);w=max(i.shape[:2]);R.append((round(w/s),w,s,q['part'],Path(p).name))
 R.sort();print('==',m,len(R));[print(*r) for r in R if r[0]<200]
