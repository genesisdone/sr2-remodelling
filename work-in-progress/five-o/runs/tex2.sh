# tex2.sh NAME step... : steps: shade game tex fit
V="@MODELS@/Vehicles"; export W="$V/../Workbench" T="@TEMP@"; n=$1; shift; cd "$V/$n/R1"; . "$W/k.sh"
for s in "$@"; do case $s in
 clay) (cd "$V"; bash dump.sh $n >/dev/null 2>&1); k clay | grep "rror\|MIRRORED";;
 bake) k bake 2>&1 | grep -i error | grep -v HIP;;
 shade) "$B" -b --python "$V/ownshade.py" 2>&1 | grep "OWN SHADE\|Error:\|line " ;;
 game) k make game 2>&1 | grep -i "error\|assert" | grep -v HIP;;
 tex) python -X utf8 "@TOOL@/checks/size_check.py" --plan . > proof/size.txt || { echo "$n STOPPED: $(grep -c ^SIZE proof/size.txt) sizes not from a drawing, manual or catalogue (proof/size.txt)"; exit 1; }; (cd "$V"; python -X utf8 parttex.py $n all > "$T/pt_$n.txt" 2>&1; echo $n $(grep -c -- "<--" "$T/pt_$n.txt") off of $(grep -c "color off [0-9]*, skin" "$T/pt_$n.txt"); grep STOPPED "$T/pt_$n.txt");;
 fit) (cd "$V"; python tonefit.py $n > "$T/fit_$n.txt");;
esac; echo "$n $s $(date +%T)"; done
