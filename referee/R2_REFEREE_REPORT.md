# Round 2 independent referee report

## Executive assessment

**Revise.** The endpoint, height and satellite calculations support a useful exploratory sensitivity study. The clean rerun reproduces both outputs byte for byte. My independent WGS84 calculation gives 554 ± 36 kt for the fastest baseline leg and approximately 447 ± 155 versus 625 ± 156 kt for the two main log-on minima. The height findings survive on their stated assumptions. A roughly 56 NM discrepancy exists if the descriptions share the last epoch. Nothing here determines that epoch for the 195 NM phrase.

One release-blocking overstatement remains. The experiment behind the headline about detecting errors near IGARI supplies directional information absent in the actual analysis and puts synthetic passage through IGARI at a materially different time. The reported counts are genuine for that experiment. They cannot be advertised as the sensitivity of the published-description screen. Section (f) gives a counterexample and a narrow remedy. No new trajectory reconstruction is required.

I read the release documents, R1 and response, complete CSV, code including helpers, both JSONs and manifest. Independent calculations are in `_referee_audit/check.py` and `power.py`, with logs alongside. They import no author analysis functions. I distinguish reproduction of the authors' experiment from independent checks of its interpretation.

## R1 disposition

Severity in this table is R1's. Current requirements are at the end.

| R1 item | Status | Basis |
|---|---|---|
| 1 FATAL, inference and propagation | Partly fixed | Exploratory framing, shared S1 draws and principal height/time sensitivities are sound. The comparison table misstates the actual error law and misses deviations in (a). |
| 2 FATAL, source record | Partly fixed | The conditional comparison, route and north variant are sound. Accounts are distinguished without resolving them. Residual source and selection issues are in (b). |
| 3 FATAL, control validity | Partly fixed | Outer draws, scoped checks and empirical counts are present. The headline still generalises across observation models, as tested in (f). |
| 4 FATAL, interpretation | Fixed | DSTG reasoning and reconstruction choices are now appropriately qualified. |
| 5 NON-FATAL, maps | Fixed | Corrected arc, rotation, extrapolation diagnostic, dependence warning, crop origin and imputation are adequate for a scenario. |
| 6 NON-FATAL, sources | Fixed | Primary operating-limit evidence, assumption labels, channel caveat and prior-work credit support this scope. |
| 7 NON-FATAL, provenance | Partly fixed | Current results reproduce and exits are gated. CSV coverage, historical traceability and release metadata remain incomplete. |

## (a) Plan and disclosure

The exploratory designation is credible. The chronology is self-report, with a claimed 276 seconds between plan and first attempt, prior inspection of figures and adverse source commentary, no independent timestamp and no archived v1 run here. I see no basis for alleging misconduct. README's “every place” and TIMELINE's “two things” and “All version-2 changes” are untenable. TIMELINE's “current” 10:02:48 output predates R1. Label the original section historical. The unchanged plan itself never uses “confirmatory” and its hypothesis and flag language should be identified as superseded. The table captures the major scope changes but needs these corrections.

* In `fix_samples`, along-route draws get uniform distance jitter **plus independent Gaussian jitter on both axes**. With a fixed direction this makes longitudinal SD 0.577 NM instead of 0.289 before sensor noise. T2 uses |U(−0.5,0.5)| due north, moving its mean 0.25 NM north of IGARI. This artificial asymmetry also affects T1→T2. The plan did not specify this model for “over”. T1 adds ±5° around the reciprocal route toward nominal A3, T3 uses ±180°. State all of these choices. R1 also describes 0.25 NM scatter at T2, inconsistent with the historical table's “exact”. Civil C1 distance uses 1.5 NM Gaussian SD.
* S1 has no 150 kt check or systematic minimum-turn follow-up. The 480 kt diagnostic marks A1→A2, T3→M1 and M2→M3b. P2 concerns a different pair. S4 clamps height to [0,43100] ft and lacks the promised operational comparisons for individual blips. S6 uses nominal times and a direct limit. S7 uses unweighted means. S8 uses a fixed four-second travel allowance despite sampling noisy timestamps, discards those times, and treats description errors independently even for related accounts. Its threshold is a simulated quantile, distinct from the README's ratio rule.
* S9 uses the mean of five other legs for the gap and that same reference for every other segment, including itself for those five. This differs from neighbours. It fixes times despite the general civil ±5 s entry. S10 samples start time and uses 4,000 draws per case instead of 20,000. “N571” means the initial MEKAR–NILAM bearing from each start, including off-route starts. The added jackknife variance and assumed transfer to Fig. 4.3 also depart from plan.
* Controls use 400 inner draws. C2 falls from 1,000 planned trials to 200. The synthetic direction model changes too, as detailed in (f). The software exit check gates successful completion. It writes the main JSON even on failure. It cannot establish the order in which anyone first inspected results.

