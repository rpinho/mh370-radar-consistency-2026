# RESULT: a screen of the published MH370 radar records against stated 777 assumptions

Version 2.1, revised after blind referee reports R1 and R2 (`referee/`; responses in
`referee/RESPONSE.md`). Plan: `FREEZE.md`, a disclosed internal plan for exploratory work written after the
SIR text and figures had been read (see `TIMELINE.md`). Code: `code/radar_check.py`, `code/extras.py`,
`code/check_inputs.py`. Outputs: `results/results.json`, `results/extras.json`. Inputs: `data/fixes.csv`,
checked against the code on every run. Sources: `SOURCES.md`.

Every number below is a ratio or interval under stated assumptions (error sizes, envelope margins, wind,
description models). A ratio "excess / SD > 3" is a descriptive screen. It is not a calibrated probability,
and no statement here says that a value is physically impossible.

## Short answer

1. **Position end-point screen.** For the eight selected consecutive end-point pairs (16:42:31 to
   18:22:12, using "10 nm after MEKAR" for 18:22:12), no median minimum average ground speed exceeds the
   screening limit (the M1 -> M2 upper tail does). This is a weak lower-bound test: it does not fit a joint
   track or validate any position, and its sensitivity to errors in the real fixes is not established here.
   Passing it gives no positive reliability estimate for the positions.
2. **Military heights (Fig 1.1B).** Under an assumed independent 1,000 ft error per blip, two printed
   heights (58,200 and 47,500 ft) and one height change (18:00:59 -> 18:01:59) sit well outside the
   screening values. One further change (17:37:35 -> 17:37:59) passes or fails depending on the statistic
   chosen. Each comes with the error at which it would stop standing out. These say the printed heights are
   hard to read as aircraft geometric motion under these assumptions. They do not show which value is
   wrong, and the SIR and Boeing (Appendix 1.6E) already doubt this series.
3. **The 195 nm range.** "About 195 nm from Butterworth" and "10 nm after MEKAR" are 56 nm apart **if both
   describe 18:22:12**. The source does not settle that: the 195 nm phrase is in the paragraph covering
   18:15:25 to 18:22:12, and the SIR elsewhere says "north of MEKAR". This is reported conditionally.
4. **18:22:12 -> 18:25:27 ring.** From "10 nm after MEKAR", the required minimum speed is 444 +/- 153 kt
   (95%: 148-748). From a literal "10 nm north of MEKAR" it is 628 +/- 158 kt. With one R600 timing
   measurement (62 us) the interval is too wide to tell normal cruise from a slow-down.
5. **Controls.** The checks run are limited implementation checks of the S1-S5 pipeline, not a
   calibration of the false-alarm rate for this analysis (see Controls).

## Executed versus planned

