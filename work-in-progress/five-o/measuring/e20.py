import sys;sys.path.insert(0,"@TEMP@")
from edx import ed
R="@TOOL@/"
ed(R+'checks/drawings_check.py',[
('--plan is the check before any shaping: a new model may not be shaped until it passes.\n',
 '--plan is the check before any shaping: a new model may not be shaped until it passes.\nTHE PARTS LIST COMES FIRST, before sizes, photos and shape: documents[0] is the maker\'s parts list ("kind": "parts list") with its page, and every part carries its "number" from it (or "none: why"). Sizes and photos are then looked up under that number. Until the list is there, no other planning check says anything else.\nNo parts list exists: "no_parts_list": {"looked": ["three places or more"], "used": "what the parts were listed from instead"}.\n'),
("def judge(J,names,plan=False):\n",
 '''def first(J):
 "The maker's parts list is opened before anything else is looked up."
 J=J or {};D=J.get('documents') or [{}];n=J.get('no_parts_list') or {}
 if len(n.get('looked',[]))>=3 and len(str(n.get('used','')))>=20:return []
 q=D[0]
 if q.get('kind')=='parts list' and all(len(str(q.get(k,'')).strip())>2 for k in('title','source','page','shows')):return []
 return ["the maker's parts list comes first, before sizes, photos and shape: open it, write it as the first of the documents (kind parts list, with its page), and take every part and its number from it"+('; it is on the list, but not first' if any(x.get('kind')=='parts list' for x in D[1:]) else '')]
def numbers(J):
 "Each part's own number off the list: the key for its size and its photo."
 out=[]
 for q in (J or {}).get('parts',[]):
  n=str(q.get('number') or (q.get('no_size') or {}).get('number') or '').strip()
  if q.get('pieces') and (len(n)<3 or n.lower().startswith('none') and len(n)<20):out.append(f"{q.get('part','?')}: give its number from the parts list (number), or \\"none: why it has none\\"")
 return out
def judge(J,names,plan=False):
 if plan and first(J):return first(J)
'''),
(" L=J.get('parts',[]);use=set()\n"," L=J.get('parts',[]);use=set();out+=numbers(J) if plan else []\n"),
(" assert not judge(g,[],True) and judge(None,[],True) and judge(bad[-1],[],True)\n",
 ''' PL=dict(D,kind='parts list',title='Axle parts');N=[dict(q,number='5482-A') for q in P];p=dict(documents=[PL,D],parts=N)
 assert not judge(p,[],True),judge(p,[],True)
 assert not judge(dict(documents=[D],parts=N,no_parts_list=dict(looked=['maker site','archive','dealer'],used='listed from the exploded drawing, page 19')),[],True)
 for q in(None,g,dict(p,documents=[D]),dict(p,documents=[D,PL]),dict(p,documents=[dict(PL,page=''),D]),dict(p,parts=P),dict(p,parts=[dict(N[0],number='none')]+N[1:]),dict(p,parts=bad[-1]['parts']),dict(p,no_parts_list=dict(looked=['web'],used='x'),documents=[D])):assert judge(q,[],True),q
 assert len(judge(dict(p,documents=[D],parts=P),[],True))==1,'while the list is missing nothing else is said'
'''),
])
ed(R+'checks/size_check.py',[(" d=Path(d);from drawings_check import load\n J=load(d)\n"," d=Path(d);from drawings_check import load,first\n J=load(d)\n if planning and first(J):return first(J),0\n")])
ed(R+'remaster.py',[("  code,o=python(CHECKS/'drawings_check.py','--plan',f)\n","  code,o=python(CHECKS/'drawings_check.py','--plan',f)\n  if code and 'parts list comes first' in o:say(o);raise SystemExit('Start with the parts list. Nothing else is looked up or shaped before it (see guide/plan.md, step 1).')\n")])
ed(R+'guide/plan.md',[
("   Then get its drawings before you shape anything: blueprint with dimensions, exploded parts drawing, assembly plan, parts list. Go down",
 "   **Open the maker's parts list first**, before you look for a single size or photo. It says which parts exist, what they are called and their numbers, and every later search runs on those numbers. It is the first of the `documents`, and every part carries its `number`. `build` stops at once without it. No such list anywhere: `no_parts_list` names three places you looked and what you listed the parts from instead.\n   Then get the drawings before you shape anything: blueprint with dimensions, exploded parts drawing, assembly plan. Go down")])
ed(R+'SKILL.md',[
("- **Sizes come from paper first.**","- **The parts list comes first, always.** Before any size, photo or shape, open the maker's parts list and take every part and its number from it. `build` stops without it. Sizes and photos are looked up under those numbers.\n- **Sizes come from paper first.**"),
("2. **Research.** Find the exact real make and model, then photos","2. **Research.** Find the exact real make and model, then its parts list, then drawings and sizes by part number, and only then photos")])
ed(R+'guide/checks.md',[("| drawings | no blueprint,","| drawings | the maker's parts list is not the first document, a part has no number from it, no blueprint,")])
H="@MODELS@/Workbench/HANDBOOK.md"
ed(H,[("- **Sizes come from paper first, always.**","- **The parts list comes first, always, before any size, photo or shape** (the user has had to say this three times). It is the first of the `documents` in `drawings.json`, and every part carries its `number` from it. No model starts without it, and work on an older model that has none starts by making it. `drawings_check.py --plan` refuses otherwise.\n- **Sizes come from paper first, always.**")])
