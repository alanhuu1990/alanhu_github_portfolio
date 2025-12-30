
"""Synthetic data extractor demo (sanitized).
Reads CSV and writes a summary (counts, min/max).
"""
import csv, statistics
from pathlib import Path

inp = Path(__file__).parent.parent / 'data' / 'input.csv'
out = Path(__file__).parent.parent / 'data' / 'summary.txt'

with inp.open() as f:
    r = list(csv.DictReader(f))
vals = [float(row['value']) for row in r]

out.write_text(f"count={len(vals)}
min={min(vals):.3f}
max={max(vals):.3f}
mean={statistics.mean(vals):.3f}
")
print(f"Wrote {out}")