| Item | Planned (FREEZE.md) | Release 1 (executed) | Version 2 (this file) |
|---|---|---|---|
| Plan status | written plan ("frozen design"); its hypothesis and "flag" wording are superseded by this file | same | disclosed internal plan for exploratory work; the author knew the SIR's adverse judgement and the printed values before writing it |
| Civil PSR time error | uniform +/-5 s | +/-10 s | +/-5 s |
| "X nm before/after W" | +/-0.5 nm along, 0.5 nm cross | T1/T3 +/-0.05 nm with 0.1 nm scatter; T2 at IGARI with 0.25 nm scatter | uniform +/-0.5 nm along PLUS isotropic Gaussian 0.5 nm on both axes (along-track SD 0.58 nm, not 0.29); T1 bearing +/-5 deg about the inbound course; T3 any direction; this executed model is a separate scenario from the plan's |
| "over IGARI" (T2) | not specified | see above | distance abs(U(-0.5, 0.5)) due north plus the isotropic term: a 0.25 nm northward bias, which also affects T1 -> T2. No centred-T2 sensitivity was run |
| Civil C1 distance | 6 +/- 1.5 nm | Gaussian SD 1.5 nm | same |
| Shared fixes in S1 | not stated | each leg redrew its end points | one draw per fix shared by both legs |
| S2-S5 time and height errors | +/-5 s on times, 1,000 ft on heights | times fixed; height fixed for the speed limit | both propagated (fixed-time values kept for comparison) |
| S1 pair chain | all positioned fixes | civil C1 removed from the chain (4 s from M1) | same, stated here; C1 is compared with M1 in S8 |
| South of Penang reference | 5.255 N 100.22 E (unsourced) | Batu Maung (sourced, 4.4 nm away; moved M1->M2 by about 19 kt) | same |
| 195 nm placement | on N571 beyond MEKAR | solved on the backward extension of MEKAR-NILAM (wrong leg) | on the VAMPI-MEKAR leg |
| "north of MEKAR" (SIR p. 328, Fig 1.1C) | not considered | not considered | carried as variant M3n |
| S1 low-speed check | 150 kt check and minimum-turn follow-up | not done | not done; a 480 kt note marks A1 -> A2, T3 -> M1 and M2 -> M3b |
| S4 | operational comparison for each blip | not done | not done; height clamped to 0-43,100 ft for the limit |
| S6, S7 | turn rate from consecutive text headings, no heading-error law specified; reported vs implied speed | nominal times, direct limit; unweighted means | same |
| S8 statistic | agreement of two descriptions | distance / SD as a z | separation against a simulated 99.865% quantile (about 27 draws above it); a fixed 4 s travel allowance; description errors drawn independently even for related accounts |
| S9 | scale-free ratios against neighbours, civil +/-5 s | ratios plus an absolute 500 +/- 30 kt scale; one plot point omitted | every segment divided by the mean of the five non-gap segments (not neighbours); exact times (with +/-5 s the gap ratio SD rises from 0.063 to about 0.080, R2); absolute scale only as a labelled illustration |
| S10 | distance to ring / 195 s, 20,000 draws | signed distances | 4,000 draws per start; start time sampled; minimum over a 5 deg bearing grid to 400 km; "N571" = the MEKAR-NILAM initial bearing from each start; fraction with no forward crossing reported |
| Fig 4.1 sigma | leave-one-out RMS plus 1 px | same (1.52 nm) | composite of pooled RMS, mean jackknife variance and 1 px (2.31 nm); these terms overlap; an assumption, also transferred to Fig 4.3 |
| C1 null | 25 deg banked turns, published-style records, 1,000 trials | sharp corners; no outer observation noise; truth-centred | sharp corners and constant 480 kt blips (deviation kept); one outer noise draw per trial, 400 inner draws; primary S1-S5 decisions only; synthetic waypoint descriptions carry known bearings |
| C2 | 30 km at 17:21:13, 1,000 trials | 1,000 trials | 200 trials, uniform random direction, inside the synthetic point experiment |
| Controls gating | must pass before results are read | printed only | code exits non-zero if any control fails (results.json is still written, with a failed status); M3d dropped if C4 fails. This gates completion; it cannot show when results were first inspected |
| Input record | CSV | CSV duplicated in code, not linked | `check_inputs.py` fails the run on duplicate ids or on any mismatch in the fields it lists (its docstring says which are not checked) |

Release 1 outputs are archived in the working record; the version-1 code is kept as
`radar_check_v1_release1.py` there. The archived release-1 numbers (for example F5 6.1, F6 3.02, F1 57.3 nm)
are superseded below.

## Source record

