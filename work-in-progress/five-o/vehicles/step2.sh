# step2.sh NAME [NAME...] : as step.sh for several models at once; after the build the slow checks of each model run side by side
one(){ ( . "@MODELS@/Vehicles/env.sh" $1; K="@TOOL@/checks"; T="@TEMP@"
python "$K/drawings_check.py" --plan . && python "$K/detail_check.py" --plan . && python "$K/match_check.py" --plan . && python "$K/size_check.py" --plan . && python "$K/form_check.py" --plan . || { echo "$1: plan first"; exit 1; }
L="0 1 2 3" C=230 c c ${V_:-front} 2>&1 | grep -v "box\|Zero" > proof/build.txt
grep -q "Error" proof/build.txt && { echo "$1: BUILD FAILED"; cp proof/build.txt proof/who.txt; : > proof/match.txt; exit 1; }
bash ../../../Workbench/cf.sh > proof/cf.txt 2>&1; (bash ../../../Workbench/pre.sh 400 > proof/pre.txt 2>&1 & python "$K/match_check.py" . --shape "$T/chk/$1_0.npz" > proof/match.txt 2>&1; python "$K/form_check.py" . --shape "$T/chk/$1_0.npz" 2>&1 | grep "^FORM" >> proof/match.txt & wait)
python ../../who.py | cut -c1-230 > proof/who.txt ); }
for n in "$@"; do one $n & done; wait
for n in "$@"; do echo "== $n"; head -60 $n/R1/proof/who.txt; echo "-- photo"; cut -c1-260 $n/R1/proof/match.txt | head -50; done
