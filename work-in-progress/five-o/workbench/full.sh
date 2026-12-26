# full.sh SHEETS... : clay, bake, paint, make both
export W="@MODELS@/Workbench" T="@TEMP@"
. "$W/k.sh"; k clay | grep "LOD\|PLACE\|PAINT\|SIZE\|CUTS\|rror" | cut -c1-260; k bake 2>&1 | grep -i "error"; for s in "$@"; do python -X utf8 paint.py $s 2>&1 | grep -v "^painted" | tail -4 | cut -c1-300 & done; wait
(k make game & k make clean 0 & wait) 2>&1 | grep -i "error\|assert" | cut -c1-300