| Item | Source | How it is used |
|---|---|---|
| A1-A3 | Ashton et al. 2015 Table 9 | example reconstructed positions, not independent ACARS fixes; 0.1 deg rounding |
| T1 17:19:26, "8.6 nm to IGARI" | SIR p. 51 Fig 1.1A | annotation timed at an ATC instruction; not shown to be a measured SSR plot |
| T2 17:20:31, over IGARI | SIR p. 48 | |
| T3 17:21:13, "3.2 nm after IGARI" | SIR p. 51 Fig 1.1A | time of a display drop; direction not stated (full circle); Mode S symbol lost 17:20:36 |
| M1 17:52:31 "10 nm south of Penang Island" | SIR p. 50 | military; reference Batu Maung |
| C1 17:52:35 "approximately 6 nm south of Penang" | SIR pp. 53, 55 Fig 1.1C | civil P3426, coasting from 17:52:25; origin VPG is an assumption |
| M2 18:01:59 "area of Pulau Perak" | SIR p. 50 | military |
| M3 18:22:12 "10 nm after MEKAR" | SIR p. 52; heading 285 deg over 18:15:25-18:22:12 on p. 50; 516 kt and 29,500 ft on p. 54 | baseline end point |
| M3n "about 10 nautical miles north of MEKAR" at 18:22:12 | SIR p. 328 (printed p. 282); Fig 1.1C has both wordings | variant (literal due north, 10.6 nm from M3) |
| M3b "about 195 nm from Butterworth" | SIR p. 50, text on the page before Fig 1.1A (p. 51), following a text reference to it, covering the 18:03:09 loss and the 18:15:25 reappearance to 18:22:12 | variant; epoch ambiguous; placed on the VAMPI-MEKAR leg (Fig 1.1C) |
| M3c, M3d | DSTG Figs 4.1, 4.3 | digitised track ends; variants |
| B01-B12 | SIR p. 54 Fig 1.1B; headings p. 50 | the 273 deg heading has no time in the text and is assigned to 17:24:57 (imputed); 285 deg is stated for 18:15:25-18:22:12 |
| K1-K7 | SIR p. 58 Fig 1.1F | 7 labelled plot points (release 1 omitted P1778 17:32:39.00) |
| G1-G7 | SIR p. 59 Fig 1.1G | Selex RDP labels with times and a 4-digit field (read as ground speed, an inference). No georeferenced positions, so descriptive only. G2's time is 17:07:08.28 or .26; G6 and G7 are overprinted (059x, 060x) and carry no numeric value. Not substituted for the Fig 1.1F points |
| Other section 1.1 material | SIR pp. 61, 64-65 | foreign radar acquisition information without comparable timed positions; not used |
| Excluded labels and events | SIR p. 59 (a P1726-like label near 17:28:41 with field 0132; an A2157 label near 16:41); Fig 1.1C appearance, coast and drop events without distances | the first cannot be attributed to this flight from the figure, the second precedes the window, the events give no position |

Selection rule: timed records in SIR section 1.1, DSTG ch. 4 and Ashton Table 9 that give a position, a
height/speed value or a plot point attributable to this flight in 16:42-18:22. "Every record" in earlier
text means every selected record.

**Different radar series.** The SIR text gives military data to 18:01:59, loss at 18:03:09, reappearance at
18:15:25 and the last point at 18:22:12. DSTG (book p. 19) had regular 10 s data 16:42:27 to 18:01:49 plus
one point at 18:22:12. Boeing (Appendix 1.6E pp. 1-2) describes radar to 18:01:19, a 20 min 53 s gap and
the 18:22:12 point, and doubts the altitude and speed values. Neither DSTG nor Boeing mentions the 18:15:25
sequence. These may be different datasets or different documentation of one dataset. This release does not
reconcile them, and the 18:01:59-18:22:12 values are used only as the SIR prints them.

## Envelope (screening assumptions)

| Quantity | Value | Status |
|---|---|---|
| Ground-speed screen, any altitude | 599.6 kt (operational 561.6) | ASSUMPTION: TAS at min(1.15 x 330 KCAS, M0.87 + 0.05), ISA, plus 50 kt wind. 330 KIAS / M0.87 from JCAB TCDS No. 37 as reported by R1 (not read here) |
| Ground-speed screen at 4,800 ft | 454.7 kt (operational 402.5) | same |
| Maximum operating altitude | 43,100 ft pressure altitude | EASA TCDS IM.A.003 Iss. 16 (read). A service limitation; the military height datum is unknown |
| Climb / descent rate | 6,000 / 15,000 ft/min | ASSUMPTION |
| Acceleration | 3 kt/s | ASSUMPTION |
| Bank | 60 deg | ASSUMPTION |

