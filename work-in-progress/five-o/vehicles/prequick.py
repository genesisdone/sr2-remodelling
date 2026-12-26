"pre.py OUT NAME : the checks that need no paint, all at once"
import sys,subprocess;from pathlib import Path
C=Path.home()/'.codex/skills/remaster-game-prop/scripts';sys.path.insert(0,str(C));import finish_check as F
d=Path(sys.argv[1]);n=sys.argv[2];(d/'checks').mkdir(exist_ok=True);P={}
for k,a in F.jobs(d,n).items():
    if k in('unpainted','joins','surface','fit','match'):continue
    P[k]=subprocess.Popen([sys.executable,'-X','utf8',str(C/a[0]),*a[1:]],cwd=d,stdout=open(d/f'checks/{k}.txt','wb'),stderr=subprocess.STDOUT)
bad=[k for k,p in P.items() if p.wait()];print(n,'READY FOR PAINT' if not bad else 'NOT READY: '+', '.join(bad))
for k in bad:
    L=[l for l in (d/f'checks/{k}.txt').read_text('utf8','replace').splitlines() if not l.strip().startswith('ok') and not l.endswith('| ok') and 'flat-waste' not in l and not l.startswith('class')]
    print(*('  '+l[:230] for l in L[:int(sys.argv[3]) if len(sys.argv)>3 else 12]),sep='\n')
