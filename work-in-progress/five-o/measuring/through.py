"through.py CAM x|y|z VALUE  px,py ... : where the line of sight through a pixel meets a plane"
import json,sys,numpy as np
from scipy.spatial.transform import Rotation as Ro
C=json.load(open('@SHEETS@/casefit.json'))['cams']
def cam(c):q=np.array(C[c]);R=Ro.from_rotvec(q[:3]).as_matrix();return R,-R.T@q[3:6],np.exp(q[6]),q[7:9]
def thr(c,px,ax,val):
 R,e,f,pp=cam(c);d=R.T@np.array([(px[0]-pp[0])/f,(px[1]-pp[1])/f,1.]);k='xyz'.index(ax);return e+d*(val-e[k])/d[k]
if __name__=='__main__':
 for a in sys.argv[4:]:p=tuple(map(float,a.split(',')));print(a,thr(sys.argv[1],p,sys.argv[2],float(sys.argv[3])).round(0))
