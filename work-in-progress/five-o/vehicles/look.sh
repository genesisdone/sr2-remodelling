# look.sh NAME views... : quick grey pictures of the near level on one sheet, modelling-temp/b.jpg
. "@MODELS@/Vehicles/env.sh" $1; shift
export LV_="${L:-0}"; L="$LV_" V="$LV_" C=230 c c "$@" 2>&1 | grep -i "error\|LOD\|line " | cut -c1-240 | tee proof/look.txt; grep -q "Error" proof/look.txt && { echo "BUILD FAILED, no new picture"; exit 1; }
python - "$@" <<'P'
import sys,os
from PIL import Image
n=sys.argv[1:];w=1000;I=[]
for q in n:i=Image.open(f'proof/_{os.environ['LV_']}_{q}.png').convert('RGB');b=i.size;i=i.resize((w,w*b[1]//b[0]),3);I.append(i)
rows=[I[k:k+2] for k in range(0,len(I),2)];H=[max(i.height for i in r) for r in rows];o=Image.new('RGB',(w*min(2,len(I)),sum(H)));y=0
for r,h in zip(rows,H):
 for k,i in enumerate(r):o.paste(i,(k*w,y))
 y+=h
o.save('@TEMP@/b.jpg',quality=90);print(o.size)
P
