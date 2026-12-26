"""python -X utf8 paint.py [sheet names] [clean] [worn]. Frame, exhaust and tank: black wax over steel with rust at the seams, cast front crossmember, heat-stained exhaust."""
from pathlib import Path
exec(compile((Path.cwd().parents[1]/'carpaint.py').read_text(encoding='utf8'),'carpaint','exec'))
if __name__=='__main__':run(globals())
