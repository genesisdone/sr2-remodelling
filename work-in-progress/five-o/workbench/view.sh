# view.sh "FAR VIEWS" "NEAR VIEWS" : all levels of the far views -> lv.jpg, near views -> a1.jpg, a2.jpg
export W="@MODELS@/Workbench" T="@TEMP@"
. "$W/k.sh"; for l in 1 2 3; do k scene wear $l soft $1 >/dev/null 2>&1; done; k scene wear 0 soft $1 $2 >/dev/null 2>&1
python "$W/lv.py" 330 $1; set -- $2; a=(); for v in "$@"; do a+=(proof/${v}_soft_wear0.png); done
python "$W/row.py" a1.jpg 400 "${a[@]:0:5}"; [ ${#a[@]} -gt 5 ] && python "$W/row.py" a2.jpg 400 "${a[@]:5:6}"; true
