"""python doorlists.py : writes drawings.json and pieces.json of both door models (one place, so the two stay alike)."""
import json
from pathlib import Path
V=Path(__file__).resolve().parent;M='https://www.idmsvcs.com/2vmod/'
H=M+'doorhinge/replace/pictures/index.html';L=M+'doorlatch/';S=M+'lightedswitches/index.html'
W='https://www.policeinterceptor.com/pdf/2009CrownVicModifierguide.pdf'
import sys
PDF=json.loads((V/'manual_source.json').read_text()) if (V/'manual_source.json').is_file() else None
P=[ # part, drawing page, pieces, joins, seen_in, close_up, features; or left_out
('door shell with window frame','page 14',['door[FR]*','frame*','shoulder*','doorin*'],'one welded pressing: skin folded round the edge of the inner panel, window frame part of it, roof edge covered by the door','w1_10.jpg, hinge pictures 4 and 79-82'),
('side moulding','page 14',['mould*'],'softly rounded strip glued to the skin, square where the doors meet, a round end towards the wheel arch','cv067.jpg, cd00.jpg'),
('outer belt moulding','page 14',['belt[FR]*'],'clipped over the top edge of the skin, its lip lies on the glass','cd00.jpg'),
('inner belt weatherstrip','page 14',['beltin*'],'pushed onto the top edge of the inner panel, its lip lies on the glass','w1_11.jpg'),
('upper door moulding','page 14',['winstrip*'],'black strip clipped round the window opening, ends at the belt moulding','cd00.jpg, cd13.jpg'),
('door window glass and run','page 14',['glass*','run*'],'glass slides in a rubber run seated in the frame, bottom edge goes down behind the belt strips','hinge pictures 79-82'),
('weatherstrip on the door','page 15',['seal*'],'one closed rubber loop pressed into the step of the inner panel','w1_10.jpg, hinge pictures 121 and 122'),
('trim panel','page 15',['card*','pad*','cornercover*','cornerpress*'],'moulded card held to the inner panel by push pins, hooked over the inner belt edge; padded fields sit in it with open seams','w1_11.jpg'),
('trim panel push pins','page 15',['clip*'],'pushed through the card into square holes of the inner panel','hinge pictures 79 and 80'),
('lock knob and grommet','page 15',['lockknob*','lockgrommet*'],'knob screwed on the lock rod, slides through the grommet snapped into the top of the card','w1_11.jpg','w1_11.jpg at (559,945)',[('smooth pin with a rounded top','lockknob*'),('round dish with a collar round the pin','lockgrommet*'),('sits in the top face of the card near the latch','lockknob*')]),
('inside handle with bezel','page 15',['bezel*','innercup*','cupplate*','cupscrew*','innerlever*','leverpin*'],'bezel snaps into the card, lever turns on a pin at its front end and pulls the latch rod','w1_11.jpg, w1_10.jpg','w1_10.jpg at (760,850)',[('bezel with a rounded opening','bezel*'),('dark sunk cup behind the lever','innercup*'),('light moulded plate in the cup','cupplate*'),('curved lever hinged at the front','innerlever*'),('hinge pin','leverpin*')]),
('outside handle','page 15',['handle*'],'pad bolted through the skin over a rubber gasket, flap hinged at its upper edge, finger room pressed into the skin below','cd00.jpg, cd13.jpg','cd00.jpg at (1150,935)',[('C-shaped pad with a rounded front end','handlepad*'),('separate flap with an open seam round it','handleflap*'),('gasket showing as a thin line round the pad','handlegasket*'),('finger room pressed into the door skin','door[FR]*')]),
('door hinges, upper and lower','page 15',['hinge*'],'two ears bolted to the front edge of the door, turning on a pin in the bracket on the body','hinge pictures 87, 90, 97 and 137','hinge picture 97, '+H,[('two ears, each bent over into the arm that holds the pin','hingeear*'),('plate with a hole joining the arms behind the pin','hingeweb*'),('pin with a head at both ends','hingepin*'),('flange bolts','hingebolt*')]),
('harness boot','page 15',['boot*'],'rubber boot in soft folds, its flared collar snapped into the round hole between the hinges, broad flange on the body','hinge pictures 91 and 148'),
('door latch','page 15',['latch*'],'latch inside the door, held by three flat star-socket screws through the edge; its mouth lies sunk behind an opening in the painted edge, towards the cabin','hinge picture 121, latch pictures 2202-2209','dcp_2202.jpg, '+L,[('gold-lined mouth sunk in the painted edge','latch[FR]*'),('fork in the mouth','latchfork*'),('stop beside the fork','latchslot*'),('three star-socket screws','latchscrew*')]),
('outer panel lock actuator, rods, cable, moisture shield, regulator, motor, harness','pages 15 and 16',None,'inside the closed door, behind the trim card'),
('upper door trim','page 15',None,'not fitted to the police car: the painted frame is visible in w1_11.jpg'),
('edge guard and spotlight moulding','page 14',None,'dealer extra, not on the original of the game nor on the photographed cars'),
]
F=[
('mirror assembly','page 14',['mirror[LR]','mirrorfoot*','mirrorarm*','mirrorface*'],'foot screwed through the front corner of the window frame, the shell folds on the arm','w1_10.jpg, w1_11.jpg','w1_11.jpg at (1140,750)',[('shell deeper outside than inside','mirror[LR]'),('rim standing round the set-back glass','mirrorface*'),('triangular foot in the window corner','mirrorfoot*'),('arm between foot and shell','mirrorarm*')]),
('armrest','page 15',['armpad*'],'soft pad laid into the recess of the hard lower panel, an open seam round it','w1_11.jpg'),
('window switch, lock switch and their plate','page 15',['switchplate*','switchwell*','switchkey*'],'keys sit in sunk wells of the plate, the plate snaps onto the front half of the armrest','w1_10.jpg, w1_11.jpg','driversmasteractual1.jpg, '+S,[('pill-shaped keys with a dished top','switchkey*'),('white arrows at both ends','switchkey*mark'),('open slot round each key, dark inside','switchwell*'),('four window keys, a lock key and a lockout key','switchkey*')]),
('mirror switch','page 15',['mirrorwell*','mirrorkey*','mirrorslide*'],'square knob in the middle of its own thin plate at the front of the switch plate','w1_10.jpg','w1_10.jpg at (825,797)',[('square knob standing out of the plate','mirrorkey*'),('four arrows','mirrorkey*mark'),('thin plate with a rolled rim and an open slot round the knob','mirrorwell*')]),
('speaker grille','page 15',['grille*'],'woven grille in a narrow rim of the lower card beside the inside handle, the speaker is behind it','w1_11.jpg, hinge picture 79 (the round hole)','w1_11.jpg at (1140,1125)',[('narrow rounded rim that runs to a point at the front','grilleframe*'),('grille lying lower than its frame','grille[LR]'),('woven texture with dark holes','paint: speaker')]),
('map pocket','page 15',['pocket*','kickfield*'],'deep hollow moulded into the hard lower panel with an arched upper edge and a broad lip, raised scuff field on the outside','w1_11.jpg'),
('luggage lid switch','page 15',['release*'],'block moulded in the back of the driver pocket, round button in a sunk ring, blank cover beside it','w1_11.jpg','w1_11.jpg at (1055,1370)',[('round button standing in a rounded ring','releasering*'),('open slot between button and ring','releasebutton*'),('block it sits in','releaseblock*'),('blank cover beside it','releasecover*')]),
('courtesy lamp','page 15',['doorlamp*','doorlampseal*'],'red lens snapped into an opening at the rear end of the card','w1_11.jpg','w1_11.jpg at (590,1433)',[('red lens level with the panel','doorlamp*'),('dark open joint round the lens','cardlow*'),('fine ribs in the lens','paint: lampred')]),
('front lock cylinder','page 15',['keycylinder*'],'pushed through the rear end of the handle pad, held by a clip inside','cd00.jpg','cd00.jpg at (1055,930); pair of this maker\'s door cylinders with keys, https://www.ebay.com/itm/221465358317; the part itself, https://www.fordpartsdeal.com/oem/ford~cylinder-assembly-lock~6w3z-5421991-a',[('dished ring','keycylinder*'),('level key slot running into the crescent gap of the spring shutter','keycylinder*'),('sits in the wide rear end of the pad','keycylinder*')]),
('keyless pad','page 15',None,'only on the civilian car, not on the police car in cd00.jpg'),
]
R=[
('division bar and small rear pane','page 16',['bar[LR]*','barin*'],'rubber-lined bar from the frame down behind the belt strip, between the two panes','cd00.jpg, cd13.jpg'),
('blanked hole of the rear window control','page 15',['blank*'],'pill-shaped plug pushed into the hole where the civilian car has its window key','police modifier guide','police modifier guide, rear door controls',[('pill-shaped plug','blank*'),('softly rounded rim lying on the console','blank*'),('same grain as the card','paint: plastic')]),
('window bars','page 11',['windowbar*','barrail*','barbolt*'],'six bars welded to a flat lower rail bolted to the inner panel and to a rail under the roof edge','cd13.jpg'),
('kick plate','page 11',['kickplate*','kickbolt*','kickfield*'],'steel mesh plate over the carpeted field of the lower card, eight bolts through its edge into the inner panel','original of the game: mesh field on the rear door cards'),
('ashtray plate','page 16',['ashplate*','ashlid*'],'cover snapped into the hole of the ashtray in the lower moulding','rearcard_whole.png'),
('armrest','page 16',['armpad*','armfront*'],'soft pad and hard front half screwed to the card, a seam between them, pull cup on top and finger recess below','rearcard_whole.png'),
]
import doormatch
NR=json.loads((V/'partnumbers.json').read_text(encoding='utf8'))
G=json.loads((V/'door_sources.json').read_text(encoding='utf8'))
for name,X in(('FiveODoors',P+F),('FiveODoorsRear',P+R)):
 D=dict(documents=G['documents'],parts=[]);Q={}
 for t in X:
  if t[2] is None:D['parts'].append(dict(part=t[0],drawing='2003-07 parts drawings, '+t[1],left_out=t[3]));continue
  q=dict(part=t[0],drawing='2003-07 parts drawings, '+t[1],pieces=t[2],joins=t[3],seen_in=t[4])
  if len(t)>5:q.update(close_up=t[5],features=[dict(what=a,on=b) for a,b in t[6]])
  if 'lock cylinder' in t[0]:q['slot']=dict(shape='level slot running into the crescent gap at the free edge of the spring shutter',mm=[9.9,2.6],depth=5)
  rear=name.endswith('Rear');mm={**doormatch.M,**(doormatch.REAR if rear else {})};oo={**doormatch.OWN,**(doormatch.OWNR if rear else {})}
  if t[0] in mm:q['match']=mm[t[0]]
  if t[0] in oo:q['own_photo']=oo[t[0]]
  D['parts'].append(q);pic=t[4].split(',')[0]
  for k in t[2]:Q[k]=dict(photo=t[5] if len(t)>5 else t[4],source=G['photos'].get(pic) or doormatch._S.get(pic[:-4],{}).get('source') or next(v for z,v in G['photos'].items() if t[4].startswith(z)),shows=t[0]+': '+t[3])
 f=V/'partfin'/(name+'.json');S=json.loads(f.read_text(encoding='utf8')) if f.is_file() else {}
 for q in D['parts']:
  if q['part'] in NR[name]:q['number']=NR[name][q['part']] # off the maker's parts list, pages 15-17
  if q['part'] in S:q['paint']=S[q['part']]
 (V/name/'R1/drawings.json').write_text(json.dumps(D,indent=1,ensure_ascii=False),encoding='utf8');(V/name/'R1/pieces.json').write_text(json.dumps(Q,indent=1,ensure_ascii=False),encoding='utf8');print(name,len(D['parts']),'parts')
