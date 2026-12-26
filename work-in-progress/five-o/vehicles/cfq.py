# floating and sunk parts straight on the shape: python cf.py DUMP [levels]
import sys,json
sys.path.insert(0,'@HOME@/.codex/skills/remaster-game-prop/scripts')
import numpy as np,fit_check as fc,facet_check as fa
S=json.load(open('fit.json',encoding='utf8'))
for l in map(int,sys.argv[2:] or '0123'):
    d=np.load(f'{sys.argv[1]}_{l}.npz');T,N=d['T'],d['N'];size=np.ptp(T.reshape(-1,3),0).max();near=lambda c:N[int(np.argmin(np.linalg.norm(T.mean(1)-np.asarray(c),axis=1)))]
    if l<1:
        ok=lambda at:any(np.linalg.norm(np.array(r['at'])-at)<=r['within'] for r in S.get('facets',[]))
        def curves(m):
            X=T[m][...,[0,2,1]]*[1,1,-1];fa.load=lambda p:(X.reshape(-1,3),np.arange(3*len(X)).reshape(-1,3),None,None);return [c for c in fa.curves(None) if not ok(c[2])]
        if curves(N==N):
            import os;k_=os.environ.get('CURV');
            for q in (np.unique(N) if k_ is None else np.unique(N)[int(k_)::4]): # part by part, so the right one gets the blame
                c=curves(N==q)
                if c:print(l,'CURVE',q,np.round([c[0][2][0]*1000,-c[0][2][2]*1000,c[0][2][1]*1000]),f'{c[0][0]} mm off, {c[0][1]} turns')
    if __import__('os').environ.get('CURV') and __import__('os').environ['CURV']!='0':continue
    nm,mi=np.unique(N,return_inverse=True);bad,seen=fc.looks(dict(T=T,mat=mi,names=[*nm,'no']))
    for c,a_,m in bad['open'][:30]:print(l,'OPEN',m,fc.place(c),f'{a_:.0f} mm2')
    for c,a_,m in bad['flicker'][:30]:print(l,'FLICKER',m,fc.place(c),f'{a_:.0f} mm2')
    for c,s,g,m in fc.floating(T,np.zeros(len(T),int),['x'],S.get('loose',[]),seen=seen,**({'span':max(fc.TOUCH,size*(0,.001,.002,.004)[l])} if l else {})):print(l,'FLOAT',near(c),fc.place(c),(s*1000).round(),'gap',None if g is None else round(g*1000,1))
    for c,d_,g in fc.sunk(T,l,S.get('tucked',[])):print(l,'SUNK',near(c),fc.place(c),f'{d_*1000:.1f} mm {100*g:.0f}%')
    print(l,'checked',len(T),flush=True)
