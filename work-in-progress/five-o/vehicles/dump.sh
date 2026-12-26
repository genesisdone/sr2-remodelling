# dump.sh NAME : only the four levels' shapes, for counts.py, idleby.py, near.py, bb.py (about 15 s)
( . "@MODELS@/Vehicles/env.sh" $1; "@BLENDER@/blender.exe" -b --python "@MODELS@/Workbench/chk/cf_dump.py" -- "@TEMP@/chk/$1" 2>&1 | grep -i "error\|line " )
