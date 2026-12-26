from PIL import Image
S='@PHOTOS@/single/';P=lambda k:Image.open(S+k+'.png').convert('RGB');C=lambda k:Image.open(f'cb_{k}.png').convert('RGB')
o=Image.new('RGB',(1840,1440))
for i,(k,p,b) in enumerate((('l','block_left',(150,430,1070,790)),('r','block_right',(90,440,1010,800)))):
 o.paste(P(p),(0,i*720));o.paste(C(k).crop(b),(0,i*720+360))
o.paste(P('longblock_rear').resize((910,772)),(930,0));q=C('b');o.paste(q.resize((740,658)),(1010,782));o.save('cbs.jpg',quality=90)
a=P('longblock_top').crop((380,140,760,900));t=C('t');o=Image.new('RGB',(1700,860));o.paste(a.resize((430,860)),(0,0));o.paste(t.resize((860,860)).crop((150,0,710,860)),(440,0));o.paste(C('q').resize((690,533)),(1005,0));o.save('cbt.jpg',quality=90)
