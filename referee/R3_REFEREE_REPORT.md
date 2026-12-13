# Round 3 referee report on release 2.1

## R2 disposition

| R2 required item | Status | Finding |
|---|---|---|
| 1 FATAL, power claim | Fixed | README explicitly disclaims sensitivity at the real fixes. RESULT gives the observation law, offsets from IGARI, speed headroom and R2 counterexample. RESPONSE R2.1 withdraws transfer to the real data. |
| 2 NON-FATAL, plan comparison | Fixed | The substantive changes are disclosed as a separate scenario, including T2 bias, extra position scatter, control sizes, S9 timing and the limited gate. TIMELINE separates history. One minor error about the original plan remains in (a). |
| 3 NON-FATAL, record | Fixed | Page order, M3 references, scope, uncertain digits, sampling terminology and the stable 2018 reference are corrected. |
| 4 NON-FATAL, ring, overlay and ledger | Fixed | Units, directional conditioning, grid, C4 tolerance and the distinction between current, input and historical numbers are explicit. |
| 5 NON-FATAL, packaging | Fixed | Citation version and title match, review material is declared, exclusions and input guards are present, and the release hashes verify. |

## Executive assessment

Accept the exploratory screen. The strongest finding is the mismatch between several printed heights and the stated assumptions. The position result is weaker. Eight selected median lower bounds clear a generous speed threshold, and no joint route has been established. The 195 NM comparison depends on assigning an ambiguous phrase to the final epoch. A single noisy timing observation leaves a wide range of possible minimum speeds.

The sentence in the review brief about detecting errors “only near IGARI” would be wrong as release copy. It is absent from the operative claim. Even the synthetic table contains detections elsewhere. I find no remaining release-blocking inference and see no reason to require another power study.

## R1 disposition

| R1 required item | Status | Evidence in 2.1 |
|---|---|---|
| 1 FATAL, inference | Fixed | Shared S1 draws, propagated times and heights, H4 statistic dependence and V1 withdrawal replace the frozen six-flag claim. |
| 2 FATAL, sources | Fixed | K2, G labels, the north alternative and the proper airway segment are present. The three series are kept separate and epoch assignment is conditional. |
| 3 FATAL, controls | Fixed | One noisy outer record, no detectable-minimum claim and no estimate of real sensitivity or familywise calibration. |
| 4 FATAL, interpretation | Fixed | Correct scope for DSTG and conditional reconstruction choices. |
| 5 NON-FATAL, maps | Fixed | Revised pixels, imputed heading, extrapolation and shared-data qualifications are documented. |
| 6 NON-FATAL, sources | Fixed | Model limitations, screening assumptions, timing channels and historical credit are distinguished. |
| 7 NON-FATAL, provenance | Fixed for this release | Input checks, exit gates, numerical ledger and identified distribution are adequate. The historical archive is expressly unavailable here. |

## (a) Plan and deviations

I read all manifest files, both previous reports and the response. FREEZE discloses prior inspection of adverse source commentary, figures and printed values. The reported lead from 09:45:32 to 09:50:08 is 276 seconds. There is no external timestamp or original log here. The exploratory label is appropriate. I cannot certify the chronology or compare the archived v1 execution directly.

The table now captures the important differences. For example, the waypoint distance variance before sensor error on a fixed bearing is 0.5²/3 + 0.5² NM² for a positive offset beyond the jitter width. T2 instead folds the uniform term northward. T1's reference ray runs from IGARI back toward nominal A3. C1 the civil fix enters S8 only. S8 discards sampled times, S9 uses a common five-leg reference, and S10 has 4,000 draws per case. These distinctions matter more than the historical freeze label.

One inaccurate planned entry remains. FREEZE S6 specifies successive headings and gives no heading-error law. “Headings with error” implies a commitment the text does not make. The generic timing plan does still differ from nominal-time execution. The table is a substantive comparison, not an exhaustive change log. For example, FREEZE credits EASA for operating speeds while the current envelope section correctly identifies the JCAB basis. RESPONSE R1.1's shorthand about planned errors must be read with the more precise R2.2.

## (b) Sources and extraction

All four supplied SHA256 digests match SOURCES in full. I fetched the missing [Ashton article](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D2D1C4C99E7BFDE35841CFD70081114A/S037346331400068Xa.pdf/div-class-title-the-search-for-mh370-div.pdf) from Cambridge and matched the listed 2ff0f10c… digest too. I checked conversions from the stated coordinates. The equivalence of modern reference points to their 2014 positions and the historical hashes of mutable web pages remain unverified.

