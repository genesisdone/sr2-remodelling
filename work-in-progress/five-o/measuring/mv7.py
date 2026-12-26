import sys,re;sys.path.insert(0,"@TEMP@")
from edx import ed
s=open('cast/v8block.py',encoding='utf8').read();i=s.rindex(" return C\n",0,s.index("if __name__"))
s=s[:i]+" d=A(2**-.5,0,-2**-.5)\n for x,z in((207.2,67.8),(148.9,9.5)):e=A(x,-477.4,z);C.cut(cyl(e+d*.2,e+d*44,12.4,.4),.5);C.cut(cyl(e-d*16,e+d*4,3.6,.3),.5)\n"+s[i:]
s=s.replace("(15000,","(14200,");print(re.findall(r"save\('v8block'.*",s));open('cast/v8block.py','w',encoding='utf8',newline='').write(s)
s=open('cast/v8cover.py',encoding='utf8').read();i=s.rindex(" return C\nif __name__")
s=s[:i]+" d=A(R2,0,-R2)\n for x,z in((207.2,67.8),(148.9,9.5)):e=A(x,-477.4,z);C.cut(cyl(e+d*.2,e+d*44,12.4,.4),.5)\n"+s[i:];open('cast/v8cover.py','w',encoding='utf8',newline='').write(s)
ed('cast/v8manifold.py',[("C.add(box((s*187,a-s*12,FACE+5),(8,11,5),1.6),5)","C.add(box((s*187,a-s*12,FACE+9.5),(8,11,4.5),1.6),5)"),("(10500,4700,1900,700)","(10000,4300,1560,560)"),("(3200,1450,600,230)","(2500,900,390,150)")])
s=open('cast/v8side.py',encoding='utf8').read();s=s.replace("pump,.75,(3000,1350,560,210)","pump,.75,(2700,1000,420,160)").replace("adapter,.9,(3000,1350,560,210)","adapter,.9,(2600,950,400,150)");open('cast/v8side.py','w',encoding='utf8',newline='').write(s)
s=open('cast/v8head.py',encoding='utf8').read();i=s.rindex(" return C");print(s[max(0,i-300):i+40])
s=s[:i]+" C.cut(box((-52,-239.5,-12),(24,262,11.7),.3),.3) # nothing hangs below the joint on the inner side\n"+s[i:];open('cast/v8head.py','w',encoding='utf8',newline='').write(s)
ed('enginetop.py',[("e=B(s,-52,134,194)","e=B(s,-58,134,194)"),("(-301,24,140),(-274,-30,76)],10.5,n=8,k=22","(-301,24,140),(-274,-36,76)],10.5,n=8,k=17")])
