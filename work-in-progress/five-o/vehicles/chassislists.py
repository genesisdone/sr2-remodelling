"""python chassislists.py : writes drawings.json and pieces.json of the running gear, straight down the maker's parts list (parts2003.pdf pages 4-6, 8, 20, 21).
The list comes first: names, numbers and what belongs together are read there; sizes and photos are then looked up under these numbers (partsizes.py, partphotos.json)."""
import json
from pathlib import Path
from enginelists import V,J,PDF,M,ph,spots_
N='none: '
U=M+'undercarriage/pictures/2008policep71/index.html'
def doc(shows,page):return [dict(kind='parts list',title='2003-2007 parts list, running gear',source=PDF,page=page,shows=shows),
 dict(kind='parts drawing',title='2003-2007 exploded drawings on the same pages',source=PDF,page=page,shows='every part beside its neighbours, in the order they go together'),
 dict(kind='assembly plan',title='Underside of a 2008 police car',source=U,page='PICT9106 to PICT9185',shows='where every part sits, what it is bolted to, routing of pipes and hoses'),
 dict(kind='service manual',title='2005 workshop manual, reading only',source='https://charm.li/Ford/2005/Crown%20Victoria%20V8-4.6L%20SOHC%20VIN%20W/Repair%20and%20Diagnosis/',page='suspension, brakes, steering, frame',shows='order of taking apart, tightening figures, wear limits')]
