# Reproducing data in "Setting the radiological baseline: measuring natural radioactivity (²²⁶Ra, ²³²Th, ⁴⁰K) in agricultural soils of Farta District, Ethiopia, and assessing potential health risks" with a random number generator

**Summary**

- All 54 cells of the **Latitude** and **Longitude** columns of Table 3 (27 soil-sample locations, SM1 to SM27) are reproduced to their printed six decimals by one NumPy program: `np.random.seed(42)`, then 27 uniform draws for latitude and the next 27 for longitude.
- The paper presents these as the GPS-tracked positions of the samples ("tracked using Global Positioning System (GPS)", Methodology, Sample collection). It does not say they were generated, and its data availability statement offers the data "upon reasonable request".
- The activity columns (²²⁶Ra, ²³²Th, ⁴⁰K) are not reproduced by any generator I tried. Raeq, the Table 6 indices and most of the printed uncertainties are arithmetic on them (see Supporting observations).
- 20 of the 27 coordinate pairs lie outside the district box the Methods give for Farta (11°40′ to 12°2′ N, 37°50′ to 38°18′ E).

## Paper

Tadesse Abate Gobaw. "Setting the radiological baseline: measuring natural radioactivity (²²⁶Ra, ²³²Th, ⁴⁰K) in agricultural soils of Farta District, Ethiopia, and assessing potential health risks". *Journal of Radiation Research* 67(4), 2026, pages 498-515 (article rrag041).
DOI: [10.1093/jrr/rrag041](https://doi.org/10.1093/jrr/rrag041). Europe PMC: [PMC13400575](https://europepmc.org/article/PMC/PMC13400575).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 3 lists, for 27 samples, "S. code", "Latitude", "Longitude", the activity concentrations of ²²⁶Ra, ²³²Th and ⁴⁰K (each as value ± SD), "Raeq" and "ADR". Caption: "Activity concentrations of 226Ra, 232Th, 40K (Bq.kg−1), activity equivalent of radium Raeq, Bq.kg−1) and absorbed dose rate (ADR, nGy.h−1) measured in farmland soils". Footnote: "S. = sample; the ± values = actual measurement uncertainties (SDs)."

What the paper says about the samples (Methodology, Sample collection): "Twenty-seven soil samples were collected from different locations in Farta, Ethiopia, at a depth of 5–9 cm, tracked using Global Positioning System (GPS)." Figure 4 is captioned "Machine learning–interpolated spatial distribution of radionuclide concentration (a) 226Ra, (b) 232Th, (c) 40K and (d) Raeq in Farrta District, Ethiopia." The Results state "the elevated and non-random nature of the measured concentrations" (Activity concentrations in soil). Data availability: "The data and source code supporting this study will be provided upon reasonable request to the corresponding author." I found no sentence calling the coordinates simulated, generated or randomised.

## Finding

The complete program that generates every claimed cell (Python; runs as it stands):

```python
import numpy as np

np.random.seed(42)
latitude = np.random.uniform(11.5333, 12.05, 27)      # draws 0-26
longitude = np.random.uniform(37.5167, 38.7167, 27)   # draws 27-53

for i in range(27):
    print(f"SM{i + 1}", f"{latitude[i]:.6f}", f"{longitude[i]:.6f}")
```

- **Ranges and distribution.** Latitude is uniform on [11.5333, 12.05); longitude is uniform on [37.5167, 38.7167). The constants are the roundest ones that reproduce every cell.
- **Stream positions.** One seeded stream, drawn in order: draws 0-26 give the 27 latitudes (SM1 to SM27), draws 27-53 the 27 longitudes. There is no gap between the two columns.
- **Printing.** The generated value rounded to six decimals equals the printed cell, with trailing zeros dropped (`11.939` is 11.939000, `37.57244` is 37.572440). The largest |published − generated| is 4.95e-07, within the half-step of 5e-07.
- **Derived columns.** None are derived from these two columns.
- The paper does not state that the coordinates were simulated or generated.

Run `python replay.py`; it writes `compare.csv` and prints, as its last line:

```
54 of 54 claimed cells reproduced.
```

## Published vs generated values

Rounded to six decimals as printed; first five and last three rows (all 27 are in `compare.csv`).

<table>
<tr><th rowspan="2">S. code</th><th colspan="2">Latitude</th><th colspan="2">Longitude</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>SM1</td><td>11.726825</td><td>11.726825</td><td>38.133781</td><td>38.133781</td></tr>
<tr><td>SM2</td><td>12.024534</td><td>12.024534</td><td>38.227597</td><td>38.227597</td></tr>
<tr><td>SM3</td><td>11.911521</td><td>11.911521</td><td>37.57244</td><td>37.572440</td></tr>
<tr><td>SM4</td><td>11.842627</td><td>11.842627</td><td>38.245754</td><td>38.245754</td></tr>
<tr><td>SM5</td><td>11.613915</td><td>11.613915</td><td>37.721329</td><td>37.721329</td></tr>
<tr><td>SM25</td><td>11.768951</td><td>11.768951</td><td>38.446859</td><td>38.446859</td></tr>
<tr><td>SM26</td><td>11.939</td><td>11.939000</td><td>38.644099</td><td>38.644099</td></tr>
<tr><td>SM27</td><td>11.636471</td><td>11.636471</td><td>38.590493</td><td>38.590493</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Box in the Methods.** The Methods place Farta "between the coordinates 11°40′ to 12°2′ N North and 37°50′ to 38°18′E East". Table 3 has latitudes 11.543936 to 12.034452 and longitudes 37.557966 to 38.680202; 10 latitudes, 18 longitudes and 20 of 27 samples (either coordinate) fall outside that box. The generator's box (11.5333 to 12.05, 37.5167 to 38.7167) is wider than the district box.
2. **Raeq.** Ra + 1.43 Th + 0.077 K, computed from the printed integer activities, equals the printed Raeq in 27 of 27 rows. The paper's equation prints 1.34 instead of 1.43 (1.34 matches 0 of 27).
3. **Uncertainties.** The printed SD of ²²⁶Ra, ²³²Th and ⁴⁰K equals round(0.30 × value) in 26, 24 and 26 of 27 rows (SD/value 0.294 to 0.333). The printed SD of Raeq and of ADR equals 0.30 times the quadrature sum of the input terms in 25 of 27 rows each. The text describes these as "actual measurement uncertainties (SDs)" and says they were "propagated from counting statistics, emission probabilities, efficiency calibration and mass measurement" (Methodology).
4. **ADR.** 0.462 Ra + 0.604 Th + 0.0417 K from the printed activities equals the printed ADR in 23 of 27 rows (largest difference 0.053), so it is also derived from them, possibly from unrounded inputs.
5. **Table 6.** Hex, Hin and AED recomputed from Table 3 with the usual formulas equal the printed values in 27 of 27 rows each. ELCR differs for SM2 (printed 0.4) and SM12 (printed 166).
6. **Table 4.** Means (144.33, 140.48, 340.07), skewness and kurtosis of Table 3 equal the printed values. The printed "t-statistics" (8.82, 8.85, 9.55, 9.89, 10.01) equal mean/(SD/√27), a test against zero. The text says they show "highly significant differences from global reference values"; a test of ²²⁶Ra against 32 Bq/kg gives 6.87 and of ⁴⁰K against 412 gives −2.02. Table 4's maximum ²²⁶Ra is 340 ± 103; Table 3's is 342 ± 103 (SM19).
7. **Stream search.** The largest |Pearson r| between an activity column and any 27-draw window of the seed-42 uniform or normal stream (3,740 windows) is 0.70, a chance-sized value for that many windows; the latitude column gives 1.0000 at draws 0-26.
   Separately, `rngdetect screen` (ordered, sorted and trend matching against its main index of generators and seeds) on the five value columns ²²⁶Ra, ²³²Th, ⁴⁰K, Raeq and ADR returned no hits; input and output are in `screen/`. A deeper, order-free pass on a wider version of the table stopped at its 600 s limit with no hits and is not counted as a negative.
8. **Coordinates and measurements.** Correlations between latitude or longitude and the five activity columns range from −0.11 to +0.44 (largest: ⁴⁰K with latitude).
9. **Transcription.** All 54 coordinate strings appear exactly as in the XML on page 6 of the PDF. SM15's ⁴⁰K SD is printed "81." in both.

## Not explained

- **The activity columns (²²⁶Ra, ²³²Th, ⁴⁰K) and their ±.** No generator reproduced them in the searches of observation 7 (not an exhaustive negative: the deeper order-free pass did not finish). Their printed SDs follow a near-constant 30% rule (observation 3); the repository does not establish where that rule comes from.
- **ADR in 4 of 27 rows** and the SDs in 2 of 27 rows (Raeq) and 2 of 27 rows (ADR): possibly rounding of unrounded inputs, not tested.
- **Why the coordinates equal a seeded uniform draw.** The repository cannot say. Possible explanations include placeholder or illustrative coordinates inserted for the maps, coordinates anonymised or shifted before publication, or an undisclosed generation step.
- The four blocks the screen reported overlap (25 + 27 + 15 + 8 = 75 values); the replay here covers the 54 distinct cells.

## Open checks

- Whether the positions drawn in Figure 4 correspond to Table 3's coordinates (not checked).
- Whether an earlier version of this work (thesis, preprint, conference paper) exists with a different coordinate table (not searched for).
- Whether the authors hold the original GPS log (the paper offers data on request).
- The range of other (low, high) constants that would reproduce the same 54 cells was not mapped.

## Technical notes

- The stream is NumPy's legacy `RandomState` (MT19937) after `np.random.seed(42)`; `np.random.uniform(low, high, n)` is `low + (high - low) * random_sample(n)`, one 53-bit double per draw. A MATLAB `rng(42); rand` stream is the same sequence of doubles.
- Latitude draws 0-26 and longitude draws 27-53 are consecutive, so the two columns were drawn by one program in that order.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, open-access PDF tables, 2026-11-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | https://pmc-oa-opendata.s3.amazonaws.com/PMC13400575.1/PMC13400575.1.pdf [page 6], column 'p6 col@x197 y121' | `np.random.seed(42)`, then `37.5167 + 1.2 * np.random.random_sample(54)` | `rng(42)`, then `37.5167 + 1.2 * rand(54, 1)` | 27–53 | 27 of 27 |
| F1B2 | https://pmc-oa-opendata.s3.amazonaws.com/PMC13400575.1/PMC13400575.1.pdf [page 6], column 'p6 col@x135 y121' | `np.random.seed(42)`, then `11.5333 + 0.5167 * np.random.random_sample(25)` | `rng(42)`, then `11.5333 + 0.5167 * rand(25, 1)` | 0–24 | 25 of 25 |
| F1B3 | https://pmc-oa-opendata.s3.amazonaws.com/PMC13400575.1/PMC13400575.1.pdf [page 6], column 'p6 col@x197 y121' | `np.random.seed(42)`, then `37.5167 + 1.2 * np.random.random_sample(54)` | `rng(42)`, then `37.5167 + 1.2 * rand(54, 1)` | 39–53 | 15 of 15 |
| F1B4 | https://pmc-oa-opendata.s3.amazonaws.com/PMC13400575.1/PMC13400575.1.pdf [page 6], column 'p6 col@x197 y121' | `np.random.seed(42)`, then `37.5167 + 1.2 * np.random.random_sample(38)` | `rng(42)`, then `37.5167 + 1.2 * rand(38, 1)` | 30–37 | 8 of 8 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `Journal-of-Radiation-Research-2026-PMC13400575-10.1093--jrr--rrag041-farta-soil-radioactivity.csv` | Table 3 transcribed from the article XML (all 27 rows, the paper's column names) |
| `table4_summary.csv`, `table6_indices.csv` | Tables 4 and 6 transcribed, used by `checks.py` |
| `replay.py` | regenerates Latitude and Longitude with NumPy, compares every cell, writes `compare.csv` |
| `compare.csv` | published, generated (exact) and diff for every coordinate cell |
| `checks.py` | recomputes the paper's derived columns and summaries; stream search |
| `screen/` | saved `rngdetect screen` output for the activity columns |
| `requirements.txt` | Python dependencies |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "None declared."
