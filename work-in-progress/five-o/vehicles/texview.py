"python texview.py NAME part-slug... : several part sheets under each other -> modelling-temp/c.jpg"
import sys
from PIL import Image
n=sys.argv[1];F=[f if '/' in f else f'{n}/R1/proof/paint/{f}.jpg' for f in sys.argv[2:]];I=[Image.open(f) for f in F];w=1800;h=w*900//2720;o=Image.new('RGB',(w,h*len(I)))
for k,i in enumerate(I):o.paste(i.resize((w,h),3),(0,h*k))
o.save('@TEMP@/c.jpg',quality=90)
