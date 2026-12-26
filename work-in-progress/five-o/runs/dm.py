t=open('doorfit.py',encoding='utf8').read()
x="(190-u)*.32*e) for u,v in q]";assert t.count(x)==1
t=t.replace(x,"((190-u)*.32+21)*e) for u,v in q]");x="[(183,30),(318,58),(175,238)]";assert t.count(x)==1;t=t.replace(x,"[(183,30),(306,58),(175,238)]")
open('doorfit.py','w',encoding='utf8').write(t)
m=open('doormatch.py',encoding='utf8').read()
m=m.replace("def mt(photo,box,front,**k):return dict(photo=photo,box=box,front=front,side='*L*',**k)","def mt(photo,box,front,side='*L*',**k):return dict(photo=photo,box=box,front=front,side=side,**k)")
def cut(key):
 global m
 i=m.index("'"+key+"':mt(");j=m.index("\n",i);m=m[:i]+m[j+1:]
for k in('inside handle with bezel','mirror assembly','window switch, lock switch and their plate','mirror switch','luggage lid switch'):cut(k)
i=m.rindex("}")
m=m[:i]+'''}
SG=PH+'single/';CV=PH+'cv067.jpg';OUT=[1,0,0];TOP=[-.25,0,1];X10=PH+'w1_10.jpg'
pts=lambda k,*q:[(round(x/k,1),round(y/k,1)) for x,y in q]
M.update({
'inside handle with bezel':mt(SG+'inhandle.png',[0,0,400,282],IN,level=[lv('bezel*','pad*',0,'frame level with the padded fields round it (w1_11.jpg)',1.5),lv('innerlever*','bezel*',-2,'black lever lies just inside the opening, its grip swelling up to the level of the frame',4.),lv('innercup*','bezel*',-26,'deep hollow of the same plastic as the frame',9.),lv('cupplate*','innercup*',7,'collar of the screw standing up from the floor of the hollow',3.)],
 size=[dict(on='innerlever*',of=['innerlever*','innercup*','cupplate*','cupscrew*'],wide=.97,high=.92,tol=.12)],outline=[ol('innerlever*',*pts(2.5,(90,120),(335,150),(345,350),(620,390),(880,430),(895,560),(860,590),(500,545),(180,495),(120,465),(100,400),(88,330)),same=.86,squeeze=1.35)]),
'mirror assembly':mt(SG+'mirror.png',[0,0,227,180],[0,1,0],'*R*',level=[lv('mirrorface*','mirror[LR]',-2.5,'glass lying a little behind the broad rounded rim, a dark line round it',3.),lv('mirrorarm*','mirrorfoot*',4,'arm grows out of the triangular foot',30.)],
 outline=[ol('mirror[LR] mirrorface*',*pts(3.61,(292,300),(310,232),(370,197),(480,190),(620,214),(722,256),(768,320),(777,400),(757,470),(700,508),(600,524),(480,528),(385,522),(325,490),(296,420),(288,360)),same=.93),ol('mirrorface*',*pts(3.61,(330,300),(355,243),(405,223),(500,221),(620,241),(698,275),(721,325),(717,390),(694,447),(640,477),(540,488),(445,477),(383,440),(345,380)),same=.93)]),
'window switch, lock switch and their plate':mt(X10,[700,760,860,880],TOP,level=[lv('switchkey*','switchplate*',2,'dished black keys filling their openings, a little above the plate',2.2),lv('switchwell*','switchplate*',0,'the keys sit in the plate without a raised collar',1.)],
 size=[dict(on='switchkey[LR]5',of=['switchplate*','switchkey*','switchwell*','mirrorkey*','mirrorwell*','mirrorslide*'],wide=.27,high=.13,tol=.16)]),
'mirror switch':mt(SG+'mirrorswitch.png',[0,0,255,305],[0,0,1],level=[lv('mirrorkey*','mirrorwell*',9,'square knob standing well out of the plate (mirrorswitch_side.png)',5.),lv('mirrorwell*','switchplate*',2,'thin plate with a rolled rim lying on the console',2.),lv('mirrorslide*','mirrorwell*',4,'rounded pin standing out of its slot',4.)],
 size=[dict(on='mirrorkey[LR]',of=['mirrorkey*','mirrorwell*','mirrorslide*'],wide=.5,high=.45,tol=.2)],outline=[ol('mirrorkey* mirrorwell* mirrorslide*',(20,985),(60,985),(795,985),(797,1340),(735,1905),(85,1905),(18,1340),same=.93)]),
'luggage lid switch':mt(W,[1000,1320,1160,1420],IN,level=[lv('releasebutton*','releaseblock*',2.5,'shiny button standing out of its round black ring (single/lidswitch.png)',2.5)],size=[dict(on='releasebutton*',of='releasecover*',wide=.52,high=.52,tol=.2)]),
'door shell with window frame':mt(CV,[690,400,1110,800],OUT,outline=[ol('door[FR]* mould* handle* keycylinder*',(711,574),(700,600),(695,640),(693,700),(698,750),(709,793),(1077,794),(1071,750),(1070,700),(1073,650),(1079,576),(900,578),same=.93)]),
'side moulding':mt(CV,[690,690,1075,730],OUT,size=[dict(on='mould*',of=['door[FR]*','mould*'],wide=.97,high=.105,tol=.12)]),
'outer belt moulding':mt(CV,[738,565,1085,585],OUT,size=[dict(on='belt[FR]*',of=['door[FR]*','mould*'],wide=.878,tol=.05)]),
'inner belt weatherstrip':mt(W,[380,900,1290,960],IN,size=[dict(on='beltin*',of='glass*',wide=1.,tol=.14)]),
'upper door moulding':mt(CV,[740,420,1110,585],OUT,size=[dict(on='winstrip*',of='frame*',wide=.93,tol=.12)]),
'door window glass and run':mt(CV,[815,425,1082,575],OUT,outline=[ol('glass*',(822,572),(819,515),(845,494),(880,470),(920,448),(960,437),(1000,432),(1079,430),(1070,500),(1058,570),same=.9)]),
'weatherstrip on the door':mt(X10,[150,150,900,1450],IN,size=[dict(on='seal*',of=['door[FR]*','doorin*','frame*'],wide=.95,high=.96,tol=.05)]),
'trim panel push pins':mt(PH+'single/doorshell.png',[150,60,430,330],IN,level=[lv('clip*','card*',2,'flat round heads lying on the card',2.5)]),
'harness boot':mt(SG+'boot_side.png',[0,0,72,125],OUT,outline=[ol('boot*',(9,31),(37,31),(37,38),(33,42),(34,85),(46,91),(45,100),(36,104),(22,100),(15,92),(17,82),(14,60),(15,42),(10,38),same=.75,squeeze=1.5)]),
'door hinges, upper and lower':mt(SG+'hinge_up.png',[60,0,402,303],[1,-.4,.05],level=[lv('hingebolt*','hingeear*',6,'bolt head on the ear',5.),lv('hingeear*','door*',2,'ears lying flat on the edge of the door',40.),lv('hingepin*','hingearm*',0,'pin through both flanges near their free ends',14.)],size=[dict(on='hingepin[FR]L1',of=['hingeear[FR]L1*','hingepin[FR]L1','hingearm[FR]L1*'],high=.59,tol=.15),dict(on='hingeear[FR]L10',of=['hingeear[FR]L1*','hingearm[FR]L1*'],high=.26,tol=.2)]),
'door latch':mt(SG+'latchmouth.png',[60,0,405,316],[0,1,0],level=[lv('latch[FR]*','doorin*',-14,'mouth sunk deep behind the painted edge, only its gold lining to be seen',6.),lv('latchscrew*','doorin*',2,'flat screw heads lying on the painted edge',1.5),lv('latchfork*','latch[FR]*',4,'fork on the floor of the mouth',5.),lv('latchslot*','latch[FR]*',7,'stop beside the fork',6.)],outline=[ol('latch[FR]* latchfork* latchslot*',(130,72),(150,76),(220,92),(243,102),(252,118),(245,132),(225,143),(165,155),(128,165),(121,158),(128,148),(130,100),same=.88,squeeze=1.2)]),
})
REAR={
'door shell with window frame':mt(CV,[1065,400,1420,800],OUT,outline=[ol('door[FR]* mould* handle*',(1081,577),(1073,650),(1070,700),(1071,750),(1077,794),(1300,793),(1303,770),(1316,728),(1345,680),(1390,648),(1412,620),(1418,592),(1413,566),(1250,572),same=.93)]),
'side moulding':mt(CV,[1070,690,1310,725],OUT,size=[dict(on='mould*',of=['door[FR]*','mould*'],wide=.68,high=.105,tol=.12)]),
'outer belt moulding':mt(CV,[1078,560,1400,580],OUT,size=[dict(on='belt[FR]*',of=['door[FR]*','mould*'],wide=.93,tol=.07)]),
'door window glass and run':mt(CV,[1108,425,1390,572],OUT,outline=[ol('glass* bar*',(1110,569),(1117,480),(1121,430),(1200,431),(1270,434),(1300,440),(1330,462),(1358,500),(1385,560),same=.93)]),
'trim panel':mt(SG+'rearcard_whole.png',[40,20,540,300],IN,outline=[ol('card* pad* arm* bezel* inner* cupplate* cupscrew* kick* ash* blank*',*pts(3,(180,92),(215,450),(240,690),(280,778),(330,820),(430,845),(700,866),(832,868),(905,825),(1040,650),(1110,565),(1200,480),(1352,400),(1410,300),(1510,200),(1560,108),(1000,85)),same=.9,squeeze=1.3)]),
'armrest':mt(SG+'rearcard_whole.png',[70,155,400,225],IN,outline=[ol('armpad* armfront* blank*',*pts(3,(236,492),(330,498),(600,508),(660,498),(900,500),(1118,502),(1116,535),(1050,625),(960,671),(700,661),(450,625),(300,560)),same=.88,squeeze=1.3)]),
'ashtray plate':mt(SG+'rearcard_whole.png',[72,130,138,162],IN,level=[lv('ashlid*','ashplate*',1.3,'raised field in a frame',1.2),lv('ashplate*','cardlow*',1.6,'plate standing just out of the lower moulding',1.5)],size=[dict(on='ashplate*',of=['armfront*'],wide=.45,tol=.2)]),
'division bar and small rear pane':mt(CV,[1260,430,1280,568],OUT,size=[dict(on='bar[LR]*',of=['glass*','bar[LR]*'],wide=.075,tol=.35)]),
'blanked hole of the rear window control':mt(SG+'rearcard_whole.png',[130,168,165,188],[0,0,1],level=[lv('blank*','armfront*',1.5,'plug lying nearly level in the console',2.)],size=[dict(on='blank*',of='armfront*',wide=.3,high=.17,tol=.35)]),
'window bars':mt(PH+'cd13.jpg',[1560,850,1720,1130],IN,level=[lv('barbolt*','barrail*',5,'bolt heads on the flat rail',5.)]),
'kick plate':mt(SG+'rearcard_whole.png',[85,218,312,285],IN,outline=[ol('kickfield* kickplate* kickbolt*',*pts(3,(264,668),(885,722),(930,748),(884,812),(826,838),(432,822),(335,793),(280,745)),same=.88,squeeze=1.3)]),
}
# ---- every part's own photo
import json as _j
_S=_j.load(open(SG+'single.json'));BIG=_j.loads(open(PH+'photos_web.json',encoding='utf8').read()) if 0 else {}
G2='https://fordpartsgiant.com/parts/ford-reflector-asy_xw7z-13776-aa.html';FD='https://www.fordpartsdeal.com/ford-crown-victoria-parts.html'
own=lambda n,shows=None:dict(source=_S[n]['source'],shows=shows or _S[n]['shows'],file=SG+n+'.png')
SRC=_j.load(open('door_sources.json',encoding='utf8'))['photos'] if 1 else {}
crop=lambda f,box,shows,*looked:dict(crop_of=PH+f,box=box,source=SRC[f],shows=shows,looked=list(looked) or ['https://www.fordpartsdeal.com/ford-crown-victoria-parts.html','https://fordpartsgiant.com/'])
OWN={
'door shell with window frame':own('doorshell'),'side moulding':own('moulding'),'outer belt moulding':own('belt'),'weatherstrip on the door':own('seal'),'door window glass and run':own('run'),
'inner belt weatherstrip':crop('w1_11.jpg',[380,895,1290,960],'strip along the inner edge of the window opening, driver door'),'upper door moulding':crop('cv067.jpg',[738,424,1110,470],'black strip round the front window'),
'trim panel':crop('w1_11.jpg',[340,760,1360,1580],'whole trim card of the driver door'),'trim panel push pins':crop('rearcard_whole.png' if 0 else 'w1_11.jpg',[430,1440,700,1580],'lower edge of the card where the pins sit'),
'lock knob and grommet':own('lockknob'),'inside handle with bezel':own('inhandle'),'outside handle':own('handle_front'),'door hinges, upper and lower':own('hinge_up'),'harness boot':own('boot_side'),'door latch':own('latchmouth'),
'mirror assembly':own('mirror'),'armrest':crop('w1_11.jpg',[470,1160,1230,1350],'armrest of the driver door'),'window switch, lock switch and their plate':own('switchkey'),'mirror switch':own('mirrorswitch'),
'speaker grille':crop('w1_11.jpg',[1025,1070,1270,1180],'speaker grille of the driver door'),'map pocket':crop('w1_11.jpg',[540,1340,1300,1570],'map pocket of the driver door'),'luggage lid switch':own('lidswitch'),
'courtesy lamp':crop('w1_11.jpg',[550,1380,640,1480],'courtesy lamp XW7Z-13776 in the driver door',G2,'https://www.fordpartsdeal.com/ford-crown-victoria-parts.html'),'front lock cylinder':own('lockcylinder')}
OWNR={'outside handle':own('handle_rear'),'door latch':own('latch_rear'),'trim panel':own('rearcard_whole'),'armrest':own('armrest_open'),
'side moulding':crop('cv067.jpg',[1070,690,1310,725],'moulding of the rear door with its rounded end'),'outer belt moulding':own('belt_end'),
'ashtray plate':dict(crop_of=SG+'rearcard_whole.png',box=[72,130,138,162],source=_S['rearcard_whole']['source'],shows='plate over the ashtray hole, rear door',looked=['https://www.fordpartsdeal.com/ford-crown-victoria-parts.html','https://fordpartsgiant.com/']),
'division bar and small rear pane':crop('cv067.jpg',[1255,425,1290,570],'bar between the two rear panes'),'blanked hole of the rear window control':dict(crop_of=SG+'rearcard_whole.png',box=[130,168,165,188],source=_S['rearcard_whole']['source'],shows='place of the window key in the rear armrest',looked=['https://www.fordpartsdeal.com/ford-crown-victoria-parts.html','https://fordpartsgiant.com/']),
'window bars':crop('cd13.jpg',[1560,850,1720,1130],'bars behind the rear window of a patrol car'),'kick plate':dict(crop_of=SG+'rearcard_whole.png',box=[85,218,312,285],source=_S['rearcard_whole']['source'],shows='lower field of the rear card that the plate covers',looked=['https://www.fordpartsdeal.com/ford-crown-victoria-parts.html','https://www.policeinterceptor.com/pdf/2009CrownVicModifierguide.pdf'])}
'''
open('doormatch.py','w',encoding='utf8').write(m)
d=open('doorlists.py',encoding='utf8').read()
def D(x,y,n=1):
 global d;k=d.count(x);assert k==n,(k,x[:90]);d=d.replace(x,y)
