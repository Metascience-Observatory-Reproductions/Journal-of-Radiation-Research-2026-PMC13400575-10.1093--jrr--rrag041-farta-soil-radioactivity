"""Consistency checks on Table 3 that need no random-number generator (except check 10, which compares
the other columns with the same seed-42 stream). Run: python checks.py"""
import csv
import re
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(next(HERE.glob("Journal-of-Radiation-Research-*.csv")), encoding="utf-8")))
n = len(rows)


def split(col):
    v, s = [], []
    for r in rows:
        a, b = re.match(r"^([\d.]+) ± ([\d.]+)$", r[col]).groups()
        v.append(float(a))
        s.append(float(b))
    return np.array(v), np.array(s)


lat = np.array([float(r["Latitude"]) for r in rows])
lon = np.array([float(r["Longitude"]) for r in rows])
Ra, sRa = split("226Ra")
Th, sTh = split("232Th")
K, sK = split("40K")
Raeq, sRaeq = split("Raeq")
ADR, sADR = split("ADR")
cols = {"226Ra": Ra, "232Th": Th, "40K": K, "Raeq": Raeq, "ADR": ADR}

print(f"1. Table 3 has {n} rows (S. codes {rows[0]['S. code']} to {rows[-1]['S. code']}); the Methods say 27 samples.")

# 2. coordinates against the district box given in the Methods
box_lat = (11 + 40 / 60, 12 + 2 / 60)
box_lon = (37 + 50 / 60, 38 + 18 / 60)
out_lat = ((lat < box_lat[0]) | (lat > box_lat[1])).sum()
out_lon = ((lon < box_lon[0]) | (lon > box_lon[1])).sum()
out_any = (((lat < box_lat[0]) | (lat > box_lat[1])) | ((lon < box_lon[0]) | (lon > box_lon[1]))).sum()
print(f"2. Methods: district lies between 11°40′-12°2′ N ({box_lat[0]:.4f}-{box_lat[1]:.4f}) and 37°50′-38°18′ E "
      f"({box_lon[0]:.4f}-{box_lon[1]:.4f}). Table 3: latitude {lat.min():.6f}-{lat.max():.6f}, longitude {lon.min():.6f}-{lon.max():.6f}.")
print(f"   {out_lat} latitudes, {out_lon} longitudes and {out_any} of {n} samples (either coordinate) fall outside that box.")

# 3. printed precision of the coordinates
dec = [len(r["Latitude"].split(".")[1]) for r in rows] + [len(r["Longitude"].split(".")[1]) for r in rows]
print(f"3. Decimals printed in the coordinates: {sorted(set(dec))}; cells with fewer than 6 decimals: {sum(d < 6 for d in dec)} "
      "(trailing zeros dropped, e.g. 11.939 = 11.939000, 37.57244 = 37.572440).")

# 4. Raeq
for coef in (1.43, 1.34):
    calc = Ra + coef * Th + 0.077 * K
    print(f"4. Raeq = Ra + {coef} x Th + 0.077 x K, rounded to integers, equals the printed Raeq in "
          f"{(np.round(calc) == Raeq).sum()} of {n} rows (largest |difference| {np.abs(calc - Raeq).max():.3f}). "
          + ("The paper's Eq. 3 prints 1.34." if coef == 1.34 else "Standard coefficient."))

# 5. ADR
calc = 0.462 * Ra + 0.604 * Th + 0.0417 * K
print(f"5. ADR = 0.462 Ra + 0.604 Th + 0.0417 K from the printed (rounded) activities, rounded to 0.1, equals the printed ADR in "
      f"{(np.round(calc, 1) == ADR).sum()} of {n} rows (largest |difference| {np.abs(calc - ADR).max():.3f}).")

# 6. uncertainties
parts = []
for name, v, s in (("226Ra", Ra, sRa), ("232Th", Th, sTh), ("40K", K, sK)):
    parts.append(f"{name}: {(np.round(0.3 * v) == s).sum()} of {n}")
    r = s / v
    parts[-1] += f" (SD/value {r.min():.3f}-{r.max():.3f})"
print("6. Printed SD = round(0.30 x activity): " + "; ".join(parts) + ".")
s_raeq = 0.3 * np.sqrt(Ra ** 2 + (1.43 * Th) ** 2 + (0.077 * K) ** 2)
s_adr = 0.3 * np.sqrt((0.462 * Ra) ** 2 + (0.604 * Th) ** 2 + (0.0417 * K) ** 2)
print(f"   Raeq SD = 0.30 x sqrt(Ra^2 + (1.43 Th)^2 + (0.077 K)^2) rounded to 0.1 equals the printed value in {(np.round(s_raeq, 1) == sRaeq).sum()} of {n}; "
      f"ADR SD = 0.30 x sqrt((0.462 Ra)^2 + (0.604 Th)^2 + (0.0417 K)^2): {(np.round(s_adr, 1) == sADR).sum()} of {n}.")

