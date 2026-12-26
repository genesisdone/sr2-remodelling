# two.sh NAME... : texture chain of models, two at a time, each its own log
T="@TEMP@"
for n in "$@"; do bash "$T/tex2.sh" $n clay bake shade game tex fit tex > "$T/ch_$n.txt" 2>&1 & [ $(jobs -r | wc -l) -ge 2 ] && wait -n; done; wait
for n in "$@"; do cat "$T/ch_$n.txt"; grep -- "<--" "$T/pt_$n.txt" | cut -c1-300; done