## S1: end-point speed screen (shared draws; lower bounds on average path speed)

| Pair | Interval | Speed, kt (median +/- SD) | 95% | (median - 599.6) / SD |
|---|---:|---:|---:|---:|
| A1 -> A2 | 802 s | 350 +/- 11 | 330-371 | -22.8 |
| A2 -> A3 | 686 s | 451 +/- 13 | 426-476 | -11.6 |
| A3 -> T1 | 727 s | 497 +/- 9 | 480-513 | -11.3 |
| T1 -> T2 | 65 s | 490 +/- 45 | 404-581 | -2.4 |
| T2 -> T3 | 42 s | 282 +/- 69 | 150-419 | -4.6 |
| T3 -> M1 | 1,878 s | 432 +/- 6 | 419-444 | -26.0 |
| M1 -> M2 | 568 s | 554 +/- 36 | 485-624 | -1.3 |
| M2 -> M3 | 1,213 s | 488 +/- 15 | 458-518 | -7.3 |

The upper tail of M1 -> M2 reaches 624 kt, above the screen; its median does not. Variants for 18:22:12,
from M2: M3n 469 +/- 15, M3b 322 +/- 16, M3c 492 +/- 17, M3d 493 +/- 17 kt.

## Heights, rates and speeds (S2-S5)

Assumed independent errors: 1,000 ft per height, 15 kt per speed, +/-5 s uniform per time. "Fixed-time" is
the release-1 calculation (times exact), kept so that the change is visible. Break-even = the per-blip
height error at which the fixed-time ratio falls to 3.

| ID | Record | Value | Fixed-time ratio | Propagated ratio | Height-excess ratio | Break-even |
|---|---|---|---:|---:|---:|---:|
| H1 | 18:00:59 height | 58,200 ft vs 43,100 | 15.1 | 15.1 | | 5,033 ft |
| H2 | 17:45:00 height | 47,500 ft vs 43,100 | 4.4 | 4.4 | | 1,467 ft |
| H3 | 18:00:59 -> 18:01:59 (60 s) | -53,400 ft/min (sim. -53,386 +/- 3,924) | 27.2 | 9.8 | 22.2 | 9,051 ft |
| H4 | 17:37:35 -> 17:37:59 (24 s) | -36,665 ft/min (sim. -36,565 +/- 7,772; 95% -56,162 to -25,807) | 6.1 | **2.77** | 4.99 | 2,043 ft |
| V1 | 18:03:09, 500 kt at 4,800 ft | 45 kt above the 454.7 kt screen | 3.02 | **2.84** | | 15.1 kt (fixed height) |

- The propagated rate ratio for H4 falls below 3; a test on the height change itself (|dh| - 250 ft/s x dt)
  stays near 5. These are different estimands, so H4 is reported as **sensitive to the statistic**.
- V1 falls below 3 once the 4,800 ft value carries the 1,000 ft error, and would also fall below 3 with a
  0.3 kt larger allowance. It is **not retained** as a screen exceedance.
- No acceleration (largest -1.62 kt/s at H3) or climb exceeds the screen.
- The 17:52:31 height (44,700 ft) is 1.6 SD above 43,100 ft and not retained.

## S6, S7, S8, S9

- **S6 headings.** Mean rates over the intervals are 0.04, 0.03, 0.21 and 0.08 deg/s, far below 3.8 deg/s at
  60 deg and 500 kt. These are sparse nominal lower bounds with no heading error law; they say little about
  peak turn rate.
- **S7.** Position-implied M1 -> M2 554 kt vs unweighted reported mean 527 kt (ratio 0.75); M2 -> M3 488 vs
  506 kt (-1.06). Unweighted means of sparse samples; not an interpolation.
