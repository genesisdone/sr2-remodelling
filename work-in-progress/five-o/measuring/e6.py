import json,sys
sys.path.insert(0,"@TEMP@")
from edx import ed
ed('drivetrain.py',[("[(50,-2),(50,8.4),(46,11.8),(36.4,9),(34,4),(0,4)]","[(50,-2),(50,11),(42,11),(39,4),(0,4)]"),("least=(2,5) if lod!=2 else (6,5),tol=1. if lod!=2 else .5)","least=(2,5) if lod!=2 else (8,5),tol=1. if lod!=2 else .3)")])
ed('engineparts.py',[("a=np.linspace(0,2*pi,(38,25)[lod])","a=np.linspace(0,2*pi,(45,25)[lod])")])
ed('intakeparts.py',[("s*(117 if s>0 else 118)","s*(115.5 if s>0 else 118)")])
f='AutoGearbox/R1/fit.json';d=json.load(open(f,encoding='utf8'))
for y in(-.941,-2.332):
 for a,b in((.0361,0),(0,.0361),(0,-.0361),(-.0361,0)):d['facets'].insert(1,{'at':[a,b,y],'within':.009,'photo':'single/shop_5w7z4602a_3.png','why':'the ears of the fork are round at the end and run out in two straight flanks, as in the photo'})
json.dump(d,open(f,'w',encoding='utf8'),indent=1,ensure_ascii=False)
