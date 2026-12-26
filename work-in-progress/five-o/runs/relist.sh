# relist.sh NAME : lists written anew, then the photo and shape checks on the last dump (about 40 s)
cd "@MODELS@/Vehicles"; for f in enginelists partforms partsizes fasteners;do python $f.py 2>&1 | grep -i "error\|what is\|assert\|line ";done
K="@TOOL@/checks"; cd $1/R1; for q in drawings detail match size form;do (python "$K/${q}_check.py" --plan . | grep -v "^ok" | cut -c1-220 | head -12) & done; wait
python "$K/match_check.py" . --shape "@TEMP@/chk/$1_0.npz" > proof/m1.txt 2>&1 & python "$K/form_check.py" . --shape "@TEMP@/chk/$1_0.npz" 2>&1 | grep "^FORM" > proof/f1.txt & wait; cut -c1-240 proof/m1.txt proof/f1.txt
