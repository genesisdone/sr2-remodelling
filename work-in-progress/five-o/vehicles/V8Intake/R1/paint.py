"""python -X utf8 paint.py [sheet names] [clean] [worn]. Engine: cast aluminium with old oil, black intake and pan, rusty manifolds, zinc bolts."""
from pathlib import Path
exec(compile((Path.cwd().parents[1]/'carpaint.py').read_text(encoding='utf8'),'carpaint','exec'))
exec(compile((Path.cwd().parents[1]/'enginepaint.py').read_text(encoding='utf8'),'enginepaint','exec'))
if __name__=='__main__':run(globals())
