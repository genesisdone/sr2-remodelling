# paintall.sh NAME:SHEET ... : full build one after the other
cd "@MODELS@/Vehicles"
for q in "$@"; do n=${q%%:*};s=${q#*:};(cd $n/R1; date +%T; bash ../../../Workbench/full.sh ${s//,/ } > proof/full.txt 2>&1; bash ../../../Workbench/chk.sh > proof/chk.txt 2>&1; echo $n; grep -q "Error\|MIRRORED" proof/full.txt && { echo "PAINTING STOPPED, the pictures of $n are old:"; grep -m5 "Error\|MIRRORED" proof/full.txt; }; tail -30 proof/chk.txt | cut -c1-300); done; date +%T