I compared the 40 rows with the following sources. SIR and DSTG page numbers refer to one-based PDF pages. Times are UTC. Coordinates inferred from words are modelling choices.

| Rows | Direct comparison |
|---|---|
| A1–A3 | Ashton p. 20 Table 9 gives 16:42:31 (2.8,101.7), 16:55:53 (4.0,102.2) and 17:07:19 (5.3,102.8). Correct example positions. |
| T1–T3 | SIR 48–49 and 51 Fig. 1.1A items 6–9 support 17:19:26 at 8.6 NM to IGARI, passage 17:20:31 and symbol drop 17:21:13 at 3.2 NM after passage. Mode S loss at 17:20:36 is distinct. The instruction time and drop supply no measured bearings. T3's nominal north coordinate is only a convention. |
| M1, M2 | SIR 50 gives 17:52:31 ten NM south of Penang Island, 261°, 525 kt, 44,700 ft and 18:01:59 in the Pulau Perak area, 022°, 492 kt, 4,800 ft. Both match. |
| C1 | SIR 53 and 55 Fig. 1.1C item 8 give P3426 coast 17:52:25, drop 17:52:35 and approximately six NM south of Penang. VPG and the drop epoch as a position time are assumptions. |
| M3, M3n | SIR 52 gives ten NM after MEKAR at 18:22:12. Page 328 (printed 282) gives about ten NM north. Page 55 items 9–10 contain both. Pages 50 and 54 support the interval heading 285° and final 516 kt, 29,500 ft. |
| M3b | SIR 50 gives loss 18:03:09, reappearance 18:15:25 until 18:22:12, then the approximate 195 NM qualifier. Proximity favours the final time grammatically. No separate timestamp pins the range down. The route and time in the row are conditional. |
| M3c, M3d | DSTG 33 and 35 show the white track ends. The isolated final time is given on 32. See the refits below. |
| B01–B04 | SIR 54 Fig. 1.1B, time and ft/kt, 17:21:13 31150/451, 17:24:57 31150/451, 17:37:35 39116/529, 17:37:59 24450/532. Page 50 supports 239° at B04. The 273° assignment to B02 is explicitly imputed. |
| B05–B08 | Same figure, 17:45:00 47500/571, 17:52:31 44700/525, 17:54:52 36700/501, 18:00:59 58200/589. All match, including B06's 261° annotation. |
| B09–B12 | Same figure, 18:01:59 4800/492, 18:03:09 4800/500, 18:15:25 29500/516, 18:22:12 29500/516. Events and headings agree with p. 50. The chart labels knots. The ground-speed interpretation is qualified. |
| K1–K4 | SIR 58 Fig. 1.1F P1778, 17:30:33.14, 17:32:39.00, 17:34:44.79, 17:36:50.32. A wider crop confirms the last zero of K2. |
| K5–K7 | Same plot P1793, 17:38:55.00, 17:41:00.82, 17:43:06.89. At 300 dpi the origin (500,833) works. K3 and K7 allow several pixels of judgement, covered by the alternate readings. |
| G1–G3 | SIR 59 Fig. 1.1G MAS370/A2157, 16:58:43.48, 17:07:08.2x, 17:19:45.48 with 0471, 0467, 0473. G2's last digit is unclear. The five-digit field is separate. |
| G4–G7 | Same figure P1778 17:30:37.02 0476, P1793 17:38:56.90 0501, P1805 17:47:01.62 059x, P1812 17:51:44.38 060x. Last two labels have overlapping strokes. These readings are plausible at the stated precision. No numeric speed is forced for either. |

I interpret the selection rule in the stated radar context. For example, SIR 48 and 51 also contain crew FL350 reports at 17:01:17 and 17:07:56, outside that context. The foreign acquisition statements and unpositioned coast events provide no comparable pair.

**Registration.** At 150 dpi the eight town picks and western tip (229,243.5) are credible. My affine refit gives (6.613045,96.327950). In code order, leave-one-out misses are 0.698, 0.792, 0.346, 1.795, 0.601, 2.394, 2.556 and 2.534 NM. Pooled per-axis RMS is 1.212 NM. Deleting Sungai Petani shifts the end 1.974 NM. The jackknife SEs are 2.202 north and 1.074 east. Taking the square root of pooled mean square plus mean jackknife variance plus (1/1.083)² gives 2.307 NM. Overlap and extrapolation make this an assumed scale.

The two-town similarity gives 2.1541 px/NM, 2.018° and (6.591601,96.319861) at (343,279.5). At row 122, grayscale values for x = 291, 292, 293, 294 are 108, 235, 142, 84. The corrected 292.5 is credible. The other five peaks are near 307, 312, 314, 316 and 340. No independent error estimate follows from two anchors or the shared tracks.

