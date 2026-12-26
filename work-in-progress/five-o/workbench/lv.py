import sys
from PIL import Image
S='@TEMP@/';h=int(sys.argv[1]);V=sys.argv[2:];o=[]
for l in range(4):
    r=[Image.open(f'proof/{v}_soft_wear{l}.png').convert('RGB') for v in V];r=[i.resize((i.width*h//i.height,h)) for i in r];w=Image.new('RGB',(sum(i.width for i in r),h));x=0
    for i in r:w.paste(i,(x,0));x+=i.width
    o.append(w)
a=Image.new('RGB',(o[0].width,4*h))
for i,w in enumerate(o):a.paste(w,(0,i*h))
a.save(S+'lv.jpg')
