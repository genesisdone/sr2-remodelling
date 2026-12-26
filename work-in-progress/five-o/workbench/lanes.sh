# lanes.sh N MODEL... : N builds side by side; a new one starts only when 16 GB can still be promised; starts are 25 s apart. Run it from anywhere; MODEL is a folder under Models, e.g. Ward/Bed. Says when a build broke off
export W="@MODELS@/Workbench" T="@TEMP@"
n=$1;shift
one(){ until mkdir /tmp/lane.lock 2>/dev/null;do sleep 2;done; python "@MODELS@/Workbench/jw/room.py" 16 >/dev/null; (sleep 25; rmdir /tmp/lane.lock)& bash "$W/batch.sh" "$1" >/dev/null; b=/tmp/b_$(basename $1).txt; echo "$(date +%T) $1 $(grep -m1 "^DONE\|^NOT DONE" $b | cut -c1-120) $(grep -qi "exception\|MemoryError\|not made" $b && echo BROKE OFF)"; }
export -f one; date +%T; printf '%s\n' "$@" | xargs -P $n -I{} bash -c 'one {}'; echo ALLDONE
