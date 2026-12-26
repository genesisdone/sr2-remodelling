"python plover.py OUT photo:x0,y0,x1,y1 ... : castings of the intake top drawn through the solved cameras"
import sys;from pl import *
K='@MODELS@/Vehicles/cast/'
def m(n,c,l=0):z=np.load(K+n+'.npz');return z['V%d'%l],z['F%d'%l],c
M=[m('intakehead','#c9c6bf'),m('throttle','#aaa396'),m('idlebody','#c2bfb8'),m('returnvalve','#6a6560')]
if __name__=='__main__':
 b={};v=[]
 for a in sys.argv[2:]:
  n,_,q=a.partition(':');v.append(n)
  if q:b[n]=[int(i) for i in q.split(',')]
 over(M,v,sys.argv[1],b)
