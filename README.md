# MH370 radar records: a screen against stated Boeing 777 assumptions

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25210434.svg)](https://doi.org/10.5281/zenodo.25210434)

Latest version: [10.5281/zenodo.25210434](https://doi.org/10.5281/zenodo.25210434) · all versions: [10.5281/zenodo.25160118](https://doi.org/10.5281/zenodo.25160118)

## Corrections (v2.2, 2026-12-14)

An independent citation audit found that PRIOR_ART.md misdescribed one source. I read the report and fixed the entry:

- The mh370-caption.net report (Marchand, trise5631 and Blelly, v1.a, April 2024) was described as an analysis of a
  Kuala Lumpur radar, a different sensor from the military radar. That is wrong. "KLumpur LSTRP" means Kuala Lumpur to the
  last radar point at 18:22:12, and the report analyses the Geoscience Australia digital track, which its authors judge to
  be the Malaysian military track. Its ±2,000 ft is the stated precision of a vertical profile they infer from radar
  coverage geometry. The entry now gives the authors, version and date, and the actual reason it is not used: the dataset
  has no recorded heights or speeds after IGARI, so it has no values to compare with the SIR and DSTG records screened here.
- After a blind review of this correction, the entry also says the dataset has no time stamps: the authors call their
  time labels "a theoretical exercise".

No code, data or result changed.

Status: version 2.2 (citation correction only, see above). Three rounds of blind clean-room referee review: R1 and R2 REVISE, R3 ACCEPT with two
copy edits (applied). The reports and a one-line response per item are in `referee/`.

## Question

Are the timed radar records of MH370 published in the Malaysian Safety Investigation Report (SIR, 2 July
2018), with those in the DSTG book *Bayesian Methods in the Search for MH370* (2016), consistent with each
other and with a screening envelope for a Boeing 777-200ER? This is a reproducible sensitivity study of
published descriptions and figures, not a track reconstruction.

## Method in brief

- `FREEZE.md` is a disclosed internal plan written before any statistic was computed, but after the SIR text
  and figures had been read. Treat the work as exploratory. `RESULT.md` lists the known places where the
  execution differs from the plan; the executed error models are a separate scenario from the plan's.
- Every selected record has a row in `data/fixes.csv` with its source page. The code checks the listed CSV fields
  against its own inputs on every run.
- Errors are propagated by Monte Carlo under stated assumptions. A value is said to stand out when
  (excess over the screen) / SD > 3. That is a descriptive ratio, not a probability.

## Result (details and all numbers in `RESULT.md`)

- **Positions.** For the eight selected end-point pairs, no median minimum average speed exceeds the
  599.6 kt screen. The fastest median is M1 -> M2, 554 +/- 36 kt, whose upper tail goes above it. This
  screen does not fit a track or validate any position, and how well it would detect errors in the real
  fixes is not established: the synthetic point experiment in `RESULT.md` uses known bearings and
  synthetic waypoint times that the real records lack, so its counts describe that set-up only.
- **Military heights.** Under an assumed 1,000 ft error, the 58,200 ft and 47,500 ft heights and the
  18:00:59 -> 18:01:59 change stand out (ratios 15.1, 4.4, 9.8). The 17:37:35 -> 17:37:59 change depends on
  the statistic (2.8 or 5.0). The 500 kt at 4,800 ft value does not stand out once height error is
  included (2.8). The SIR and Boeing already doubt this series.
- **195 nm.** "About 195 nm from Butterworth" is 56 nm from "10 nm after MEKAR" **if** both describe
  18:22:12. The text does not establish that.
- **18:22:12 -> 18:25:27.** From 10 nm after MEKAR the minimum speed to the log-on ring is 444 +/- 153 kt;
  from a literal 10 nm north of MEKAR, 628 +/- 158 kt. These are minimum average speeds, not speed estimates. One R600 timing value cannot tell cruise from a
  slow-down.
- **Controls.** Limited implementation checks of the S1-S5 code, all passed (the run fails otherwise).
  They do not calibrate a false-alarm rate. C4 is a loose overlay tolerance.

For a reconstruction these suggest admissible assumptions (leave the heights out of a baseline fit; do
not enforce 195 nm and MEKAR+10 nm together), not conclusions established by these data.

## Limits

Published descriptions only. Error scales and the envelope margins, wind, rates and bank are assumptions.
Vmo/Mmo (330 KIAS / M0.87) rest on a TCDS the R1 referee read and the authors could not download. The SIR, DSTG and
Boeing radar series differ and are not reconciled.

## Prior work

The SIR, Boeing (SIR Appendix 1.6E), DSTG chapter 4, the Independent Group (2014) and Victor Iannello
(2015-2018) already analysed these records, including the heights, the 18:22 end and the ring. No priority
is claimed for any physical conclusion. See `PRIOR_ART.md`.

## Reproduce

```
bash code/run_all.sh            # python3 with numpy; set PYTHON=/path/to/python to choose one
```

The run checks the inputs, then writes `results/results.json` and `results/extras.json` (fixed seeds) and
exits non-zero if the input check or a control fails. Tested with Python 3.14.9 and NumPy 2.5.5.
`code/tools/` holds the render, crop and zoom helpers used for digitising (they need the source PDFs, which
are not redistributed; URLs and SHA256 in `SOURCES.md`). `MANIFEST.sha256` lists every file in the
release; check with `shasum -a 256 -c MANIFEST.sha256`. Distribute exactly the files it lists. Source PDFs
and referee audit files are not part of the release; `code/make_manifest.py` skips PDFs and audit folders
but should be run only in a clean staging copy.

## Files

| path | contents |
|---|---|
| `FREEZE.md` | written plan (unchanged since it was written) |
| `RESULT.md` | executed-versus-planned table, source record, results, controls, post-hoc items, limits |
| `TIMELINE.md` | file-system times |
| `SOURCES.md` | URLs, hashes, verified coordinates, assumptions |
| `PRIOR_ART.md` | prior work |
| `data/fixes.csv` | records with source pages |
| `results/` | JSON outputs |
| `code/` | analysis, input check, manifest and digitising helpers |
| `referee/` | R1 and R2 reports (included deliberately) and the response |

## License and citation

Code, text and tables are CC BY 4.0 (`LICENSE`). Sources are credited in `LICENSE` and `SOURCES.md`. DSTG
chapter 4 is CC BY-NC 4.0; only facts read from it are used and no figure is reproduced. Citation metadata
is in `CITATION.cff`, which identifies the author, so this bundle is not anonymous.
