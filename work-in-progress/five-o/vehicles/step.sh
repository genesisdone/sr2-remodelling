# step.sh NAME [views] : rebuild grey, run cf + pre, list faults with piece names
. "@MODELS@/Vehicles/env.sh" $1; shift
[ -d game ] && ls game/*_LOD0.glb >/dev/null 2>&1 || [ -f art/clay0.npz ] || python "@TOOL@/checks/drawings_check.py" --plan . && python "@TOOL@/checks/detail_check.py" --plan . && python "@TOOL@/checks/match_check.py" --plan . || { echo "plan first"; exit 1; }
L="0 1 2 3" C=230 c c ${@:-front} 2>&1 | grep -v "box\|Zero"
bash ../../../Workbench/cf.sh > proof/cf.txt 2>&1; bash ../../../Workbench/pre.sh 400 > proof/pre.txt 2>&1; python ../../who.py | cut -c1-${W_:-230} > proof/who.txt; head -${N_:-90} proof/who.txt
python "@TOOL@/checks/match_check.py" . --shape "@TEMP@/chk/$(basename "$(dirname "$PWD")")_0.npz" > proof/match.txt 2>&1; cut -c1-230 proof/match.txt | head -60
