import json,sys,cv2 as cv,numpy as np
VH="@MODELS@/Vehicles/"
L=[]
for m in sys.argv[2:]:
 for p in json.load(open(VH+m+'/R1/drawings.json',encoding='utf8'))['parts']:
  if p.get('pieces') and p.get('own_photo'):L.append((m,p))
W,H=480,400;C=4;R=-(-len(L)//C);S=np.full((R*H,C*W,3),255,'uint8')
for n,(m,p) in enumerate(L):
 o=p['own_photo'];f=o.get('crop_of') if o.get('crop_of') and not o.get('file') else o.get('file');q=p.get('match',{});f=f or q.get('photo')
 try:i=cv.imdecode(np.fromfile(f,'uint8'),1);b=o.get('box') if o.get('crop_of') else None
 except Exception as e:print(p['part'],f,e);continue
 if b:i=i[b[1]:b[3],b[0]:b[2]]
 k=min((W-8)/i.shape[1],(H-30)/i.shape[0]);i=cv.resize(i,None,fx=k,fy=k,interpolation=cv.INTER_AREA if k<1 else cv.INTER_CUBIC);y,x=n//C*H+26,n%C*W+4;S[y:y+i.shape[0],x:x+i.shape[1]]=i
 cv.putText(S,f"{n} {p['part'][:30]} | {f.split('/')[-1][:-4]}{' CROP' if b else ''}",(x,y-8),0,.45,(0,0,200),1,cv.LINE_AA)
cv.imwrite(sys.argv[1],S,[1,85]);print(S.shape,len(L))