D("  if t[0] in doormatch.M:q['match']=doormatch.M[t[0]]","  rear=name.endswith('Rear');mm={**doormatch.M,**(doormatch.REAR if rear else {})};oo={**doormatch.OWN,**(doormatch.OWNR if rear else {})}\n  if t[0] in mm:q['match']=mm[t[0]]\n  if t[0] in oo:q['own_photo']=oo[t[0]]")
D("('ashtray','page 16',None,'left out of police cars, its opening is closed by the plate'),","('ashtray plate','page 16',['ashplate*','ashlid*'],'cover snapped into the hole of the ashtray in the lower moulding','rearcard_whole.png'),\n('armrest','page 16',['armpad*','armfront*'],'soft pad and hard front half screwed to the card, a seam between them, pull cup on top and finger recess below','rearcard_whole.png'),")
D("['blank*'],'round cap pushed into the hole where the civilian car has its window key'","['blank*'],'pill-shaped plug pushed into the hole where the civilian car has its window key'")
D("('low domed cap','blank*'),('stepped rim lying on the card','blank*')","('pill-shaped plug','blank*'),('softly rounded rim lying on the console','blank*')")
D("'steel plate over the lower card, eight bolts","'steel mesh plate over the carpeted field of the lower card, eight bolts") 
D("['kickplate*','kickbolt*']","['kickplate*','kickbolt*','kickfield*']")
D("['card*','pad*','cornercover*']","['card*','pad*','cornercover*','cornerpress*']")
D("'bezel*','innercup*','cupplate*','innerlever*','leverpin*'","'bezel*','innercup*','cupplate*','cupscrew*','innerlever*','leverpin*'")
D("['mirrorwell*','mirrorkey*']","['mirrorwell*','mirrorkey*','mirrorslide*']")
open('doorlists.py','w',encoding='utf8').write(d)