- **S8 (simulated null: both descriptions of one true point).**

  | Pair | Nominal separation | Null 99.865% quantile | Decision |
  |---|---:|---:|---|
  | M3 vs M3b (195 nm), if both at 18:22:12 | 56.0 nm | 5.8 nm | stands out, conditional on the shared epoch |
  | M3 vs M3n (north of MEKAR) | 10.6 nm | 5.2 nm | stands out; the wordings differ |
  | M1 vs C1 (4 s apart; 0.67 nm travel allowed) | 4.0 nm | 11.8 nm | within |
  | M3 vs M3c (DSTG Fig 4.1) | 2.3 nm | 9.7 nm | within |
  | M3 vs M3d (DSTG Fig 4.3) | 1.5 nm | 9.6 nm | within |

  For M3 vs M3b, a combined range error of about 18.6 nm SD would bring the scalar ratio to 3. No numerical
  test resolves which instant the 195 nm phrase describes.
- **S9 (Kota Bharu PSR, Fig 1.1F, 7 points).** The P1778 -> P1793 hand-over segment is 1.24 +/- 0.06 times
  the mean of the other five segments (alternative pixel readings: 1.25). If the other segments were
  500 +/- 30 kt this would be about 619 +/- 49 kt. That absolute value rests on the assumed scale. The
  excess corresponds to roughly 4 nm over 125 s; it does not identify a track re-initialisation or any
  other cause.

## 18:22:12 -> 18:25:27 (log-on BTO ring)

Ring range 36,905.38 km (Ashton eq. 1, BTO 12,520 us, bias -495,679 us). At 35,000 ft it crosses N571
38.5 nm after MEKAR. BTO SD 62 us (R600) gives about 9.3 km in slant range and about 15 km on the surface locally.

| Start | Minimum average speed, kt | Along 285 deg, kt | Along MEKAR-NILAM bearing, kt | No forward crossing |
|---|---|---|---|---|
| M3, 10 nm after MEKAR | 444 +/- 153 (148-748) | 481 +/- 166 (162-810) | 535 +/- 185 (181-903) | 0.08% |
| M3n, 10 nm north | 628 +/- 158 (329-944) | 681 +/- 171 | 759 +/- 192 | 0% |
| M3b, 195 nm (if 18:22:12) | 1,377 +/- 157 | 1,486 +/- 169 | 1,655 +/- 190 | 0% |
| M3c (DSTG 4.1) | 439 +/- 162 | 477 +/- 174 | 532 +/- 194 | 0.4% |
| M3d (DSTG 4.3) | 425 +/- 162 | 462 +/- 174 | 514 +/- 194 | 0.4% |

- Speeds are distance to the ring divided by the sampled elapsed time: minimum average speeds, not speed
  estimates. The minimum uses a 5 deg bearing grid out to 400 km (approximate). The two directional columns
  are conditional on a forward crossing along that ray; the MEKAR-NILAM bearing applied from an off-route start
  does not enforce airway membership.
- "285 deg" is a heading. It is used as a track here without a wind correction.
- The intervals mix description, timing and BTO noise and are not probability intervals for the actual
  speed.
- With an optimistic 29 us SD (ordinary R1200; the log-on burst is R600), M3 gives 445 +/- 76 kt (minimum), 481 +/- 83 kt (285 deg) and 536 +/- 92 kt (N571).
- From M3, normal cruise is admissible, and so is a substantial slow-down. The north-of-MEKAR wording
  needs a higher minimum speed: its median is above the 599.6 kt screen, but with a ratio under 1. The 195 nm wording at 18:22:12 does
  not fit the ring at any screened speed.
