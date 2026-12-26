# vm.sh NAME "FAR" "NEAR" (run in R1): one sheet, modelling-temp/m_NAME.jpg; stale pictures removed first
export W="@MODELS@/Workbench" T="@TEMP@"
S="$T"; for v in $2 $3; do grep -q "\"$v\"" model.json || { echo "no view $v"; exit 1; }; done
rm -f "$S/lv.jpg" "$S/a1.jpg" "$S/a2.jpg"; bash "$W/view.sh" "$2" "$3" >/dev/null 2>&1; python - "$S" "$1" <<'P'
import sys,os
from PIL import Image
S,n=sys.argv[1:];I=[Image.open(f'{S}/{f}').convert('RGB') for f in('lv.jpg','a1.jpg') if os.path.exists(f'{S}/{f}')];W=1300;I=[i.resize((W,i.height*W//i.width)) for i in I]
a=Image.new('RGB',(W,sum(i.height for i in I)));y=0
for i in I:a.paste(i,(0,y));y+=i.height
a.save(f'{S}/m_{n}.jpg',quality=88);print(n,a.size)
P
