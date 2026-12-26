# quick.sh NAME... : step3 without the slow fit test (cf shows its open, floating and far faults) - run step3.sh before calling a shape done. step2 with its stages timed; the four levels' pictures are not drawn (cf and pre build the shape themselves), so it is quicker. V_=view for one picture
one(){ ( . "@MODELS@/Vehicles/env.sh" $1; K="@TOOL@/checks"; T="@TEMP@"; t0=$SECONDS
[ -f drawings.json ] && for q in drawings detail match size form; do python "$K/${q}_check.py" --plan . | grep -v "^ok"; done
L="${L_:-0}" C=230 c c ${V_:-front} 2>&1 | grep -v "box\|Zero" > proof/build.txt
grep -q "Error" proof/build.txt && { echo "$1: BUILD FAILED"; grep -i "error\|line " proof/build.txt | tail -5; cp proof/build.txt proof/who.txt; : > proof/match.txt; exit 1; }
W="@MODELS@/Workbench"; t1=$SECONDS; o="$T/chk/$1" # shape once, then cf's two halves, pre and match side by side
"@BLENDER@/blender.exe" -b --python "$W/chk/cf_dump.py" -- "$o" 2>&1 | grep -i "error\|line " > proof/cf_a.txt; python -X utf8 "$W/chk/bend.py" "$o" >> proof/cf_a.txt 2>&1; t2=$SECONDS
grep -q "Traceback\|in <module>" proof/cf_a.txt && { echo "$1: A FAR LEVEL FAILED TO BUILD"; cp proof/cf_a.txt proof/who.txt; : > proof/match.txt; exit 1; }
for q in 1 2 3; do { CURV=$q python ../../cfq.py "$o" 0 > proof/cf_b$q.txt 2>&1; } & done
{ CURV=0 python ../../cfq.py "$o" 0 > proof/cf_b.txt 2>&1; echo "$1 cf0 $((SECONDS-t2))s"; } &
for q in 1 2 3; do { python "$W/chk/cf.py" "$o" $q > proof/cf_c$q.txt 2>&1; } & done
{ bash ../../prequick.sh 400 > proof/pre.txt 2>&1; echo "$1 pre $((SECONDS-t2))s"; } &
{ [ -f drawings.json ] && python "$K/match_check.py" . --shape "${o}_0.npz" > proof/match.txt 2>&1; python "$K/form_check.py" . --shape "${o}_0.npz" 2>&1 | grep "^FORM" >> proof/match.txt; echo "$1 match $((SECONDS-t2))s"; } &
wait; cat proof/cf_a.txt proof/cf_b*.txt proof/cf_c[123].txt > proof/cf.txt; rm -f proof/cf_[abc]*.txt
python ../../who.py | cut -c1-230 > proof/who.txt; echo "$1 build $((t1-t0))s shape $((t2-t1))s checks $((SECONDS-t2))s" ); }
for n in "$@"; do one $n & done; wait
for n in "$@"; do echo "== $n"; head -60 $n/R1/proof/who.txt; echo "-- photo"; [ -f $n/R1/proof/match.txt ] && cut -c1-260 $n/R1/proof/match.txt | head -50; done