- **DSTG.** The 18:25 arc drawn in DSTG Fig 4.3 lies 14-24 km east of the ring computed here (C4, max ratio
  1.49 when BTO noise and an assumed 2.3 nm figure error are combined; against the figure error alone it would
  be about 5.5). C4 is a loose overlay tolerance: the drawing's timing input, calibration and altitude are not
  known, and common BTO noise is not registration error. DSTG pp. 20-21 discuss a possible speed change between 18:02
  and 18:22 using filter predictions, the last radar point, the 18:25 and 18:28 timing and endurance. This
  release does not test that inference and makes no claim about where it comes from.

## Registration of the DSTG figures

- Fig 4.1: affine fit on 8 towns (150 dpi render of DSTG PDF p. 33, page top-left origin). Leave-one-out
  misses 0.35-2.56 nm (pooled 1.21 nm per axis). The track end lies west of every anchor, so the fit is an
  extrapolation: the jackknife SE of the end point is 2.2 nm (north) and 1.1 nm (east), and dropping Sungai
  Petani alone moves it 2.0 nm. The 2.31 nm used combines pooled RMS, mean jackknife variance and 1 px; the terms overlap, so it is a
  composite assumption, not an estimated prediction error.
- Fig 4.3: 2-point similarity fit (150 dpi render of DSTG PDF p. 35), 2.154 px/nm, rotation 2.02 deg. With
  zero residual degrees of freedom its error cannot be estimated; Fig 4.1's 2.31 nm is assumed. The two
  figures share data, so M3c and M3d are not independent checks of M3.
- Arc picks in Fig 4.3: the top pick is corrected to x = 292.5 at y = 122 (release 1: 296).
- Fig 1.1F pixels: 300 dpi render of SIR PDF p. 58, cropped to PDF points (120, 200)-(400, 380); full-page
  pixel = crop pixel + (500, 833). Attach-point SD 4 px. Commands: `code/tools/render.py`, `crop.py`.

## Controls (limited implementation checks)

All four pass, and the code exits non-zero if any fails.

| Control | What it tests | Result |
|---|---|---|
| C1 null | 1,000 synthetic published-style datasets (one outer noise draw per trial), primary S1-S5 decisions; synthetic waypoint descriptions carry known bearings | 0/1,000 with any exceedance (Wilson 95%: 0-0.4%) |
| C2 | 30 km planted at T3 (17:21:13) | 198/200 detected (96-100%) |
| C3 | real pre-17:21 pairs within the screen | 350, 451, 497, 490 kt; pass |
| C4 | DSTG drawn arc vs computed ring (loose overlay tolerance) | max ratio 1.49 (one drawing: one check, not six) |

Limits of C1: the synthetic track has sharp corners and an instant 330 -> 480 kt step, no banked turns;
headings, S8-S10 and the ring are not in it; one seed. It shows the S1-S5 code does not raise exceedances on
clean data. It does not calibrate a false-alarm rate for this analysis, which uses many dependent screens
with assumed error scales.

**Synthetic point experiment (not a power estimate for the real fixes).** The code also displaces one
synthetic fix by 5-50 km (200 trials per cell, uniform random direction) and records how often a leg
touching it exceeds the screen. Its conditions differ from the real record in ways that matter:

- **Known bearings.** In the synthetic records every "X nm before/after a waypoint" description is turned into
  a distance and a bearing from the waypoint (bearing spread set to zero). The real T3 gives only a distance
  (any direction), and the real T1 has a +/-5 deg spread. The displaced point therefore carries directional
  information that the real analysis does not have.
- **Waypoint epochs.** The synthetic track (330 kt to 16:55:53, then a constant 480 kt along straight
  segments with sharp corners) reaches IGARI late: at the T2 time it is 5.4 nm short of IGARI, and at the T3
  time only 0.17 nm past it, while the real descriptions say "over IGARI" and "3.2 nm after".
- **Speed headroom.** Detection depends on the gap between the synthetic 480 kt and the 599.6 kt screen. A
  faster baseline (the real M1 -> M2 leg is 554 kt) would change the counts.

Counts for this experiment (fraction of 200 trials; Wilson intervals in `results.json`):

