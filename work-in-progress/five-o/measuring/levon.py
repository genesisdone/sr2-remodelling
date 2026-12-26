from pl import *
z=np.load('levcam.npz');W.update({'4647':(1199,655),'4649':(1199,751),'4633':(975,899)})
for v in('4647','4649','4633'):CAM[v]=z[v]
