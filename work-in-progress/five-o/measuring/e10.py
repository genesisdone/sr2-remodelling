import json,sys
sys.path.insert(0,"@TEMP@")
from edx import ed
ed('beltparts.py',[("  with part('altregwall',2):pass\n","""  if lod<2: # alternator200_grille.png: three-cornered frame from the grille to a hole beside the middle; cooling fins behind every window
   slab('altregtri','altcase',rounded(ccw([(-28,-4),(-12,-15.5),(-12,15.5),(-28,4)]),[4,1,1,4],3 if lod<1 else 1),7.4,g.at(0,0,-3.4),b=.4 if lod<1 else 0,upto=1,tol=.3)
   for j,s in enumerate((-1,1)):p0,p1=A(-26.4,s*4.4,0),A(-7.4,s*17.2,0);u=unit(p1-p0);box(f'altregrib{j}','altcase',g(*((p0+p1)/2),4.4),float(np.linalg.norm(p1-p0)),1.7,1.7,.4,x=g.x*u[0]+g.y*u[1],y=-g.x*u[1]+g.y*u[0],n=1,upto=1,low=False)
   disc('altreghole','plasticdark',g(-24,0,4.1),[(2.5,-.5),(2.5,.15),(0,.15)],g.z,12,upto=1,tol=2.)
  if lod<1:
   for j,m in enumerate((122,148,172,231,250,270,292,314)):
    for k,e in enumerate((-.093,0,.093)):w_=D_(m)+e;v=b.x*cos(w_)+b.y*sin(w_);box(f'altsink{j}{k}','brightsteel',b(44*cos(w_),44*sin(w_),30.2),15,1.1,4.6,0,x=v,y=np.cross(b.z,v),n=1,upto=0,low=False)
""")])
s=open('enginelists.py',encoding='utf8',newline='').read()
s=s.replace("['altregpit','altgrille*','altreg']","['altregpit','altgrille*','altreg','altregtri','altregrib*','altreghole']").replace("'altbar*','altback*'","'altbar*','altsink*','altback*'",1);open('enginelists.py','w',encoding='utf8',newline='').write(s)
f='V8Drive/R1/model.json';d=json.load(open(f,encoding='utf8'));print(list(d['views']));d['views']['altb']=[[.15,1,.25],[0,-.5,.332],.2,1000,1000];d['views']['altb2']=[[.5,.8,.6],[.02,-.49,.34],.14,1000,1000];json.dump(d,open(f,'w',encoding='utf8'),indent=1)
