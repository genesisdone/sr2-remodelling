# lev.sh "views": grey pictures at levels 1-3 in one sheet proof/l.jpg (run in the model's R1)
W="@MODELS@/Workbench"; . "$W/k.sh"
for l in 1 2 3; do k look proof/l$l.png $l $1 >/dev/null 2>&1; done
python -c "
from PIL import Image
I=[Image.open(f'proof/l{i}.png').convert('RGB') for i in(1,2,3)];s=Image.new('RGB',(I[0].width,sum(i.height for i in I)));y=0
for i in I:s.paste(i,(0,y));y+=i.height
s.thumbnail((1500,1500));s.save('proof/l.jpg')"
