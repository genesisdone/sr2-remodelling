"""Small edit helper: exec(open('ed.py').read()); T('file'); r(old,new); done(). Reports every anchor that does not fit and saves the ones that do."""
def T(f):
 global t,file_,bad;file_=f;t=open(f,encoding='utf8').read();bad=0
def r(a,b,n=1):
 global t,bad
 c=t.count(a)
 if c!=n:bad+=1;print('NOT DONE',c,'times:',a[:120]);return
 t=t.replace(a,b)
def done():open(file_,'w',encoding='utf8').write(t);print(file_,'saved',f'{bad} not done' if bad else '')
