"""python -X utf8 paint.py [sheet names] [clean] [worn]. Doors: white and black car paint with the police lettering, grey trim, black rubber and plastic."""
from pathlib import Path
for _f in('carpaint','doorpaint'):exec(compile((Path.cwd().parents[1]/f'{_f}.py').read_text(encoding='utf8'),_f,'exec'))
if __name__=='__main__':run(globals())
