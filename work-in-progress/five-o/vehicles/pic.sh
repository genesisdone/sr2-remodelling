# pic.sh NAME level views... : painted pictures on one sheet, modelling-temp/p.jpg
. "@MODELS@/Vehicles/env.sh" $1; l=$2; shift 2
. "@MODELS@/Workbench/k.sh"
k scene wear $l soft "$@" 2>&1 | grep -i error; export LV_=$l
python - "$@" <<'P'
import sys,os
from PIL import Image
I=[Image.open(f"proof/{q}_soft_wear{os.environ['LV_']}.png").convert('RGB') for q in sys.argv[1:]];w=1000;I=[i.resize((w,w*i.height//i.width),3) for i in I];R=[I[k:k+2] for k in range(0,len(I),2)];H=[max(i.height for i in r) for r in R];o=Image.new('RGB',(w*min(2,len(I)),sum(H)));y=0
for r,h in zip(R,H):
 for k,i in enumerate(r):o.paste(i,(k*w,y))
 y+=h
o.save('@TEMP@/p.jpg',quality=90);print(o.size)
P
