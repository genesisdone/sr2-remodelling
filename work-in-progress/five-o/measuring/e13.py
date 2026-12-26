import sys,json
sys.path.insert(0,"@TEMP@")
from edx import ed
ed('engineparts.py',[("(-196,-576,216),(-180,-576,262)","(-204,-576,214),(-208,-577,246),(-198,-576,280)"),("t+={1:12,","t+={0:-16,1:34,")])
ed('partfin/V8Engine.py',[("x,y=(p.v-H/2,p.u-W*.5) if W>H","x,y=(H/2-p.v,p.u-W*.5) if W>H")])
f='clash.json';d=json.load(open(f,encoding='utf8'));d.update({"timing|steerfoot*":"mounting pad of the pump is cast on the timing cover","timing|steerbarrel*":"bolt barrel of the pump stands on the pad of the timing cover","pumpseat|pump":"back of the water pump goes into its bore in the front of the block","pumpseat|pumpseal":"seal ring of the water pump sits in its bore in the block","starter*|bell":"nose of the starter goes into its opening in the bell housing","manifold1|returnpipe":"exhaust return pipe is screwed into the manifold"})
json.dump(d,open(f,'w',encoding='utf8'),indent=1)
