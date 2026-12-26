import numpy as np
P=np.load('@SHEETS@/egrshape_8.npz')['P'];A=np.array([-91.8,-209.5+41,431-34.])
def placed(Q,deg):
 u=Q[1]-Q[0];u/=np.linalg.norm(u);y=np.array([0,1.,0]);v=np.cross(u,y);V=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);R=np.eye(3)+V+V@V/(1+u@y);q=(Q-Q[0])@R.T;a=np.radians(deg);M=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]);return q@M.T+A
if __name__=='__main__':
 for nm,Q in(('solved',P),('mirror',P*[1,1,-1])):
  print(nm)
  for d in range(0,360,10):
   w=placed(Q,d);e=w[-1]-w[-2];e/=np.linalg.norm(e)
   if w[-1][2]<120 and w[-1][0]<-120:print(d,'end',w[-1].round(),'points',e.round(2),'most rear',w[:,1].max().round(),'elbow',w[-2].round())