# 7. Table 6 indices
t6 = list(csv.DictReader(open(HERE / "table6_indices.csv", encoding="utf-8")))[:n]
Hin = np.array([float(r["Hin"]) for r in t6])
Hex = np.array([float(r["Hex"]) for r in t6])
AED = np.array([float(r["AED (mSv·y-1)"]) for r in t6])
ELCR = np.array([float(r["ELCR (×10-2)"]) for r in t6])
hex_ = Ra / 370 + Th / 259 + K / 4810
hin_ = Ra / 185 + Th / 259 + K / 4810
aed_ = ADR * 8760 * 0.4 * 0.7e-6
print(f"7. Table 6 from Table 3: Hex = Ra/370 + Th/259 + K/4810 equal in {(np.round(hex_, 2) == Hex).sum()} of {n}; "
      f"Hin = Ra/185 + Th/259 + K/4810 equal in {(np.round(hin_, 2) == Hin).sum()} of {n}; "
      f"AED = ADR x 8760 x 0.4 x 0.7e-6 equal in {(np.round(aed_, 2) == AED).sum()} of {n} (2 decimals).")
elcr_ = AED * 70 * 0.05
bad = [(r["S. code"], r["ELCR (×10-2)"], round(e, 2)) for r, e in zip(t6, elcr_) if abs(float(r["ELCR (×10-2)"]) - e) > 0.1]
print(f"   ELCR = AED x 70 x 0.05: {len(bad)} rows differ by more than 0.1: {bad} (printed vs computed).")

# 8. Table 4 against Table 3
t4 = {r["Description"]: r for r in csv.DictReader(open(HERE / "table4_summary.csv", encoding="utf-8"))}
print("8. Table 4 against Table 3 (printed | recomputed):")
for c, v in cols.items():
    mean = v.mean()
    sd1, sd0 = v.std(ddof=1), v.std(ddof=0)
    sk, ku = stats.skew(v), stats.kurtosis(v)
    t0 = mean / (sd1 / np.sqrt(n))
    print(f"   {c:5s} mean {t4['Mean'][c]} | {mean:.2f}; SD {t4['SD'][c]} | n-1: {sd1:.2f}, n: {sd0:.2f}; "
          f"skew {t4['Skewness'][c]} | {sk:.2f}; kurtosis {t4['Kurtosis'][c]} | {ku:.2f}; "
          f"t {t4['t-statistics'][c]} | mean/(SD/sqrt(n)) = {t0:.2f}; max {t4['Maximum'][c].split(' ')[0]} | {v.max():.1f}; min {t4['Minimum'][c].split(' ')[0]} | {v.min():.1f}")
for c, ref in (("226Ra", 32), ("232Th", 45), ("40K", 412)):
    t = stats.ttest_1samp(cols[c], ref)
    print(f"   t of {c} against a reference of {ref} Bq/kg: {t.statistic:.2f}; against 0: {cols[c].mean() / (cols[c].std(ddof=1) / np.sqrt(n)):.2f}")

# 9. typesetting slips
print("9. Printing slips: 40K of SM15 is '" + rows[14]["40K"] + "' (the SD ends in a decimal point with no digit after it); Table 6 ELCR for "
      + ", ".join(f"{r['S. code']} = {r['ELCR (×10-2)']}" for r in t6 if r["S. code"] in ("SM2", "SM12")) + ".")

# 10. do the other columns come from the same seed-42 stream?
best = []
rs = np.random.RandomState(42)
u = rs.random_sample(400)
rs = np.random.RandomState(42)
z = rs.standard_normal(400)
for dist, s in (("uniform", u), ("normal", z)):
    for off in range(0, 400 - n + 1):
        for c, v in cols.items():
            best.append((abs(np.corrcoef(s[off:off + n], v)[0, 1]), dist, off, c))
best.sort(reverse=True)
print(f"10. Largest |Pearson r| between a Table 3 activity column and any {n}-draw window of the seed-42 uniform or normal stream "
      f"({len(best)} windows tried): {best[0][0]:.2f} ({best[0][1]}, draws from {best[0][2]}, {best[0][3]}). "
      f"For comparison the same search on the latitude column finds r = "
      f"{max(abs(np.corrcoef(u[o:o + n], lat)[0, 1]) for o in range(0, 400 - n + 1)):.4f}.")

# 11. coordinates and measured values
print("11. Pearson r between latitude / longitude and the five activity columns:")
for c, v in cols.items():
    print(f"   {c:5s} lat {np.corrcoef(lat, v)[0, 1]:+.2f}, lon {np.corrcoef(lon, v)[0, 1]:+.2f}")

# 12. optional: PDF text equals the XML table (needs sources/)
pdf = HERE / "sources" / "10.1093--jrr--rrag041.pdf"
if pdf.exists():
    import fitz
    text = fitz.open(pdf)[5].get_text()
    toks = set(text.split())
    miss = [r[k] for r in rows for k in ("Latitude", "Longitude") if r[k] not in toks]
    print(f"12. PDF page 6 text contains {2 * n - len(miss)} of {2 * n} latitude/longitude strings exactly as in the XML table.")
else:
    print("12. (skipped: sources/10.1093--jrr--rrag041.pdf not present)")