| Synthetic fix | 5 km | 10 km | 20 km | 30 km | 50 km |
|---|---:|---:|---:|---:|---:|
| A1, M3 | 0 | 0 | 0 | 0 | 0 |
| A2, M1, M2 | 0 | 0 | 0 | 0 | 0.005 |
| A3 | 0 | 0 | 0 | 0 | 0.03 |
| T1 | 0 | 0.16 | 0.49 | 0.65 | 1.00 |
| T2 | 0.01 | 0.54 | 1.00 | 1.00 | 1.00 |
| T3 | 0.01 | 0.30 | 0.65 | 0.99 | 1.00 |

These counts describe this synthetic set-up only. No inference is drawn from them about how detectable an
error in any real fix is. The referee's independent check (R2, section (f)) gives a counterexample: with T3
reported as a distance only, a 30 km T3 jump was detected in about 7% of trials rather than 98%. The general
point that short gaps carry more information than long ones is all that is kept. Release 1's "minimum
detectable error" table remains withdrawn.

## Where the numbers come from

- **Current run:** every statistic, interval, ratio and count in the tables above is in `results/results.json`
  or `results/extras.json` from this release's code, or derived directly from values there.
- **Inputs:** the observed times, heights, speeds and headings are typed in `code/radar_check.py` and
  mirrored in `data/fixes.csv`; figure pixels, registration points and navigation reference coordinates are
  code-only inputs; error laws, the altitude prior, the BTO bias and the
  envelope constants are in the code and `SOURCES.md`.
- **Archived statements:** release-1 values quoted for comparison (for example F1 57.3 nm, F5 6.1, F6 3.02,
  the 4.4 nm Batu Maung shift and the 19 kt M1 -> M2 change) come from the release-1 run, which is archived in
  the working record but not in this release, and cannot be checked from it. The "fixed-time" columns are new
  simulations of the release-1 method, not the archived run.

## What this supports for a route reconstruction

These are admissible reconstruction assumptions, not conclusions established by these data.

- The military heights can be left out of a baseline fit that lacks an observation model for them, with
  robust alternatives tested. The data do not establish that each height is wrong.
- The 195 nm range and "10 nm after MEKAR" should not both be enforced at 18:22:12. Alternative epochs
  (18:15:25) and wordings (north of MEKAR) should stay visible.
- The other positions can be retained as uncertain hypotheses. Passing a weak lower-bound screen is not
  evidence that they are accurate.
- A route would also have to reconcile the 022 deg heading near Pulau Perak with westward travel, and the
  different radar series. No route is fitted here, and the information lost by dropping records is not
  measured.

## POST-HOC observations (exploratory; not in the plan; not covered by the controls)

- **P1.** If the 195 nm point (VAMPI-MEKAR leg) is read as the 18:15:25 reappearance, the speeds are 484 +/- 24 kt
  from M2 and 495 +/- 17 kt on to M3 (reported 516 kt). Boeing and DSTG do not list an 18:15:25 point.
- **P2.** T2 -> T3 is a 3.29 nm chord in 42 s. In still air, a constant-speed circular arc fitting it needs
  a turn of 170, 183 or 193 deg at 57, 61 or 63 deg of bank for 420, 450 or 476 kt. Neither the chord reading nor a circular reversal is established; the drop from T1 -> T2 to
  T2 -> T3 also depends on the shared T2 time.

## Limits

- Published descriptions and figures only; no radar returns or sampled radar position estimates.
- Error scales for "about", "area of", the island references, bearing windows and military sensor error are
  scenarios. Correlated biases (for example one clock offset or one processing delay) are not modelled
  beyond the shared draws.
- Many dependent screens with assumed scales: no familywise or tail probabilities.
- Speeds use a mean-sphere Earth (the referee's WGS84 values differ by at most a few kt); the satellite range
  uses WGS84.
- Not obtained: the FAA TCDS, JCAB TCDS (404), ATSB reports, the individual AFM, SIR appendices other than
  1.6E.
