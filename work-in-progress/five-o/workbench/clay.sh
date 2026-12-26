# clay.sh [lines] : shape in every level: triangles, borrowed paint, then the shape-only checks
export W="@MODELS@/Workbench" T="@TEMP@"
. "$W/k.sh"; k clay | grep "LOD\|PLACE\|PAINT\|SIZE\|CUTS\|rror\|line " | cut -c1-430; bash "$W/cf.sh" ${1:-20} | cut -c1-200
