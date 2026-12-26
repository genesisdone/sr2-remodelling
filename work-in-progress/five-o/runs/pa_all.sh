T="@TEMP@"
bash "$T/paintall_run.sh" V8Drive:Drive V8Intake:Intake > "$T/pa1.txt" 2>&1 &
sleep 2; bash "$T/paintall_run.sh" V8Engine:Engine,Fittings AutoGearbox:Gear > "$T/pa2.txt" 2>&1 & wait
