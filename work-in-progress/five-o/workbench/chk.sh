export W="@MODELS@/Workbench" T="@TEMP@"
python -X utf8 ~/.codex/skills/remaster-game-prop/scripts/finish_check.py . 2>&1 | tail -3 | cut -c1-300; for f in checks/*.txt; do grep -v "^ *ok\|^ok\|| ok$\|flat-waste\|^class\|^  *[A-Z][a-z]*  *[0-9]" $f | cut -c1-230 | head -${1:-12}; done
