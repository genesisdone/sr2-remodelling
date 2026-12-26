"""blender -b --python ownshade.py   (inside NAME/R1, after bake)   Shading of every listed part by itself. The parts of a car are swapped one by one, so none may carry the dark of a neighbour that can be
taken off. Whatever lies within 12 mm still darkens it, as a seat or a bolt head does. Rewrites art/<sheet>_ao.npy for what the near level shows."""
import bpy,sys,json,fnmatch
from pathlib import Path
D=Path('.').resolve();bpy.ops.wm.read_factory_settings(use_empty=True);K=D.parents[2]/'Office/Kit'
for f in('kit','shape','mesh'):exec(compile(((K if f!='shape' else D)/f'{f}.py').read_text(encoding='utf8'),f+'.py','exec'))
sc=bpy.context.scene;sc.render.engine='CYCLES';p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.get_devices();sc.cycles.device='GPU';sc.render.use_persistent_data=True
for d in p.devices:d.use=d.type=='OPTIX'
import os
_i=D/'art/islands.json';_b,_s=_i.read_bytes(),_i.stat();start(0);model();pack()
if _i.read_bytes()==_b:os.utime(_i,ns=(_s.st_atime_ns,_s.st_mtime_ns)) # the same layout keeps its age
else:_i.write_bytes(_b);sys.exit('Error: the shape has changed since the last bake: clay and bake first')
later=dict(LATER) if CFG.get('share') else {};first={t['part'] for t in isl.values()}
Q=json.loads((D/'drawings.json').read_text(encoding='utf8'))['parts'];names=[n for n,*_ in parts];who={n:next((i for i,q in enumerate(Q) if any(fnmatch.fnmatchcase(n,w) for w in q['pieces'])),-1) for n in names};L=sorted(set(who.values()))
w=bpy.data.worlds.new('w');sc.world=w;ALL=build(0,'all');IM={}
def ready(o):
 for m,name in zip(o.data.materials,SHEETS):
  if name not in IM:IM[name]=bpy.data.images.new(name,SHEETS[name],SHEETS[name],float_buffer=True,alpha=True,is_data=True)
  m.use_nodes=True;g=m.node_tree;t=g.nodes.new('ShaderNodeTexImage');t.image=IM[name];g.nodes.active=t
def ao(o,far,n):
 bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;w.light_settings.distance=far;sc.cycles.samples=n
 for i in IM.values():i.pixels.foreach_set(np.full(i.size[0]**2*4,-1.,'f'))
 bpy.ops.object.bake(type='AO',margin=3,margin_type='EXTEND',use_clear=False);r={}
 for k,i in IM.items():N=i.size[0];a=np.zeros(N*N*4,'f');i.pixels.foreach_get(a);r[k]=a.reshape(N,N,4)[::-1][...,0].copy()
 return r
# every part stands 3 m from the next one, so one bake shades them all, each by itself
E=build(0,'apart',only=lambda n:n in first or n not in later);fn=[]
_e=np.array([b for _,_,b in parts]);_w=[parts[int(np.searchsorted(_e,q[0],'right'))][0] for q in F]
keep=[i for i in range(len(F)) if _w[i] in first or _w[i] not in later];used=sorted({v for i in keep for v in F[i]});new={v:k for k,v in enumerate(used)};dv=np.zeros(len(used));mix=0
assert len(used)==len(E.data.vertices),('points differ',len(used),len(E.data.vertices))
for i in keep:
 for v in F[i]:
  d=3.*(who[_w[i]]+1);mix+=dv[new[v]] not in(0,d);dv[new[v]]=d
co=np.zeros(len(dv)*3,'f');E.data.vertices.foreach_get('co',co);co=co.reshape(-1,3);assert not mix and np.abs(co-np.array(V,float)[used]/1000).max()<1e-4,('mixed',mix);co[:,0]+=dv;E.data.vertices.foreach_set('co',co.ravel());E.data.update()
ready(E);ALL.hide_render=True;out={0:ao(E,CFG.get('shade_reach',.11),48)};E.hide_render=True
near={}
ALL.hide_render=False;ready(ALL);B=ao(ALL,.012,48)
for k in SHEETS:
 f=D/f'art/{k}_ao.npy';a=np.load(f).astype('f');on=np.load(D/f'art/{k}_near.npy');was=a.copy();s=np.full(a.shape,2.,'f')
 for A in out.values():m=A[k]>=0;s[m]=np.minimum(s[m],A[k][m])
 g=on&(s<=1);t=1-.45*(1-B[k]);a[g]=np.minimum(s[g],np.where(B[k][g]>=0,t[g],1.));np.save(f,a.astype('f2'));print('OWN SHADE',k,'texels',int(g.sum()),'of',int(on.sum()),'mean',round(float(was[on].mean()),3),'->',round(float(a[on].mean()),3),flush=True)