## (c) Independent kinematics

My script `_referee_audit/independent.py` imports no release functions. I used 25,000 draws, seed 37003, WGS84 direct and inverse geodesics, and the executed description laws including the folded T2, full-circle T3, island uncertainty and added military sensor scatter. I reused each sampled position and timestamp for both adjacent legs, with independent uniform time half-widths 1, 2.5 and 5 s for A, T and M. Each speed is 3,600 times geodesic NM divided by sampled seconds.

| Pair | My median ± SD, kt | My central 95%, kt | Release median |
|---|---:|---:|---:|
| A1→A2 | 349 ± 11 | 328–370 | 350 |
| A2→A3 | 449 ± 13 | 424–474 | 451 |
| A3→T1 | 495 ± 9 | 478–511 | 497 |
| T1→T2 | 490 ± 45 | 404–582 | 490 |
| T2→T3 | 282 ± 68 | 153–419 | 282 |
| T3→M1 | 431 ± 7 | 419–444 | 432 |
| M1→M2 | 554 ± 35 | 485–623 | 554 |
| M2→M3 | 488 ± 15 | 458–518 | 488 |

M2 to north, range, Fig. 4.1 and Fig. 4.3 gives 469 ± 15, 322 ± 16, 492 ± 17 and 492 ± 17 kt. Differences are consistent with sampling and the release sphere. The fastest baseline leg has a tail above the screen. M3 is 251.060 NM from Butterworth ARP. Thus even without the route constraint the radial discrepancy is 56.060 NM. On VAMPI–MEKAR the 195 NM crossing is (6.28571,97.23446), 56.156 NM from M3. Moving its epoch to 18:15:25 is a conditional illustration only.

For B01–B12 I drew independent Gaussian errors of 1,000 ft and 15 kt and uniform ±5 s once per blip. Nominal rates in ft/min are 0, 631, −36665, 3285, −373, −3404, 3515, −53400, 0, 2014, 0. Height excesses at B08 and B05 divided by 1,000 give 15.1 and 4.4.

| Descent | Analytic fixed-time ratio | My simulated rate ± SD, ft/min | Rate ratio | Height-excess ratio |
|---|---:|---:|---:|---:|
| H3, 60 s | 27.15 | −53419 ± 3928 | 9.78 | 22.13 |
| H4, 24 s | 6.13 | −36668 ± 7801 | 2.78 | 4.97 |

Fixed-time rate SD is 60000√2/Δt. With uncertain times, the descent residual |Δh| − 250Δt has SD approximately √(2×1000² + 250²×50/3) = 1744 ft. H4's 8666 ft residual thus stands out even though the random denominator inflates rate SD. Fixed-time break-even values should be read exactly as labelled. Peak absolute median acceleration is 1.617 kt/s. No climb or acceleration triggers. My B09 and B10 speed ratios are 2.34 and 2.81.

Wrapped heading changes −34°, 22°, 121°, −97° reproduce S6. The 60° bank comparison gives 3.784°/s at 500 kt. S7's four-sample means 526.75 and 506 with speed error 15/√4 in quadrature reproduce the scores. S8 compares modelled descriptions under independent errors. Its extreme quantile has only about 27 draws above it. For S9 I get 1.240 ± 0.063 with 4 px scatter and fixed times. The absolute scale remains illustrative.

## (d) Aircraft envelope

