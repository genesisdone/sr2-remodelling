# pub.sh slug "note" : publish as finished in the background; uploads wait for each other
export W="@MODELS@/Workbench" T="@TEMP@"
S="$T"
D="$W/../$(awk -F"[=|]" -v s="$1" '$3==s{print $2}' "$W/publish/names.txt" | head -1)/R1"
[ -f "$D/drawings.json" ] && { python -X utf8 "@TOOL@/checks/size_check.py" --plan "$D" || { echo "NOT PUBLISHED: sizes come from drawings, manuals and catalogues first"; exit 1; }; }
(until mkdir "$S/pub.lock" 2>/dev/null;do sleep 3;done; cd "$W/publish"; python -X utf8 up.py "$1=finished:$2" > "$S/up_$1.txt" 2>&1; rmdir "$S/pub.lock") &
