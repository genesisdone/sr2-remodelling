"""Own stains for this bay; see PartitionA03/R1/paint.py."""
from pathlib import Path
exec(compile((Path.cwd().parents[1]/"PartitionA03/R1/paint.py").read_text(encoding="utf8"),"partition_paint.py","exec"))
