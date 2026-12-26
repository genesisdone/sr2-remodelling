"""python -X utf8 paint.py [sheet names] [clean] [worn]. Gearbox: grey cast case with oil film and road dirt, pressed pan, aluminium drive shaft, rusty joints."""
from pathlib import Path
exec(compile((Path.cwd().parents[1]/'carpaint.py').read_text(encoding='utf8'),'carpaint','exec'))
exec(compile((Path.cwd().parents[1]/'enginepaint.py').read_text(encoding='utf8'),'enginepaint','exec'))
exec(compile((Path.cwd().parents[1]/'gearpaint.py').read_text(encoding='utf8'),'gearpaint','exec'))
if __name__=='__main__':run(globals())
