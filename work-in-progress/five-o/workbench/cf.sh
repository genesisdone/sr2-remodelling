# cf.sh : shape-only test of the model in this folder, all levels
export W="@MODELS@/Workbench" T="@TEMP@"
P="$T"; n=$(basename "$(dirname "$PWD")"); o=$P/chk/$n
"@BLENDER@/blender.exe" -b --python "$W/chk/cf_dump.py" -- "$o" 2>&1 | grep -i "error\|line "
python -X utf8 "$W/chk/bend.py" "$o"; (python "$W/chk/cf.py" "$o" 0 > /tmp/cf0_$n.txt 2>&1 & python "$W/chk/cf.py" "$o" 1 2 3 > /tmp/cf1_$n.txt 2>&1 & wait); cat /tmp/cf0_$n.txt /tmp/cf1_$n.txt | tail -${1:-34}
