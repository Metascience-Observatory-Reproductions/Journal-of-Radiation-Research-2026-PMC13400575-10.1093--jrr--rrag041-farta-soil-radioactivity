"""Regenerate the Latitude and Longitude columns of Table 3 with NumPy only and compare them with the
published values.

One program: seed once with 42, draw 27 latitudes, then 27 longitudes (stream positions 0-26 and 27-53).
Writes compare.csv (published, generated, diff for every cell) and exits non-zero unless every cell
equals the published value at its printed precision (six decimals, so half a step is 5e-7).
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV = next(HERE.glob("Journal-of-Radiation-Research-*.csv"))
TOL = 5e-7  # half of the printed step (6 decimals)

np.random.seed(42)
latitude = np.random.uniform(11.5333, 12.05, 27)      # draws 0-26
longitude = np.random.uniform(37.5167, 38.7167, 27)   # draws 27-53

rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
assert len(rows) == 27
out, n_ok = [], 0
for i, r in enumerate(rows):
    rec = {"row": i + 1, "S. code": r["S. code"]}
    for name, gen in (("Latitude", latitude), ("Longitude", longitude)):
        pub = float(r[name])
        d = pub - float(gen[i])
        ok = abs(d) <= TOL
        n_ok += ok
        rec[f"{name}_published"] = r[name]
        rec[f"{name}_generated"] = repr(float(gen[i]))
        rec[f"{name}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

n = 2 * len(rows)
print(f"Latitude : {sum(abs(float(r['Latitude_diff'])) <= TOL for r in out)} of {len(out)} cells reproduced (draws 0-26)")
print(f"Longitude: {sum(abs(float(r['Longitude_diff'])) <= TOL for r in out)} of {len(out)} cells reproduced (draws 27-53)")
print(f"\n{n_ok} of {n} claimed cells reproduced.")
sys.exit(0 if n_ok == n else 1)
