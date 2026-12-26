# . env.sh NAME : go to a vehicle model's work folder
VH="@MODELS@/Vehicles"; cd "$VH/$1/R1" || exit 1
see(){ python -c "
import sys
from PIL import Image
I=[Image.open(f).convert('RGB') for f in sys.argv[2:]];w=1500;I=[i.resize((w,w*i.height//i.width),3) for i in I];s=Image.new('RGB',(w,sum(i.height for i in I)));y=0
for i in I:s.paste(i,(0,y));y+=i.height
s.save(sys.argv[1],quality=88);print(s.size)" "$@"; }
c(){ bash "$VH/FiveO/t.sh" "$@"; }
lev(){ bash "$VH/lev.sh" "$1"; }
