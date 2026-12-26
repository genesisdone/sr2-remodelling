"camshot.py RAW.npz OUT.jpg KEY... : the raw body through the solved cameras, beside the photos"
import sys;sys.path.insert(0,'@SHEETS@')
from through import *
import pyvista as pv
from PIL import Image
PH=dict(CL='case_left',CU='case_left_up',CT='case_left_top',GL='gearbox_left',CR='case_right',GR='gearbox_right',RU='case_right_up',RR='case_rear',UN='case_under',F1='case_front',F2='case_front2')
J=json.load(open('@PHOTOS@/single/single.json',encoding='utf8'));z=np.load(sys.argv[1]);me=pv.PolyData(z['V'].astype(float),np.c_[np.full(len(z['F']),3),z['F']].ravel()).compute_normals(split_vertices=True,feature_angle=40);O=[]
for c in sys.argv[3:]:
 im=Image.open(J[PH[c]]['file']).convert('RGB');w,h=im.size;R,e,f,pp=cam(c);k=720/max(w,h);W=int(2*max(pp[0],w-pp[0])*k)+2;H=int(2*max(pp[1],h-pp[1])*k)+2
 p=pv.Plotter(off_screen=True,window_size=(W,H));p.set_background('white');p.add_mesh(me,color='#b9bbbd',specular=.5,specular_power=16);p.remove_all_lights();[p.add_light(pv.Light(position=q,intensity=i,light_type='camera light')) for q,i in(((-1.2,1.6,.6),.8),((1.5,.4,.8),.35),((0,-1.4,.7),.25))]
 p.camera.position=e;p.camera.focal_point=e+R[2]*500;p.camera.up=-R[1];p.camera.view_angle=float(np.degrees(2*np.arctan(H/2/(f*k))));p.camera.clipping_range=(20,5000);a=Image.fromarray(p.screenshot(return_img=True));p.close()
 x0,y0=int(W/2-pp[0]*k),int(H/2-pp[1]*k);a=a.crop((x0,y0,x0+int(w*k),y0+int(h*k)));o=Image.new('RGB',(a.width*2,a.height));o.paste(im.resize(a.size,3),(0,0));o.paste(a,(a.width,0));O.append(o)
W=max(o.width for o in O);s=Image.new('RGB',(W,sum(o.height for o in O)),'white');y=0
for o in O:s.paste(o,(0,y));y+=o.height
s.save(sys.argv[2],quality=88)
