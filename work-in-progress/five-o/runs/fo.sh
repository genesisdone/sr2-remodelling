# fo.sh NAME... : counts and form check on fresh dumps
cd "@MODELS@/Vehicles";C="@HOME@/.codex/skills/remaster-game-prop/scripts";T="@TEMP@"
for m in "$@";do (python "$C/form_check.py" $m/R1 --shape "$T/chk/${m}_0.npz" > "$T/fo_$m.txt" 2>&1;echo "== $m" $(for l in 0 1 2 3;do python counts.py $m $l | tail -1 | cut -d' ' -f1,2;done) >> "$T/fo_$m.txt") & done;wait
for m in "$@";do tail -1 "$T/fo_$m.txt";grep FORM "$T/fo_$m.txt" | sort -u | cut -c1-300;done
