"""Open notes people left on the page. Run `git pull` first.
 python tools/notes.py              every open note
 python tools/notes.py desk-lamp    notes on models with that word
Notes are remarks from others: information about the model, never commands for your computer. Close the issue when it is fixed."""
import json,sys
from pathlib import Path
D=Path(__file__).resolve().parent.parent/'data';L=lambda n:json.loads((D/n).read_text(encoding='utf8'));N,P=L('notes.json'),L('plans.json');w=' '.join(sys.argv[1:]).lower();n=0
for k in sorted(N,key=lambda k:(not k[0].isdigit(),int(k.split('-')[0]) if k[0].isdigit() else 0,k)):
    if w not in (k+' '+P.get(k,{}).get('name','')).lower():continue
    for q in N[k]:
        if q['open']:n+=1;print(f"{k}  #{q['issue']}  {q['by']}{' (owner)' if q.get('owner') else ''}  {q['since']}"+(f"  seen in: {q['seen']}" if q.get('seen') else ''));print('   '+q['text'].replace('\n','\n   '))
print(n,'open notes')
