import sys,os,json;from pathlib import Path
D=Path('.').resolve();K=Path(os.environ.get('CFKIT') or '@MODELS@/Office/Kit')
for f in('kit','spots','shape'):exec(compile(((K if f!='shape' else D)/f'{f}.py').read_text(encoding='utf8'),f+'.py','exec'))
import numpy as np
o_out=sys.argv[sys.argv.index('--')+1]
hexes_=[]
if 'bolt' in globals():
    bolt_was_=bolt
    def bolt(name,fr,af=13.,h=5.5,washer=True,*a,**k):
        if lod==0:hexes_.append((np.array(fr(0,0,(1.6 if washer else 0)+h*.7))/1000,af/1000,h/1000))
        return bolt_was_(name,fr,af,h,washer,*a,**k)
for l in range(4):
    start(l);model()
    if not l:TABLE=pack()
    uvs_=places(TABLE);at_=0;UU_=[];MM_=[];names_of={};v=np.array(V,float)/1000;tris_=[];names_=[];own=np.empty(len(V),object)
    for nm,b,e in parts:own[b:e]=nm
    for q,k_ in zip(F,S):
        t_=uvs_[at_:at_+len(q)];at_+=len(q);m_=names_of.setdefault((TABLE.get(k_) or stand_in(k_,TABLE))['mat'],0) if 0 else list(SHEETS).index((TABLE.get(k_) or stand_in(k_,TABLE))['mat'])
        for m in range(1,len(q)-1):tris_.append((v[q[0]],v[q[m]],v[q[m+1]]));names_.append(own[q[0]]);UU_.append((t_[0],t_[m],t_[m+1]));MM_.append(m_)
    np.savez(f'{o_out}_{l}.npz',T=np.array(tris_),N=np.array(names_,str),uv=np.array(UU_,float),mat=np.array(MM_,int))

if hexes_: # hexagon heads really have six flats: list them, with the photo named in model.json hex_photo
    f=json.load(open('fit.json',encoding='utf8'));L=f.setdefault('facets',[]);ph=json.load(open('model.json',encoding='utf8')).get('hex_photo','g1-desk-under');n=0
    L[:]=[q for q in L if q.get('auto')!='hex']
    for c,af,h in hexes_:
        g=[round(float(c[0]),4),round(float(c[2]),4),round(float(-c[1]),4)]
        if not any(np.linalg.norm(np.array(q['at'])-g)<=q['within'] for q in L):L.append(dict(at=g,within=round(max(af*.4,h*.8),4),photo=ph,why='six real flats of a hexagon bolt head or nut',auto='hex'));n+=1
    json.dump(f,open('fit.json','w',encoding='utf8'),indent=1)
