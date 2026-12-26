# pre.sh [lines] : in an R1 folder: everything that can be checked before the slow bake and paint
export W="@MODELS@/Workbench" T="@TEMP@"
. "$W/k.sh"; P="$T"; n=$(python -c "import json;print(json.load(open('model.json',encoding='utf8'))['name'])"); o=$P/pre/$n
k clay 2>&1 | grep -i "WRONG\|OPEN\|FLOAT\|error" | cut -c1-200; "@BLENDER@/blender.exe" -b --factory-startup --python ../../../Office/Kit/pre.py -- "$o" 2>&1 | grep -i "error" | head -5
python -X utf8 ../../prequick.py "$o" $n $1
