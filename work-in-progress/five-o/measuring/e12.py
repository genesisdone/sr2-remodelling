import sys
sys.path.insert(0,"@TEMP@")
from edx import ed
ed('enginetop.py',[("3.6,n=6 if lod<2 else 4,k=14 if lod<2 else 5,upto=2,lean=.5)","3.6,n=6 if lod<2 else 3,k=14 if lod<2 else 5,upto=2,lean=.5)")])
s=open('beltparts.py',encoding='utf8',newline='').read()
a=s.index("  if lod<1:\n   for j,m in enumerate((122") if "  if lod<1:\n   for j,m in enumerate((122" in s else s.index("  if lod<1:\r\n   for j,m in enumerate((122")
b=s.index("low=False)",a)+len("low=False)")
nl='\r\n' if '\r\n' in s else '\n'
new=nl.join(["  for j,m in enumerate((122,148,172,231,250,270,292,314)): # one row of cooling fins behind each window",
"   with part(f'altsink{j}',2):",
"    for k,e in enumerate((-.093,0,.093) if lod<2 else (0,)):",
"     w_=D_(m)+e;u=b.x*cos(w_)+b.y*sin(w_);v=np.cross(b.z,u);c=b(44*cos(w_),44*sin(w_),(32.6,33,33.6)[lod]);h=(.55,.55,1.6)[lod];q=lambda x,y,z:c+u*x+v*y+b.z*z",
"     for F in ([q(-7.5,-h,0),q(7.5,-h,0),q(7.5,h,0),q(-7.5,h,0)],)+(([q(-7.5,-h,-4),q(7.5,-h,-4),q(7.5,-h,0),q(-7.5,-h,0)],[q(7.5,h,-4),q(-7.5,h,-4),q(-7.5,h,0),q(7.5,h,0)]) if lod<2 else ()):loose_quad('altsink',F)"])
print(s[a:b][:200]);open('@SHEETS@/new.txt','w').write(new)
