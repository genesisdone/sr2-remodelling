import json,sys
from PIL import Image
R=sys.argv[1];S=sys.argv[2];U='https://www.powertrainproducts.net/wp-content/uploads/2022/03/ford-cng-4.6l-v8-remanufactured-engine-1996-2002%s.jpg'
b='mcp-Claude_Browser-blob-'
W=[('block_left',b+'1798191737796-mu3e21.png','-3',None,'left side of the bare iron block, police 4.6 engine: cylinder walls, three core plugs, side bolts, bosses, skirt'),
('block_right',b+'1798191737796-t0fb7n.png','-4',None,'right side of the bare iron block, police 4.6 engine: oil filter pad, three core plugs, starter side, knock-out bosses'),
('longblock_left',b+'1798191718894-fmhktr.jpg','-3',None,'left side of the engine without covers or manifold: head with four exhaust ports, block, oil pan'),
('longblock_right',b+'1798191718895-5sutxn.jpg','-4',None,'right side of the engine without covers or manifold: head, block, oil pan with drain plug'),
('longblock_rear',b+'1798191718895-zbvela.jpg','-2',None,'rear of the engine: block flange with its ribs, starter opening, seal carrier, crankshaft end, both head ends'),
('longblock_front',b+'1798191737796-yw27tp.jpg','-5',None,'front of the engine: timing cover with all its studs, water pump hole, block top'),
('longblock_top',b+'1798191718895-gqvab0.jpg','-1',None,'top of the engine: valley of the block, both intake faces, cam ends'),
('longblock_under',b+'1798191737796-dflj3z.jpg','',None,'underside: oil pan with its beads and bolts, block skirts and mount pads from below')]
J=json.load(open(S+'/single.json',encoding='utf8'))
for k,f,n,c,t in W:
 im=Image.open(R+'/'+f).convert('RGB');im=im.crop(c) if c else im;im.save(f'{S}/{k}.png');J[k]={'file':k+'.png','source':U%n,'shows':t,'size':list(im.size)};print(k,im.size)
json.dump(J,open(S+'/single.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
