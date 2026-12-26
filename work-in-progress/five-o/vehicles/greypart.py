"""python greypart.py NAME "part" [level]   the grey shape of one part straight from the dump (dump.sh NAME first), beside its own photo: photo | from the photo's side | turned -> modelling-temp/g.jpg. Red = inside out."""
import sys
if 'bpy' not in sys.modules and not any('blender' in a.lower() for a in sys.argv[:1]):
 import subprocess,json,re,fnmatch,numpy as np
 from pathlib import Path
 sys.path.insert(0,'@TOOL@/checks');import paint_check as pc,cv2 as cv
 V=Path(__file__).resolve().parent;name,part=sys.argv[1:3];lv=sys.argv[3] if len(sys.argv)>3 else '0';R=V/name/'R1';J=json.loads((R/'drawings.json').read_text(encoding='utf8'));q=next(q for q in J['parts'] if part.lower() in q['part'].lower())
 z=np.load(f'@TEMP@/chk/{name}_{lv}.npz',allow_pickle=True);P=[p for p in J['parts'] if p.get('pieces')];N=[str(n) for n in z['N']];ow={n:next((p['part'] for p in P if any(fnmatch.fnmatchcase(n,w) for w in p['pieces'])),None) for n in set(N)};k=np.array([ow[n]==q['part'] for n in N]);print(q['part'],int(k.sum()),'triangles')
 T='@TEMP@/gp';np.savez(T+'.npz',T=z['T'][k],f=np.array((q.get('match') or {}).get('front') or [0,-1,.3],float))
 r=subprocess.run(['@BLENDER@/blender.exe','-b','--python',__file__,'--',T],capture_output=True,text=True,errors='replace');[print(l) for l in (r.stdout+r.stderr).splitlines() if 'Error' in l]
 f,b=pc.photo(q,R);I=[pc.read(f) if f else np.zeros((9,9,3),np.uint8),pc.read(T+'_0.png'),pc.read(T+'_1.png')];I[0]=pc.spot(I[0],b) if b else I[0];o=np.full((900,2720,3),41,np.uint8)
 for j,i in enumerate(I):s=900/max(i.shape[:2]);i=cv.resize(i,None,fx=s,fy=s,interpolation=cv.INTER_CUBIC if s>1 else cv.INTER_AREA)[:900,:900];o[(900-i.shape[0])//2:(900-i.shape[0])//2+i.shape[0],j*910+(900-i.shape[1])//2:j*910+(900-i.shape[1])//2+i.shape[1]]=i
 cv.imwrite('@TEMP@/g.jpg',cv.resize(o,None,fx=.7,fy=.7,interpolation=cv.INTER_AREA),[1,88]);sys.exit()
import bpy,numpy as np
from mathutils import Vector
a=sys.argv[-1];z=np.load(a+'.npz');T=z['T'];bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;m=bpy.data.meshes.new('m');v,i=np.unique(T.reshape(-1,3).round(6),axis=0,return_inverse=True);m.from_pydata(v.tolist(),[],i.reshape(-1,3).tolist());m.shade_smooth();m.set_sharp_from_angle(angle=.6);o=bpy.data.objects.new('o',m);s.collection.objects.link(o)
M=bpy.data.materials.new('g');M.use_nodes=True;t=M.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.5;x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(.5,.5,.5,1);x.inputs[7].default_value=(1,0,0,1);g=t.nodes.new('ShaderNodeNewGeometry');t.links.new(g.outputs['Backfacing'],x.inputs[0]);t.links.new(x.outputs[2],b.inputs['Base Color']);m.materials.append(M)
s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.device='CPU';s.cycles.use_denoising=True;s.render.resolution_x=s.render.resolution_y=900;w_=bpy.data.worlds.new('w');s.world=w_;w_.use_nodes=True;w_.node_tree.nodes['Background'].inputs[0].default_value=(.25,.26,.28,1)
c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));s.collection.objects.link(c);s.camera=c;c.data.type='ORTHO';c.data.clip_start=.001;W=[Vector(q) for q in v];p=sum(W,Vector())/len(W);f=Vector(z['f']).normalized();L=bpy.data.lights.new('l','SUN');L.energy=3;L.angle=.15;l=bpy.data.objects.new('l',L);s.collection.objects.link(l)
for j,d in enumerate((f,(f+(Vector((.8,0,.55)) if abs(f.x)<.7 else Vector((0,-.8,.55)))).normalized())):
 c.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();r=c.rotation_euler.to_matrix();X=[(k-p)@r.col[0] for k in W];Y=[(k-p)@r.col[1] for k in W];h=max(max(X)-min(X),max(Y)-min(Y))*1.06;c.data.ortho_scale=h;c.location=p+r.col[0]*((max(X)+min(X))/2)+r.col[1]*((max(Y)+min(Y))/2)+d*h*3;c.data.clip_end=h*9
 l.rotation_euler=(-(d+r.col[0]*-.7+r.col[1]*.9)).to_track_quat('-Z','Y').to_euler();s.render.filepath=f'{a}_{j}.png';bpy.ops.render.render(write_still=True)
