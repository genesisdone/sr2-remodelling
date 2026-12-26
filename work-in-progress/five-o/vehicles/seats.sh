# seats.sh NAME... : grey rebuild of the near level only, then the seating test
for n in "$@";do (. "@MODELS@/Vehicles/env.sh" $n; L="0 1 2 3" C=230 c c ${V:-front} 2>&1 | grep -i "error\|LOD\|line " | head -8; bash ../../../Workbench/cf.sh > proof/cf.txt 2>&1);echo "== $n";python "@TOOL@/checks/assembly_check.py" $n/R1 --shape | cut -c1-200;python boltseat.py $n | cut -c1-240;done
