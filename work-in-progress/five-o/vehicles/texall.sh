# texall.sh NAME [noshape] : shape, bake and model anew (unless noshape), then every part through its own texture run -> modelling-temp/pt_NAME.txt
cd "@MODELS@/Vehicles"; export W="$PWD/../Workbench" T="@TEMP@"; n=$1
[ -z "$2" ] && { bash dump.sh $n >/dev/null 2>&1; (cd $n/R1; . "$W/k.sh"; k clay | grep "rror\|MIRRORED"; k bake 2>&1 | grep -i error; "$B" -b --python "$W/../Vehicles/ownshade.py" 2>&1 | grep "OWN SHADE\|Error\|line "; k make game 2>&1 | grep -i "error\|assert"); }
python -X utf8 parttex.py $n all > "$T/pt_$n.txt" 2>&1; date +%T; grep -c "color off" "$T/pt_$n.txt"