EASA.IM.A.003 Issue 16 pp. 7 and 10 verifies 43,100 ft pressure altitude, no stated IGW exception, and referral to the AFM for airspeeds. I independently located the indexed [JCAB No. 37 Rev. 15 p. 2](https://asims.cab.mlit.go.jp/fsdb/a_katashikisyoumei.nsf/6b3e09b1290c32b7492574fd0029b17c/85c1cde1123af932492575850030a170/%24FILE/JCAB%20TCDS%20No37_Rev.15_June%203%2C%202026.pdf#page=2) with “VMO/MMO = 330KIAS/.87M” under Model 777-200. This verifies the citation for the listed aircraft. Individual AFM applicability remains unverified.

Equating sea-level CAS impact pressure to local compressible impact pressure in ISA, capping Mach and adding 50 kt gives 561.60 and 599.64 kt on the 100 ft grid, 402.48 and 454.70 kt at 4,800 ft. KIAS as KCAS, unknown radar height datum, margins, wind, rates, acceleration and bank are adequately qualified for screening.

## (e) Log-on ring

[Ashton](https://doi.org/10.1017/S037346331400068X) Eq. 1, Tables 2 and 4, §3.3 and p. 16 support the inputs. The request is R600, with 17,120 − 4,600 = 12,520 µs applied once. [ATSB, Appendix and Fig. 10](https://www.atsb.gov.au/sites/default/files/2022-12/AE-2014-054_MH370-Definition%20of%20Underwater%20Search%20Areas_3Dec2015.pdf#page=24) corroborates channel use. DSTG book pp. 26–27 gives empirical residual SDs of 62 µs for R600, 29 for ordinary R1200 and 43 for corrected anomalous R1200. The transfer depends on calibration. The optimistic run and exclusion of 18:25:34 are appropriate.

Adding 27 s of Table 4 velocity gives ECEF (18136.75076,38071.76841,1149.22630) km. Distance to Perth (−2368.8,4881.1,−3342.0) is 39271.73532 km.

    R = 0.299792458 × (12520 + 495679)/2 − 39271.73532 = 36905.37836 km

I transformed WGS84 points to ECEF and solved the slant residual along geodesics by Newton iteration. I approximated the nearest direction with the local negative gradient, allowing signed roots and taking absolute distance. The 35,000 ft airway crossing is 38.485 NM after MEKAR. Noise of 62 µs gives 9.294 km slant SD or about 15 km locally on the surface. I sampled Gaussian timing noise, uniform 25–40 kft and the starts and timestamps in (c).

| Start | My minimum, kt | My 285°, kt | My MEKAR–NILAM bearing, kt | Release minimum, kt |
|---|---:|---:|---:|---:|
| M3 | 448 ± 155 | 486 ± 167 | 541 ± 186 | 444 ± 153 |
| M3n | 623 ± 157 | 676 ± 170 | 753 ± 190 | 628 ± 158 |
| M3b | 1381 ± 160 | 1492 ± 174 | 1660 ± 194 | 1377 ± 157 |
| M3c | 440 ± 161 | 478 ± 173 | 532 ± 193 | 439 ± 162 |
| M3d | 427 ± 162 | 464 ± 174 | 516 ± 194 | 425 ± 162 |

My central minimum intervals for M3 and M3n are 141–752 and 319–933 kt. Agreement is adequate given 4,000 release draws, different Earth models and directional approximations. The forward columns condition on intersection. The ring gives no actual speed estimate. M3b at the final epoch exceeds the threshold by 4.96 release SDs under the stated geometry.

## (f) Controls and the withdrawn power inference

I traced the outer and inner loops and checked the counts in the clean rerun. C1 publishes one noisy position and time per synthetic fix per trial. It also generates noisy times, heights and speeds around a separate FL350/480 kt blip series. The 400 inner draws use those observations as centres. The union covers primary S1–S5 decisions. Sharp turns, the instantaneous speed step and the blip simplification preclude using this as realistic calibration. Zero in 1,000 gives a Wilson upper bound of 0.383% for this experiment.

For C2 the displacement is applied to one observed centre at a uniform azimuth. Either incident S1 leg can count. Supplying a centre sets the waypoint bearing spread to zero at both stages. I get 276.011 NM along the synthetic polyline to IGARI, with T2 5.427 NM short and T3 0.173 NM beyond. This is materially different from the real information. RESULT spells that out, including 480 kt headroom and R2's separate 6.6% versus 98.2% example. The release itself gets 198/200 for T3 at 30 km, Wilson 96.43–99.73%. At 50 km A2, M1 and M2 each have one detection and A3 has six. No literal “only” claim survives. README, RESULT and RESPONSE all limit transfer appropriately.

C3 reuses the first four S1 comparisons. C4 has correlated offsets 14.06–23.65 km and maximum ratio 1.485 with combined tolerance, versus 23.65/(2.307×1.852) = 5.54 with figure scatter alone. Common timing noise cannot independently validate registration. The loose overlay wording is adequate.

## (g) Interpretation and prior work

The historical credit is fair. The [Independent Group report, p. 6](https://tmfassociates.com/blog/wp-content/uploads/2014/09/MH370-IG-Further-Progress-Report.pdf#page=6) considers radar through 18:22 alongside satellite constraints. Iannello's [2015 analysis](https://www.duncansteel.com/archives/1969) adjusted speed and turns to match endpoints and his [follow-up](https://www.duncansteel.com/archives/1987) examined attribution and coverage. The distinction between individual and group work matters. His [2017 article](https://mh370.radiantphysics.com/2017/02/21/possible-paths-of-mh370-in-the-malacca-strait/) tests N571 offsets against multiple observations. The [2018 discussion](https://mh370.radiantphysics.com/2018/07/30/mh370-safety-report-raises-many-questions/) already contrasts the reappearance sequence with Boeing. The primary sources are preferable for the precise epochs.

Boeing Appendix 1.6E pp. 1–2 gives two sources, doubts about speeds and heights, regular data ending 18:01:19, a 20 min 53 s gap and use of arcs starting at 18:28:06. DSTG book pp. 19–22 describes 10 s estimates to 18:01:49, 0.5 NM assumed measurement SD, qualitative treatment of the isolated endpoint, and reasoning from predictions, timing and endurance about a possible earlier speed change. The SIR gives a different sequence. The authors leave these accounts distinct and do not claim discovery or adjudicate a slowdown. That is appropriate.

## (h) Numerical reconciliation

I compared README and RESULT with both full JSONs, rounding from the stored values. I found no substantive discrepancy in current-run results.

| Block | Check |
|---|---|
| README and short answer | The eight-pair statement, fastest median and SD, height and rate ratios, conditional separation, log-on minima and M3 interval agree. The status and version statements refer to the package. |
| Envelope, S1 and C3 | All printed limits, eight time intervals, medians, SDs, percentile bounds, ratios, four variant speeds and four C3 medians agree. M3d's 492.503 rounds to 493. |
| H1–H4 and V1 | Values, fixed and propagated ratios, H4 interval, residual ratios and break-even figures agree. V1 goes from 3.01975 to 2.83760. Fixed-height break-even is (500−454.70486)/3 = 15.098 kt. The extra allowance is 0.295 kt. |
| S6–S9 | All rates, means, scores, five separations, null quantiles, allowance and plot ratios agree. The range SD of 18.63 NM is in extras. About 4 NM follows from (619−500)×124.68/3600. |
| S10, registration and C4 | All 15 median/SD pairs, printed bounds, crossing, missing-forward percentages, 29 µs results, scales, rotation, jackknife, offsets and ratios agree. M3's 0.08% is 3/4000 rounded. |
| Controls and post-hoc | All 45 fractions agree with decimal half-up rounding, including 0.005 displayed as 0.01 for T2 and T3 at 5 km. Counts and Wilson ranges agree. Both P1 pairs and all P2 angles and banks agree. The circular formula uses chord/path = sin(θ/2)/(θ/2) with the sampled 3.286 NM chord. |

Literal presence of every number in JSON is false. Some are arithmetic as above. Pixel picks for DSTG, town and route anchors, bias, altitude prior and timing laws require code or sources. The CSV mirrors selected observations and derived positions, not all reference inputs. R2's timing sensitivity and counterexample are external to this run. I cannot verify archived v1 claims such as 57.3 NM from these outputs. The history is explicitly separated. The main JSON uses analysis version 2 while the citation gives release 2.1.0.

## (i) Reproduction and hygiene

All 23 manifest entries verified with SHA256. In `_referee_audit/copy/` I copied only code and data, selected the supplied Python 3.14.9 with NumPy 2.5.5 and ran `nice -n 15 bash code/run_all.sh`. Exit 0, 40 rows accepted, four gates true, recursive diff empty for both JSONs. The sandbox denied setpriority despite the nice invocation. I ran scripts serially with numerical thread limits. Separate source renders, independent code and logs are under `_referee_audit/`. The rerun itself starts from typed data.

The checker covers the declared IDs, numeric and label fields and repeated values. It excludes provenance prose and usage annotations. Failure of a control gates completion, though the main JSON can still exist with failed status. The manifest builder excludes PDFs and audit directories. Distribution should use the verified list plus its checksum file. This new review and the working PDFs are outside that list.

I found no private absolute paths, credentials or incidental personal details in the listed files. The interpreter example is a placeholder. Public author name, ORCID and repository are intentional. The release is identifiable. Original material is marked CC BY 4.0 with third-party exclusions. DSTG chapter 4 states CC BY-NC 4.0. No source PDFs or reproduced figures are listed. This is a packaging review, without legal clearance.

## Required fixes

No FATAL item remains. The following are NON-FATAL copy edits suitable for production without further analysis or review.

1. **NON-FATAL** — In RESULT's planned S6 cell, use “turn rate from consecutive text headings, no heading-error law specified.”
2. **NON-FATAL** — In “Where the numbers come from”, allow for values derived from JSON and distinguish CSV observations from code-only registration and navigation inputs. In RESPONSE R1.3, use “primary S1–S5 decisions” to match the precise scope already given elsewhere.

VERDICT: ACCEPT
