"""Proof that every part of a model was compared with a photo of the real part. Without it nothing counts as finished.
 python tools/proof.py PROP_FOLDER REMAKE_FOLDER   runs match_check.py of realistic-model-remaster and writes REMAKE_FOLDER/parts.json
 python tools/proof.py --missing                   finished models that have no proof
 python tools/proof.py --test"""
import datetime as dt,hashlib,json,os,re,subprocess,sys
from pathlib import Path
R=Path(__file__).resolve().parent.parent
SEARCH=re.compile(r'(google|bing|duckduckgo|yahoo|pinterest)\.[a-z.]+/|/images?/search',re.I);LINK=re.compile(r'https?://[^\s"\'<>;,]+');LOCAL=re.compile(r"[A-Za-z]:[\\/][^;,\"]*")
NOTE='Not every part has been compared with a photo of the real one yet.'
clean=lambda t:LOCAL.sub('own copy',str(t))[:300]
def stamp(d):
    "The shape the proof belongs to: change shape.py and the parts must be compared again."
    p=Path(d)/'shape.py';return hashlib.sha256(p.read_text(encoding='utf8').replace('\r\n','\n').encode()).hexdigest()[:16] if p.is_file() else None
def collect(D,seen):
    L=[]
    for p in D['parts']:
        m=p.get('match') or {};o=p.get('own_photo') or {};q=dict(part=p['part'],number=clean(p.get('number','')))
        if 'hidden' in m:q['hidden']=clean(m['hidden'])
        elif 'same_as' in m:q['same_as']=m['same_as']
        else:
            u=LINK.search(str(o.get('source','')));w=seen.get(p['part'],{});q.update(photo=u[0] if u else '',shows=clean(o.get('shows','')),same=[clean(x) for x in w.get('same',[])],differs=[{k:clean(v) for k,v in x.items()} if isinstance(x,dict) else clean(x) for x in w.get('differs',[])])
        L.append(q)
    return L
def faults(p,shape=None):
    "Why this proof does not hold; empty when it does."
    if not isinstance(p,dict) or not isinstance(p.get('parts'),list) or not p['parts']:return ['no list of parts']
    bad=[];names={q.get('part') for q in p['parts'] if isinstance(q,dict)};photos=0
    if p.get('passed') is not True:bad.append('the comparison did not pass')
    if shape and p.get('shape')!=shape:bad.append('the shape was changed after the parts were compared')
    if not p.get('documents') and len(str(p.get('no_parts_list','')))<20:bad.append('no parts list or drawing named, and no word on where one was looked for')
    for q in p['parts']:
        n=q.get('part','?')
        if 'hidden' in q:
            if len(str(q['hidden']))<20:bad.append(f'{n}: say why no photo can show it')
        elif 'same_as' in q:
            if q['same_as'] not in names or q['same_as']==n:bad.append(f'{n}: its twin is not in the list')
        else:
            photos+=1;u=str(q.get('photo',''))
            if not LINK.match(u) or SEARCH.search(u):bad.append(f'{n}: no page with a photo of the real part')
            if len({str(x).strip().lower() for x in q.get('same',[]) if str(x).strip()})<3:bad.append(f'{n}: name at least three things that were compared')
    if not photos:bad.append('no part was compared with a photo')
    if sum('hidden' in q for q in p['parts'])*2>len(p['parts']):bad.append('more than half of the parts are called hidden')
    return bad
def read(d):
    try:return json.loads((Path(d)/'parts.json').read_text(encoding='utf8'))
    except Exception:return None
def holds(d):
    "None when every part of the remake in this folder is proven, else the first reason."
    p=read(d);b=['not every part has been compared with a photo of the real one'] if p is None else faults(p,stamp(d));return b[0] if b else None
def make(src,to,tool=None):
    src,to=Path(src),Path(to);tool=Path(tool or os.environ.get('REMASTER') or R.parent/'realistic-model-remaster')/'checks/match_check.py'
    if not (src/'drawings.json').is_file():return ['no drawings.json: the parts were never listed']
    r=subprocess.run([sys.executable,'-X','utf8',str(tool),str(src)],capture_output=True,text=True,encoding='utf8',errors='replace',env={**os.environ,'PYTHONIOENCODING':'utf-8'})
    D=json.loads((src/'drawings.json').read_text(encoding='utf8'));seen=json.loads((src/'match.json').read_text(encoding='utf8')) if (src/'match.json').is_file() else {}
    docs=[dict(kind=x.get('kind',''),title=clean(x.get('title','')),source=(LINK.search(str(x.get('source',''))) or [''])[0]) for x in D.get('documents',[])] if isinstance(D.get('documents'),list) else []
    p=dict(compared=dt.date.today().isoformat(),passed=r.returncode==0,shape=stamp(to),documents=docs,parts=collect(D,seen))
    if D.get('no_parts_list'):p['no_parts_list']=clean(json.dumps(D['no_parts_list'],ensure_ascii=False))
    b=faults(p,stamp(to))
    if r.returncode:b+=(r.stdout+r.stderr).strip().splitlines()[-8:]
    if not b:(to/'parts.json').write_text(json.dumps(p,indent=1,ensure_ascii=False)+'\n',encoding='utf8',newline='\n')
    return b
def test():
    g=dict(passed=True,shape='s',documents=[dict(kind='parts list')],parts=[dict(part='latch',photo='https://shop.example/latch',same=['bolt','slot','two screws']),dict(part='latch 2',same_as='latch'),dict(part='core',hidden='inside the closed door leaf, read from the drawing')])
    import copy
    assert faults(g,'s')==[]
    def no(f,s='s'):
        q=copy.deepcopy(g);f(q);b=faults(q,s);assert b,'let through';return b
    no(lambda q:0,'other');no(lambda q:q.update(passed=False));no(lambda q:q.update(parts=[]));no(lambda q:q.update(documents=[]));no(lambda q:q['parts'][0].update(photo=''));no(lambda q:q['parts'][0].update(photo='https://www.google.com/search?q=latch'))
    no(lambda q:q['parts'][0].update(same=['bolt','bolt','Bolt']));no(lambda q:q['parts'][1].update(same_as='hinge'));no(lambda q:q['parts'][2].update(hidden='inside'));no(lambda q:q.update(parts=q['parts'][2:]));assert faults(None) and holds(R/'nothing here')
    assert 'Users' not in clean('C:/Users/me/x y/z.jpg');print('proof: self test ok')
if __name__=='__main__':
    a=sys.argv[1:]
    if a==['--test']:test()
    elif a==['--missing']:
        S=json.loads((R/'data/state.json').read_text(encoding='utf8'));L=[k for k,q in sorted(S.items()) if q.get('unproven')];print(*L,sep='\n');print(len(L),'models built, parts not compared with real photos')
    elif len(a)==2:
        b=make(*a);print(a[1],'every part proven' if not b else '');[print('  -',x) for x in b];sys.exit(bool(b))
    else:sys.exit(__doc__)