FRONT=doc('front suspension, front brakes, steering gear','pages 4, 5 and 6 of the file')
# part, number, page, pieces, joins, seen in, photo
X={}
X['FiveOFront']=(FRONT,[
('brake disc','3W1Z-1125-AA','page 5',['rotorF[LR]'],'slides over the five studs of the hub and is held by the wheel','undercarriage PICT9133','front_disc'),
('brake caliper with its pistons','6W1Z-2B120-AA right, 6W1Z-2B121-AA left (police)','page 5',['caliperF[LR]house','caliperF[LR]finger','caliperF[LR]bridge','caliperF[LR]piston*','caliperF[LR]bleed','caliperF[LR]pin*'],'slides on two pins in the anchor, reaches over the disc','undercarriage PICT9133',None),
('caliper anchor','6W1Z-2B292-AA right, 6W1Z-2B293-AA left','page 5',['caliperF[LR]anchor','caliperF[LR]bolt*'],'two bolts from behind into the ears of the knuckle','undercarriage PICT9133',None),
('brake pads','3W1Z-2001-BA (police)','page 5',['caliperF[LR]pad*'],'stand in the anchor on both sides of the disc','undercarriage PICT9133','front_pad'),
('brake hose','6W1Z-2078-AA, 6W1Z-2078-BA','page 5',['hoseF[LR]'],'from the caliper up to the bracket on the frame','undercarriage PICT9133','brake_hose'),
('hub with studs','5W1Z-1104-B, studs 5W1Z-1107-A','page 5',['hub[LR]','hubcarrier[LR]','studF[LR]*'],'bolted into the knuckle, five studs pressed in from behind','undercarriage PICT9133','wheel_hub'),
('front wheel sensor lead','3W1Z-2C204-BB','page 5',['sensorwire[LR]'],'plugged into the hub from behind, clipped along the hose','undercarriage PICT9133','abs_sensor_front'),
('splash shield','3W1Z-2K004-AA right, 3W1Z-2K005-AA left','page 5',['dust[LR]*'],'screwed to the knuckle behind the disc','undercarriage PICT9133','front_shield'),
('knuckle','5W1Z-3K185-A right, 5W1Z-3K186-A left','page 5',['knuckle[LR]','steerarm[LR]','ear[LR]*'],'stands between upper and lower ball joint, steering arm reaches forward to the tie rod','undercarriage PICT9128','knuckle'),
('upper control arm','6W1Z-3084-S right, 6W1Z-3085-M left','page 5',['armup[LR]*','ballup[LR]','ballupcup[LR]','bushup[LR]*'],'two bushes on the frame tower, ball joint into the top of the knuckle','undercarriage PICT9133','upper_arm'),
('lower control arm','5W7Z-3078-AB right, 5W7Z-3079-AB left (heavy duty)','page 5',['armlow[LR]','armrib[LR]*','balllow[LR]','balllowboot[LR]','bushlow[LR]','bump[LR]'],'one aluminium forging: front bush bolted into the crossmember, big bush behind in its bracket, ball joint outside','undercarriage PICT9128 and PICT9142','lower_balljoint'),
('rear bush of the lower arm','4W7Z-5A486-AB, 4W7Z-5A486-AA (police)','page 5',['bushbig[LR]','bushplate[LR]','bushplatebolt[LR]*'],'pushed on the rear pin of the arm, its plate bolted up against the frame','undercarriage PICT9142',None),
('shock absorber','4W7Z-18124-CA (police)','page 5',['shockF[LR]','shockeye[LR]'],'stands inside the spring, eye bolted to the lower arm','undercarriage PICT9133','shock'),
('coil spring','3W7Z-5310-AA (police)','page 5',['springF[LR]','springseat[LR]'],'sits on the collar of the shock absorber, its top against the mounting bracket','undercarriage PICT9133',None),
('shock mounting bracket','3W1Z-18183-AA','page 5',['topmount[LR]','topstud[LR]*'],'three studs up through the frame tower','undercarriage PICT9133',None),
('front stabilizer bar','6W1Z-5482-E (police)','page 5',['swayF','swaybush[LR]'],'runs across in front of the crossmember in two rubber bushes','undercarriage PICT9128 and PICT9139','swaybar_bush_front'),
('stabilizer link','6W1Z-5K484-AA','page 6',['swaylink[LR]'],'from the end of the bar down to the lower arm','undercarriage PICT9133','swaybar_link'),
('steering gear','7W1Z-3504-B','page 6',['racktube','racktower','rackinput','rackclamp[LR]','rackline*'],'bolted to the front of the crossmember in two rubber clamps','undercarriage PICT9128 and PICT9139','steering_rack'),
('dust boot of the steering gear','3W1Z-3K661-AA','page 6',['rackboot[LR]'],'clamped on the end of the gear and on the inner rod','undercarriage PICT9139','rack_boot'),
('inner tie rod','3W1Z-3280-BA','page 6',['tierod[LR]'],'screwed into the end of the rack inside the boot','undercarriage PICT9139','inner_tierod'),
('outer tie rod','3W1Z-3A130-BA, 3W1Z-3A130-BB','page 6',['tieend[LR]','tieadjust[LR]'],'screwed on the inner rod with a lock nut, its ball joint into the steering arm','undercarriage PICT9139','tierod_end'),
('lower steering column shaft','5W1Z-3B676-AA','page 7',['coltube','coupling'],'clamped on the input of the steering gear, goes up to the firewall','undercarriage PICT9133',None),
('grease cap and retainer nut','F1VY-1N135-A, F3LY-3B477-A','page 5',None,'covered by the wheel\'s centre cap, inside the hub'),
])
X['FiveORear']=(doc('rear brakes, axle, rear suspension','page 20 of the file'),[
('brake disc with drum','3W7Z-2C026-AA','page 20',['rotorR[LR]'],'slides over the five studs of the axle shaft and is held by the wheel','undercarriage PICT9165','rear_disc'),
('brake caliper','6W1Z-2552-AA right, 6W1Z-2553-AA left','page 20',['caliperR[LR]house','caliperR[LR]finger','caliperR[LR]bridge','caliperR[LR]piston*','caliperR[LR]bleed','caliperR[LR]pin*'],'slides on two pins in the anchor plate','undercarriage PICT9165','rear_caliper'),
('brake pads','4W1Z-2200-AA','page 20',['caliperR[LR]pad*'],'stand in the anchor on both sides of the disc','undercarriage PICT9165','rear_pads'),
('axle shaft flange with studs','6W1Z-4234-A, studs 3W1Z-1107-AA','page 20',['hubR[LR]','studR[LR]*'],'end of the axle shaft, five studs pressed in from behind','undercarriage PICT9165','axle_flange'),
('caliper anchor plate with shield','3W1Z-2B582-AA','page 20',['dustR[LR]*','caliperR[LR]anchor','caliperR[LR]bolt*'],'four bolts on the end flange of the axle tube','undercarriage PICT9165','rear_shield'),
('axle housing','6W1Z-4010-A','page 20',['housing','housrib*','axletube','axleend[LR]','upear[LR]*','bracketR[LR]','bracketRi[LR]','fill','ventline','shockbr[LR]','springperch[LR]','pinionflange'],'cast middle with a steel tube pressed in on each side; ears, spring seats and brackets are welded on','undercarriage PICT9160 and PICT9170','diff_case'),
('cover of the housing','F8AZ-4033-AA','page 20',['diffcover','coverbolt*'],'ten bolts on the back of the housing','undercarriage PICT9170','diff_cover'),
('brake hoses and lines on the axle','6W1Z-2A442-AA, 6W1Z-2A442-BA','page 20',['linehub[LR]','lineclip[LR]*'],'along the axle tube in clips to the calipers','undercarriage PICT9165',None),
('parking brake cable','none: parking brake cables stand in another section of the list, without a number read','page 20',['parkcable[LR]'],'into the lever behind the anchor plate','undercarriage PICT9165','brake_cable_rear'),
('shock absorber','4W7Z-18125-CA, nut 6W7Z-18A161-AA (police)','page 20',['shockR[LR]','shockReye[LR]','shocktop[LR]','shocktopnut[LR]*','shocknut[LR]*'],'stem through the frame above, eye on a stud of the axle bracket below','undercarriage PICT9165',None),
('coil spring','5W7Z-5560-AA (police)','page 20',['springR[LR]'],'between the seat on the axle and the rubber under the frame','undercarriage PICT9165','rear_spring'),
('upper control arm','5W1Z-5500-BA','page 20',['armU[LR]','armU[LR]bush*','armU[LR]eye*','armboltU[LR]*','armnutU[LR]*'],'bolted between two ears on the axle and in a pocket of the frame','undercarriage PICT9172','trailing_arm'),
('lower control arm','5W1Z-5A649-AA','page 20',['armR[LR]','armR[LR]bush*','armR[LR]eye*','armboltR[LR]*','armnutR[LR]*'],'bolted under the axle tube and in the frame bracket ahead of it','undercarriage PICT9172','trailing_arm'),
('lateral link','6W1Z-4264-B','page 20',['watts[LR]','wattsbush[LR]','wattsbolt[LR]*','wattsnut[LR]*','crankbolt[LR]*','wattsplate','wattspin','wattspinnut*','wattsbracket[LR]*'],'middle lever turns on a pin of the housing cover, a rod on each side goes out to the frame','undercarriage PICT9170 and PICT9175',None),
('rear stabilizer bar','3W1Z-5A772-AA, bracket 3W1Z-5486-AA','page 20',['swayR','swaybracketR[LR]','swayclampR[LR]'],'clamped on the axle in two rubber bushes','undercarriage PICT9175','swaybar_bush_rear'),
('stabilizer link','6W1Z-5664-AA','page 20',['swaylinkR[LR]'],'from the end of the bar up to the frame','undercarriage PICT9175',None),
('parking brake shoes, axle bearing, seal','6W1Z-2N712-A, 3W1Z-1225-AA, 3U2Z-1S177-AA','page 20',None,'inside the drum of the disc and the end of the axle tube, never seen'),
('rear axle bumper','3W1Z-4730-AA','page 20',None,'STILL TO BUILD: rubber stop between axle and frame, not on the model yet'),
])
X['FiveOFrame']=(doc('frame with its crossmembers, exhaust, fuel tank','pages 4, 8, 20 and 21 of the file'),[
('frame','6W7Z-5005-AA','page 4',['rail[LR]','over','crosskick','crossrear','crosstank','gusset[LR]*','tower*','mountarm[LR]*','joint'],'welded box rails, crossmembers and towers, one weldment','undercarriage PICT9124 to PICT9184',None),
('front crossmember','3W1Z-5019-AA','page 4',['crossfront'],'pressed channel across the noses of the rails','undercarriage PICT9139',None),
('crossmember No. 2','4W1Z-5C145-AA, bolts W707968-S426','page 4',['crossengine','enginefoot[LR]'],'one aluminium casting carrying the engine mounts, four large bolts up into the rails','undercarriage PICT9128 and PICT9142',None),
('crossmember braces','3W1Z-5A098-BA right, 3W1Z-5A099-BA left','page 4',['brace[LR]'],'from the crossmember back to the rail, a bolt at each end','undercarriage PICT9142',None),
('crossmember No. 3','5W7Z-5027-AA','page 4',['crossgear','gearend[LR]','gearbolt[LR]*'],'carries the gearbox mount, two bolts at each end into the rails','undercarriage PICT9143 and shaft picture PICT9464','gear_crossmember'),
('body mounts','none: body mounts stand in no section of this list','page 4',['mount[LR]*','mountpad[LR]*','mountbolt[LR]*'],'rubber discs above and below the arm of the frame, one bolt through the middle','undercarriage PICT9124',None),
('catalytic converters with pipes','5W1Z-5E212-BA right, 5W1Z-5E212-BB left','page 8',['cat[LR]','catshield[LR]','down[LR]','downflange[LR]','shieldleg[LR]*','hatnut[LR]*'],'flange on the exhaust manifold in front, clamp to the centre pipe behind','undercarriage PICT9160','catalyst'),
('oxygen sensors','5C5Z-9F472-BA, lower 5W6Z-9G444-BA','page 8',['oxygen[LR]','oxywire[LR]'],'screwed into the pipe behind the converter','undercarriage PICT9160','oxygen_sensor0'),
('centre pipe','4W7Z-5246-BA','page 8',['ypipe','pipe','clip*'],'both sides run together into one pipe, clamped to the converters','parts drawing single exhaust, page 8','exhaust_pipe_drawing'),
('muffler with tail pipe','6W7Z-5230-BC','page 8',['muffler','mufrib*','resonator','tail','tailin','hanger*','hangrub*'],'hangs in rubber loops from the frame, pipe over the axle to the rear bumper','undercarriage PICT9177','muffler'),
('fuel tank','6W1Z-9002-B, straps 3W7Z-9092-BA','page 21',['tank','strap*','pad*'],'two steel straps hold it up against the trunk floor behind the axle','undercarriage PICT9183',None),
('fuel pump and sender','6W1Z-9H307-B','page 21',['sender','senderline','senderring'],'lowered into the tank and locked with a ring','parts drawing, page 20',None),
('fuel filler pipe','5W7Z-9034-BA','page 21',['filler','fillervent'],'from the flap in the quarter panel down into the side of the tank','parts drawing, page 20',None),
('brake and fuel lines on the frame','none: pipes stand in no section of this list','page 4',['line*'],'run along the inside of the left rail in clips','undercarriage PICT9143',None),
('frame stabilizer rod','EOLY-5C024-A','page 4',None,'STILL TO BUILD: long thin rod beside the rail, not on the model yet'),
])
X['PoliceWheel']=(doc('steel wheel, centre cap, lug nuts, valve','pages 4 and 5 of the file'),[
('steel wheel','3W7Z-1007-F','page 5',['barrel','rim','rimback'],'pressed disc welded into a rolled rim, sits on the hub with five nuts','parts drawing, page 5','steel_wheel'),
('centre cap','3W7Z-1130-BA','page 5',['cap'],'snapped over the five lug nuts','parts drawing, page 5','hub_cap'),
('lug nuts','6W7Z-1012-CA','page 5',['lug*'],'five on the studs, seen through the holes of the cap','parts drawing, page 5','lug_nut'),
('valve stem','3W1Z-1700-XA','page 5',['valve'],'rubber stem pulled through its hole in the rim','parts drawing, page 5',None),
('tyre and balance weight','none: tyres and weights stand in no section of this list','page 5',['tyre','weight'],'tyre seated between the two lips of the rim, weight clipped on the outer lip','photo of the whole car, side view',None),
])
if __name__=='__main__':
 for m,(D,P) in X.items():
  L=[];Q={}
  for t in P:
   if t[3] is None:L.append(dict(part=t[0],number=t[1],drawing='parts list, '+t[2],**{'todo' if t[4].startswith('STILL') else 'left_out':t[4]}));continue # a part still to build keeps the check red
   q=dict(part=t[0],number=t[1],drawing='parts list, '+t[2],pieces=t[3],joins=t[4],seen_in=t[5]);k=t[6]
   if k:q['own_photo']=ph(k);w,h=J[k]['size'];q['match']=dict(photo=J[k]['file'],box=[0,0,w,h])
   L.append(q)
   for z in t[3]:Q[z]=dict(photo=(J[k]['file'] if k else t[5]),source=J[k]['source'] if k else U,shows=t[0]+': '+t[4])
  o=V/m/'R1';(o/'drawings.json').write_text(json.dumps(dict(documents=D,parts=spots_(m,L)),indent=1,ensure_ascii=False),encoding='utf8');(o/'pieces.json').write_text(json.dumps(Q,indent=1,ensure_ascii=False),encoding='utf8')
  print(m,len(L),'parts, without a photo of their own:',', '.join(t[0] for t in P if t[3] and not t[6]))
