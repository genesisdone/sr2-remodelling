# paintonly.sh NAME SHEET... : paint and make again without a new bake (the shape has not changed)
. "@MODELS@/Vehicles/env.sh" $1; shift; . ../../../Workbench/k.sh
for s in "$@"; do python -X utf8 paint.py $s 2>&1 | grep -v "^painted" | tail -4 | cut -c1-300 & done; wait
(k make game & k make clean 0 & wait) 2>&1 | grep -i "error\|assert" | cut -c1-300; echo DONE $(date +%T)
