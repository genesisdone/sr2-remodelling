"""python farpics.py NAME LEVEL side[,side]: plain paint pictures of LOD0 and LEVEL next to each other, the far check's faults ringed"""
import os,re,sys,numpy as np,cv2 as cv
sys.path.insert(0,os.path.expanduser('~/.codex/skills/remaster-game-prop/scripts'));import far_check as f
from pathlib import Path
n,l=sys.argv[1],int(sys.argv[2]);sides=sys.argv[3].split(',');A=[]
for k in(0,l):p=Path(f'{n}/R1/game/{n}_LOD{k}.glb');g=f.solid(p,f.load(p));A.append((g,f.paint(p,g)))
Pt=A[0][0]['T'].reshape(-1,3);step=np.ptp(Pt,axis=0).max()/900;R=[]
Q=[(np.array([float(v) for v in m[2].split(',')])/1000,m[3].strip()) for m in re.finditer(r'LOD(\d)[^\n]*?mm2 at \(([^)]+)\) mm, seen from the ([^\n]*)',open(f'{n}/R1/checks/far.txt',encoding='utf8').read()) if int(m[1])==l]
for d,s in zip(f.VIEWS,f.SIDE):
 if s not in sides:continue
 u,w,_=f.axes(d);q=np.stack([Pt@u,Pt@w],-1)/step;lo=np.floor(q.min(0))-8;sh=tuple((np.ceil(q.max(0))-lo+9).astype(int)[::-1]);row=[]
 for g,t in A:
  c,on,X=f.picture(g,t,d,step,lo,sh);c=np.where(on[...,None]>0,np.clip(c*1.6+20,0,255),(120,90,60)).astype(np.uint8).copy()
  for at,sd in Q:
   if sd==s:x,y=np.rint(np.array([at@u,at@w])/step-lo).astype(int);cv.circle(c,(int(x),int(y)),26,(0,255,255),2)
  row.append(c[::-1])
 R.append(np.hstack(row))
W=max(r.shape[1] for r in R);R=[np.pad(r,((0,0),(0,W-r.shape[1]),(0,0))) for r in R];cv.imwrite('@TEMP@/b.jpg',np.vstack(R))
