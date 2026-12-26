# batch.sh MODEL... : quick check without paint first; only a model that passes it gets the full build and all checks. Log in /tmp/b_MODEL.txt
export W="@MODELS@/Workbench" T="@TEMP@"
M="@MODELS@"
for m in "$@"; do n=$(basename $m); cd "$M/$m/R1"; s=$(python -c "import json;print(*json.load(open('model.json',encoding='utf8'))['sheets'])"); (date +%T; bash "$W/pre.sh" 12 > /tmp/pre_$n.txt 2>&1; if grep -q "READY FOR PAINT" /tmp/pre_$n.txt; then bash "$W/full.sh" $s; bash "$W/chk.sh" 14; else echo "NOT DONE $n: stopped before painting, see /tmp/pre_$n.txt"; fi; date +%T) > /tmp/b_$n.txt 2>&1; done; echo ALLDONE
