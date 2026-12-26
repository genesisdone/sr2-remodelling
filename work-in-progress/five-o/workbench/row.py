import sys
from PIL import Image
out,h,*a=sys.argv[1:];h=int(h);L=[Image.open(x).convert('RGB') for x in a];L=[i.resize((round(i.width*h/i.height),h)) for i in L];o=Image.new('RGB',(sum(i.width for i in L),h));x=0
for i in L:o.paste(i,(x,0));x+=i.width
if o.width>2500:o=o.resize((2500,round(h*2500/o.width)))
o.save('@TEMP@/'+out,quality=90)