## (b) Extraction and figure checks

All four supplied PDF SHA256 values agree with SOURCES. Ashton was absent. I downloaded the [Cambridge PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D2D1C4C99E7BFDE35841CFD70081114A/S037346331400068Xa.pdf/div-class-title-the-search-for-mh370-div.pdf) and matched the full listed digest beginning 2ff0f10c. I checked coordinate conversions against SOURCES. [CAAM RNAV routes](https://aip.caam.gov.my/aip/eAIP/2026-05-14-AIRAC/html/eAIP/WM-ENR-3.3-en-MS.html) support the MEKAR–NILAM coordinates to whole seconds. I cannot authenticate the 2014 equivalence of all positions or the hashes of mutable pages from the supplied files. Times below are UTC. Pages are one-based PDF pages unless otherwise specified.

| CSV rows | Independent comparison |
|---|---|
| A1–A3 | Ashton article p. 20 Table 9 gives 16:42:31 (2.8,101.7), 16:55:53 (4.0,102.2), 17:07:19 (5.3,102.8). Correct example reconstructions. Use Table 9 for A1 even though the p. 16 communications table has 16:42:32. |
| T1–T3 | SIR 51 Fig. 1.1A items 6–9 and 48–49 support 17:19:26 at 8.6 NM to IGARI, passage 17:20:31 and position-symbol drop 17:21:13 at 3.2 NM after passage. Mode S symbol drop 17:20:36 is separate. For T1 use RESULT's cautious “not shown to be” in the CSV too. Neither radial interpretation nor a due-north T3 is measured. |
| M1, C1, M2 | SIR 50 confirms 17:52:31 ten NM south of Penang Island, 261°, 525 kt, 44,700 ft and 18:01:59 Pulau Perak area, 022°, 492 kt, 4,800 ft. SIR 53 and 55 Fig. 1.1C confirm P3426 coast 17:52:25 and drop 17:52:35 with approximately six NM south. Batu Maung, VPG and island centres are proxies. |
| M3, M3n, M3b | SIR 52 supports 18:22:12 ten NM after MEKAR. Add 50 and 54 for M3's 285° interval heading and 516 kt/29,500 ft. SIR 328 (printed 282) supports north and 55 items 9–10 give both. Page 50 contains the loss at 18:03:09, return at 18:15:25 and tracking until 18:22:12 with the approximate 195 NM qualifier. It is **before** the Fig. 1.1A page (51), contrary to both M3b and RESULT. It follows a textual reference to the figure. Time assignment and airway constraint are interpretive. |
| M3c, M3d | DSTG 33, 35 (book 20, 22) white track ends, with time from chapter 4, especially book p. 19. See registration below. |
| B01–B04 | SIR 54 Fig. 1.1B, time and ft/kt, 17:21:13 31150/451, 17:24:57 31150/451, 17:37:35 39116/529, 17:37:59 24450/532. Match. Page 50 gives 239° at B04 and 273° without an exact time, correctly marked imputed at B02. |
| B05–B08 | Same chart, 17:45:00 47500/571, 17:52:31 44700/525, 17:54:52 36700/501, 18:00:59 58200/589. Match including B06 heading in chart annotation. |
| B09–B12 | Same chart, 18:01:59 4800/492, 18:03:09 4800/500, 18:15:25 29500/516, 18:22:12 29500/516. Match with p. 50 event and heading qualifications. Chart says speed in knots. Ground speed throughout is an inference. |
| K1–K4 | SIR 58 Fig. 1.1F P1778, 17:30:33.14, 17:32:39.00, 17:34:44.79, 17:36:50.32. |
| K5–K7 | Same figure P1793, 17:38:55.00, 17:41:00.82, 17:43:06.89. Times match. The 300 dpi crop origin works. Leaders and stroke widths allow several pixels of judgement, especially K3 and K7. The alternative picks are worth retaining. |
| G1–G3 | SIR 59 Fig. 1.1G MAS370/A2157. I read 16:58:43.48, 17:07:08.2x and 17:19:45.48 with 0471, 0467 and 0473. The middle trailing glyph looks like 6 to me at high zoom, possibly 8. I cannot certify .28 over .26. The labels also show a separate five-digit field. |
| G4–G5 | Same page P1778 17:30:37.02 0476 and P1793 17:38:56.90 0501 agree. Do not substitute these for the Fig. 1.1F labels. |
| G6–G7 | Same page P1805 17:47:01.62 and P1812 17:51:44.38 are plausible. I can support approximately 059x and 060x. Lines obscure final digits. Keep alternatives as alternatives, since 594 and 607 alone in numeric columns imply more certainty than the image warrants. |

The K2 crop clips the last digit at the right. I confirmed .00 with a wider crop. The G figure also has a P1726-like label near the bottom with a time resembling 17:28:41.20 and field 0132, and an earlier A2157 label near 16:41. Attribution of the former to this flight is unclear and the latter precedes the window. Explain the selection, including exclusion of track appearance/coast/drop events in Fig. 1.1C without distances. “Every record” should mean every selected input. Do not assume every visible label tracks MH370. The other foreign acquisition statements do not give comparable point coordinates.

**Map audit.** I inspected 150 dpi renders and independently refit the eight Fig. 4.1 town pairs. The picks and (229,243.5) endpoint are plausible. I obtain (6.613045,96.327950), LOO misses 0.698, 0.792, 0.346, 1.795, 0.601, 2.394, 2.556 and 2.534 NM in code order, pooled axis RMS 1.212. Removing Sungai Petani moves the extrapolated end 1.974 NM. The delete-one SEs are 2.202 and 1.074 NM. Combining mean squared SE, squared pooled RMS and (1/1.083)² gives 2.307 NM after taking the square root. **2.31 is a composite assumption**, not the jackknife alone. These terms can overlap and do not estimate an independent isotropic prediction error.

Fig. 4.3's two-point transform gives 2.1541 px/NM, 2.018° and (6.591601,96.319861) for the white end at (343,279.5). No residual degrees of freedom exist. At y=122 the white stroke peaks at column 292 with support at 293, consistent with x=292.5. Other bright centres are near 307, 312, 314, 316 and 340. The borrowed uncertainty and shared underlying data preclude independent validation.

## (c) Independent geometry and kinematics

I used 30,000 draws, seed 221, direct and inverse WGS84 geodesics and one position/time draw per fix per replication. I replicated the **implemented** along-route, angular, sensor and island assumptions, using local geodesic displacements for noise. Uniform time half-widths were 1, 2.5 and 5 s for A, T and M. For each leg I divided distance in NM times 3,600 by sampled elapsed seconds.

| Leg | Independent median ± SD, kt | Central 95% | Release median |
|---|---:|---:|---:|
| A1→A2 | 349 ± 11 | 328–370 | 350 |
| A2→A3 | 449 ± 13 | 424–474 | 451 |
| A3→T1 | 494 ± 9 | 478–511 | 497 |
| T1→T2 | 490 ± 45 | 402–581 | 490 |
| T2→T3 | 282 ± 68 | 150–419 | 282 |
| T3→M1 | 431 ± 6 | 419–444 | 432 |
| M1→M2 | 554 ± 36 | 485–624 | 554 |
| M2→M3 | 488 ± 15 | 458–518 | 488 |

M2 to north, range, Fig. 4.1 and Fig. 4.3 gives 469 ± 15, 322 ± 16, 492 ± 17 and 492 ± 17 kt. Differences fit Earth-model and sampling precision. WGS84 M3 is 251.06 NM from Butterworth ARP. Even without choosing an airway the radial difference is 56.06 NM. The VAMPI→MEKAR 195 NM crossing is (6.28571,97.23446), 56.16 NM from M3. P1 is a credible conditional arithmetic exercise. S8 compares alternative encodings of words. The 99.865th percentile has only about 27 draws above it. Treat its decimals cautiously.

**Blips.** I sampled independent errors of 1,000 ft, 15 kt and uniform ±5 s once per blip, differenced adjacent columns, then compared 60Δh/Δt to the directional rate limit. Nominal rates in ft/min round to 0, 631, −36665, 3285, −373, −3404, 3515, −53400, 0, 2014, 0. The ceiling excesses are 15100/1000 and 4400/1000. Fixed-time descent SD is 60000√2/Δt.

| Interval | Fixed analytic ratio | Simulated median ± SD ft/min | Rate ratio | Height excess ratio |
|---|---:|---:|---:|---:|
| 60 s H3 | 27.15 | −53314 ± 3958 | 9.68 | 21.96 |
| 24 s H4 | 6.13 | −36647 ± 7735 | 2.80 | 5.00 |

For descents the alternative residual |Δh|−250Δt has SD approximately √(2×1000² + 250²×50/3) = 1744 ft. H4's 8666 ft excess explains the difference. The break-even values refer to fixed times only. My maximum absolute median acceleration was 1.615 kt/s, SD 0.372. No climb or acceleration triggers. At 4,800 ft I find B09 and B10 propagated speed ratios 2.33 and 2.83. V1's change in classification is credible.

**Other tests.** Wrapped heading differences −34°, 22°, 121°, −97° reproduce S6. At 500 kt, g tan(60°)/V gives 3.784°/s. P2 uses sin(θ/2)/(θ/2) for chord/path. S7 means 526.75 and 506 and quadrature with 15/√4 reproduce +0.75 and −1.06. A path-speed mean may exceed a chord speed even with perfect observations. S9 with 4 px perturbations gives 1.240 ± 0.063. Adding independent ±5 s gives 1.239 ± 0.080. This illustrates the consequence of the undocumented exact-time choice.
## (d) Aircraft assumptions

EASA.IM.A.003 Issue 16 pp. 7, 10 confirms 43,100 ft pressure altitude for the -200 with no stated IGW exception and sends the reader to the AFM for speeds. I independently found the exact [JCAB No. 37 Rev. 15 p. 2](https://asims.cab.mlit.go.jp/fsdb/a_katashikisyoumei.nsf/6b3e09b1290c32b7492574fd0029b17c/85c1cde1123af932492575850030a170/%24FILE/JCAB%20TCDS%20No37_Rev.15_June%203%2C%202026.pdf#page=2) indexed by the web search engine with the 777-200 entry “VMO/MMO = 330KIAS/.87M”. That corroborates the citation at model level even if a direct download fails. Individual AFM applicability remains unverified. Using indicated as calibrated speed and comparing unknown radar heights to pressure altitude are acknowledged approximations.

Equating sea-level impact pressure for CAS with local compressible impact pressure, capping Mach and adding 50 kt reproduces the operational and generous grids (561.6 and 599.6 kt) and 4,800 ft values (402.5 and 454.7). The 100 ft grid is adequate for a screen. The current documents label the margins, atmosphere, wind, climb/descent, acceleration and bank as assumptions. The source basis is adequate for that use. A model-level operational limitation alone cannot establish physical impossibility.

## (e) Independent timing geometry

[Ashton](https://doi.org/10.1017/S037346331400068X) eq. 1, Tables 2 and 4, §3.3 and p. 16, together with [ATSB Fig. 10](https://www.atsb.gov.au/sites/default/files/2022-12/AE-2014-054_MH370-Definition%20of%20Underwater%20Search%20Areas_3Dec2015.pdf#page=24), support 17,120 − 4,600 = 12,520 µs once for the R600 log-on request. DSTG book pp. 26–27 derives channel statistics from previous flights, with SDs 62 µs for R600, 29 for ordinary R1200 and 43 for anomaly-corrected R1200. Ashton excludes 18:25:34. The 29 µs run is correctly labelled optimistic. In SOURCES clarify that Ashton p. 16 and ATSB Fig. 10 establish the channel and corrected value, while DSTG supplies the 62 µs SD. Calibration transfer remains conditional.

Propagating the Table 4 state by 27 seconds gives satellite ECEF (18136.75076, 38071.76841, 1149.22630) km. Perth (−2368.8, 4881.1, −3342.0) is 39271.7353 km away. Hence

    R = 0.299792458 × (12520 + 495679)/2 − 39271.7353 = 36905.3784 km.

I transformed locations to WGS84 ECEF, solved for zero slant residual along geodesics by Newton iteration, and approximated the nearest crossing by the local negative range gradient, taking absolute distance for starts inside. I sampled altitude uniformly from 25–40 kft, Gaussian 62 µs noise and the start positions and times in (c). The 35 kft N571 crossing is 38.485 NM beyond MEKAR. Slant SD 9.2936 km translates locally to about 15 km on the surface. The wider 15–19 km description needs a specified geometry for its upper end.

| Start | My minimum kt | My 285° kt | My parallel direction kt | Released minimum kt |
|---|---:|---:|---:|---:|
| M3 | 447 ± 155 | 485 ± 168 | 540 ± 187 | 444 ± 153 |
| M3n | 625 ± 156 | 678 ± 170 | 755 ± 189 | 628 ± 158 |
| M3b | 1385 ± 159 | 1496 ± 172 | 1664 ± 192 | 1377 ± 157 |
| M3c | 438 ± 162 | 476 ± 174 | 529 ± 194 | 439 ± 162 |
| M3d | 426 ± 161 | 463 ± 173 | 515 ± 193 | 425 ± 162 |

My M3 and M3n central ranges are 142–753 and 321–931 kt. My M3 inside fraction is 0.19% versus 0.075% in 4,000 release draws. These rare-event fractions have appreciable simulation noise. Agreement is sufficient for the inference. The authors search a 5° grid to 400 km on a sphere with WGS84 slant ranges. Their minimum is approximate and the directional statistics condition on a local forward crossing. Rename “Minimum distance, kt” to “Minimum average speed, kt”. Do not read the resulting distribution as a speed estimate or the parallel ray as enforcing airway membership. M3b's minimum excess is about 4.96 SD under that time assignment. The observation does not resolve a slowdown.

## (f) Controls and detection

**Implementation.** One outer noisy record per trial is real. Inner draws are centred on that record and shared by legs. Synthetic blip heights, speeds and times also have outer and inner errors. C1 counts a union of primary S1–S5 decisions, excluding alternative height residuals and S1 variants. It gets 0/1000 with Wilson upper 0.383%. C2 displaces an observed centre in uniform random azimuth and counts any flagged adjacent leg. 198/200 gives 96.43–99.73% and clears the coded gate. These counts and the 45 cell tally are internally correct. C3 is a regression check. C4 is one drawing with offsets 14.06–23.65 km. The combined SD gives max 1.485. If the drawing and computed ring use the same observation, common BTO noise cannot be independent registration error. With only 2.307 NM figure error the maximum divided by that term would be 5.54. The figure's exact timing input, calibration and altitude are unresolved. Describe C4 as a loose overlay tolerance.

**Scope problem.** In `fix_samples`, passing `centre` converts every along-waypoint observation into a distance and bearing from the waypoint and sets `dbrg=0`. Both `publish_synthetic` and `analyse_synthetic` do this. A displaced T3 is effectively reported as a point with known bearing. The real T3 supplies a distance and samples all azimuths. T1 loses its bearing spread too. The synthetic track has travelled 270.58 NM by T2 against 276.01 NM to IGARI. T2 is 5.43 NM short when the real description says over IGARI. T3 is only 0.17 NM past it. Thus the difference matters even for a radial test. C1 also has independent constant 480 kt blips, including around turns. “Full S1–S5” obscures these changes. “All fixes” means the nine baseline chain members only.

I checked sensitivity with an independent local-plane simulation in `power.py`. I used the synthetic along-track distances above, a straight approximation across the last 0.17 NM, the same two noise levels, random jumps, 1,600 outer records and 400 inner samples per record. I tested the 42 s leg alone. For the same outer records I changed only whether inner T3 retains the observed azimuth or reports only radius, leaving T2 as the synthetic noisy position.

| Jump km | Known bearing | Full-circle T3 |
|---:|---:|---:|
| 0 | 0 | 0 |
| 10 | 0.279 | 0 |
| 20 | 0.637 | 0 |
| 30 | 0.982 | 0.066 |
| 50 | 1 | 1 |

This is a sensitivity counterexample, not a replacement estimate of actual power. With T2 off the waypoint, the unknown direction spreads the possible T2→T3 lengths. A separate local 568 s experiment with 4,000 outer records, random 50 km jumps, near-westward displacement, Penang polar and island errors and approximate sensor SDs 0.25/0.35 NM gave 0.8% detection at 480 kt and 15.6% at 554 kt. This demonstrates dependence on headroom. Even in the authors' table non-IGARI detections occur (A3 6/200, M1 and M2 each 1/200 at 50 km). The 97% miss statement is a sample description only. A3's Wilson upper detection limit is 6.39%. The broad result that short gaps can be much more informative is defensible.
## (g) Interpretation and historical credit

PRIOR_ART is fair to the principal predecessors at the level claimed. The [Independent Group report of 26 September 2014](https://tmfassociates.com/blog/wp-content/uploads/2014/09/MH370-IG-Further-Progress-Report.pdf#page=6) addresses public radar through 18:22 in a satellite search context. [Iannello's first 2015 analysis](https://www.duncansteel.com/archives/1969) goes beyond an endpoint bound to cruise consistency and possible timing shifts. His [follow-up](https://www.duncansteel.com/archives/1987) discusses radar attribution and coverage. Individual authorship is correctly distinguished. The [2017 analysis](https://mh370.radiantphysics.com/2017/02/21/possible-paths-of-mh370-in-the-malacca-strait/) explicitly tests N571 offsets with multiple timing and frequency observations. Replace the changing author index with the [30 July 2018 article](https://mh370.radiantphysics.com/2018/07/30/mh370-safety-report-raises-many-questions/). Its qualitative overlap is substantial. Use primary documents for the exact minutes.

Appendix 1.6E pp. 1–2 gives two sources, unreliable speed/height, 18:01:19, a 20 min 53 s gap and 18:22:12, then uses arcs from 18:28:06. DSTG book pp. 19–22 gives 10 s positions to 18:01:49, an isolated final position, 0.5 NM assumed measurement SD, qualitative use of that point, and several reasons for considering a speed change between 18:02 and 18:22. Calling the supplied estimates “raw track” could suggest unprocessed radar returns. Say sampled position estimates. The SIR sequence differs. Distinguishing these accounts without pooling them suffices for a screen. Their reconciliation would require evidence beyond the bundle.

The recommendations on retaining hypotheses are appropriately cautious. S1 cannot establish a viable joint trajectory or validate any individual position. Keep “median” and “selected” in the README, since M1→M2 has an upper endpoint above the screen. Avoid absolute language about detectability and M3b feasibility. The evidence is conditional on the sampled geometry, measurement scales, time and reference location.

## (h) Numerical ledger

I read both JSONs and compared the reported output numbers using direct rounding, allowing half-up rounding for two-decimal trial proportions. The following separates current run statistics from claims requiring other evidence.

| Block | Reconciliation |
|---|---|
| README and short answer | Quoted baseline and north speeds, height ratios, 56 NM, fastest leg, control outcomes and 95% M3 interval agree. Naming and source dates are metadata. |
| Envelope, S1, C3 | All printed limits, eight intervals, medians, SDs, interval endpoints, ratios, four variants and four C3 medians agree. C3 literally reuses S1. |
| H1–H4, V1 | All printed simulated values, including the negative interval endpoints, ratios and fixed-time thresholds agree. Fixed V1 ratio 3.01975, propagated 2.83760. The exact fixed-height break-even speed SD 15.098 kt and additional allowance 0.295 kt follow from (500−454.70486)/3 and 500−454.70486−45. Nominal rates and −1.62 kt/s are consistent. |
| S6–S9 | All displayed rates, means, scores, five separations and null quantiles, travel allowance, baseline and alternate pixel results agree. 18.63 NM is from extras. About 4 NM follows from (619−500)×124.68/3600, conditional on scale. |
| Ring and maps | All 15 median/SD pairs, printed percentiles, missing-forward percentages, crossing, slant range, 29 µs run, offsets, maximum C4 ratio, scale, rotation, LOO and jackknife summaries agree. 0.075% is three draws. Pixel coordinates and some noise inputs require code. |
| Controls, P1 and P2 | All 45 cells agree including grouped rows. Counts and Wilson intervals agree. Both P1 speeds, P2 chord and all three turn/bank pairs match extras. 3.29 NM is a sampled median, distinct from the nominal 3.2 NM. |

I found no substantive transcription error in the current numerical tables. Literal “every number from JSON” fails for historical inputs and outputs (including v1 57.3, changes of 4.4 NM and about 19 kt), source metadata, timing and description laws, altitude prior, bias, pixel picks and some derived quantities. The fixed-time arrays are new simulations of the earlier method. They do not authenticate the archived run. Provide a small parameter and derivation ledger and separate history from current results. The release supplies no v1 archive for an independent comparison.

## (i) Release hygiene and reproduction

All 23 entries verify with `shasum -a 256 -c MANIFEST.sha256`. I copied code and data to `_referee_audit/copy/` with no results, selected the supplied Python 3.14.9 with NumPy 2.5.5 and ran `nice -n 15 bash code/run_all.sh` there. Exit 0, four gates true, recursive diff empty for both JSON files. I used serial runs with numerical thread limits. The sandbox denied setpriority despite the requested nice invocation, so reduced priority could not be guaranteed. PDF extraction is separate from this successful rerun.

I saw no private machine paths, credentials or incidental private contact data in the manifest files. The interpreter example is a placeholder. LICENSE and CITATION intentionally identify the author, including public ORCID in CITATION. The release is identifiable. CITATION gives version 1.0.0 and an older title. Align them with v2. Original material is marked CC BY 4.0 with third-party exclusions. DSTG chapter 4 explicitly states CC BY-NC 4.0. The manifest redistributes no source figures or PDFs. This is a content check, not a rights clearance.

Distribute only the intended file list plus manifest. The tree includes PDFs and audit files and `make_manifest.py` would include nonhidden ones if rerun here. RESPONSE item 7's claim about review material conflicts with both included R1 files. `check_inputs.py` checks important numerical fields and ID sets, but dictionary construction silently collapses duplicate IDs. For example M3's heading, speed and altitude could change in the CSV without failure because the check reads those fields from B12 only. P1 and C2 also depend on hard-coded ordering or IDs. Reject duplicates and verify repeated fields or narrow the equality promise. Preserve uncertainty in G fields. If a blinded copy is required, remove identifying metadata and regenerate checksums in a clean staging directory.

## Required fixes for this release

1. **FATAL** — Correct the advertised power claim in README, RESULT and RESPONSE. Either confine it explicitly to the synthetic point experiment, describe its known bearings, displaced waypoint epochs and speed assumptions and withdraw the inference about actual fix-specific detectability, or simulate publication and reanalysis of the same information available for the real fixes. For the latter, define what planting means for a range-only description, align the waypoint epochs and vary baseline speed. Report counts and intervals. The present headline would mislead readers about a central claimed result.
2. **NON-FATAL** — Complete the plan comparison in (a), especially the isotropic extra noise, T2 north bias, fixed S9 times, control sizes and direction law. Show a centred T2 and transverse-only sensitivity or clearly identify the executed model as a separate scenario. Correct the historical timeline labels.
3. **NON-FATAL** — Repair the page order, M3 citations, selection criteria and ambiguous label handling in (b). Preserve the conditional interpretation of the range. Use the stable 2018 reference in (g).
4. **NON-FATAL** — Label S10 units, numerical approximation, conditional forward rays and C4 tolerance precisely. Distinguish inputs, derived summaries and archived statements in (h).
5. **NON-FATAL** — Align release metadata, review-file disclosure, staging exclusions and input-check promises with (i). Refresh the manifest after revision.

VERDICT: REVISE
