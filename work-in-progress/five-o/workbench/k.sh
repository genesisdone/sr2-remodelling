B="@BLENDER@/blender.exe";K="$(cygpath -m "@MODELS@/Office/Kit")"
k(){ s=$1;shift;"$B" -b --python "$K/$s.py" -- "$@" 2>&1 | grep -v "^00:\|^Blender\|^$\|Saved:\|Fra:\|quit\|Deprecat\|use_nodes\|look.py\|Baking map" ; }
c(){ s=$1;shift;"$B" -b --python "$s.py" -- "$@" 2>&1 | grep "PULLED\|LOD\|SHEET\|rror\|CHAIR\|line " | cut -c1-170; }
