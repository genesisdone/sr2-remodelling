T="@TEMP@"
bash "$T/paintall_run.sh" V8Intake:Intake V8Drive:Drive > "$T/pa1.txt" 2>&1 &
(sleep 4; bash "$T/paintall_run.sh" AutoGearbox:Gear V8Engine:Engine,Fittings > "$T/pa2.txt" 2>&1) & wait
