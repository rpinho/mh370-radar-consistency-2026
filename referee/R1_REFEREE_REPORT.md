# Referee report | MH370 radar consistency

## Executive assessment

**Major revision.** The computations are reproducible. Independent WGS84 calculations support three narrow conclusions. None of the eight selected endpoint pairs requires an excessive minimum average ground speed under the chosen screen. Several printed military heights or changes are exceptionally difficult to interpret as aircraft motion. A single corrected 18:25:27 timing measurement permits normal cruise from the chosen MEKAR endpoint and has little power to distinguish a slow-down.

The advertised frozen six-flag result does not survive audit. Propagating the specified time or altitude errors can remove F5 and F6. F1 describes a real range discrepancy **if** the two phrases refer to one instant. The source puts them in separate paragraphs and also supplies a neglected third description. A position used in F1 is on the wrong airway leg. The controls cannot establish a false-alarm rate for this analysis. The paper could make a useful reproducible sensitivity study. It presently overstates both physical impossibility and what can be retained in a reconstruction.

I read the release documents, CSV, all source and helper files and both complete JSONs. My calculations in `_referee_audit/check.py`, `maps.py`, `extra.py` and `old.py` use no author analysis functions. The separate rerun is described in (i). Page numbers below are one-based PDF pages unless stated otherwise. All event times are UTC.

## (a) Timing, foreknowledge and deviations

TIMELINE places the freeze at 09:45:32, code creation at 09:49:44 and the first attempted computation at 09:50:08, a 276 s lead. This is plausible self-report. The supplied FREEZE, main program and JSON all have birth and modification times 10:13:01. The original logs, immutable timestamp and earlier versions are absent. I cannot authenticate the order or establish that controls passed before any inspection. There is no basis here for alleging fabrication.

The author already knew the adverse SIR judgement, printed heights, times, speed changes and approximate map geometry. The largest exceedances can be identified mentally. Selecting statistics, errors and thresholds after this review substantially weakens confirmatory inference, even if the chronology is exact. A written plan still helps identify analytical changes. Call it a disclosed internal plan for exploratory work. Keep P1 and P2 exploratory.

The 4.4 NM Batu Maung change moves M1→M2 by about 19 kt. Updated town anchors move both endpoints about 0.7 NM. Moving civil C1 out of S1 avoids dividing by a noisy near-zero time, but changes the pair set and should appear in RESULT too. With the original C1 in the chain the M1→M2 comparison itself changes. The earlier full output is unavailable to verify all claims of unchanged decisions. Substituting towns for waypoints and targeting the shortest gap in control C2 were already in FREEZE.

Additional departures in `radar_check.py` are material.

* `s_time` gives civil PSR ±10 s instead of ±5. `kb_test` uses exact times. `blip_tests` fixes times for rates and heights for speed limits. `heading_tests` uses no errors and a direct limit. S10 uses one median fix time, close to the planned fixed 195 s.
* T1/T3 use ±0.05 NM and 0.1 NM isotropic scatter, T2 exact zero plus 0.25 NM, T1 a ±5° direction and T3 a full circle. The plan describes ±0.5 NM along and 0.5 NM cross-track for before/after. M3 adds isotropic noise even along track. M3b adds unlisted 0.5 NM scatter. C1 uses Gaussian distance noise where the distribution was unclear.
* S9 normalises to all four within-track legs, adds an absolute 500 ± 30 kt scale despite the scale-free plan, and omits a label. The null omits prescribed banked turns and several tests. The code prints control results but never gates analysis or removes M3d on C4 failure. Separate original, corrected and exploratory results explicitly.

## (b) Extraction and registration

SHA256 matched SOURCES in full for SIR (b39fa554…), DSTG (37554ca5…) and EASA (60e70d0e…). Ashton was absent. I fetched the [Cambridge PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D2D1C4C99E7BFDE35841CFD70081114A/S037346331400068Xa.pdf/div-class-title-the-search-for-mh370-div.pdf) into the audit directory and obtained the exact listed 2ff0f10c… hash. I checked DMS conversions against SOURCES. Historical equivalence of the cited later coordinates and the hashes of unsupplied mutable web pages remain unverified.

### Row audit

I found no definite wrong printed time, height or speed digit among the 31 included rows. The errors concern attribution, omitted observations, digitisation and inferred positions. The following ledger covers every row.

| CSV IDs | Direct check and qualifications |
|---|---|
| A1, A2, A3 | Ashton p. 20 Table 9 gives 16:42:31 (2.8,101.7), 16:55:53 (4.0,102.2), 17:07:19 (5.3,102.8). Correct. These are example reconstructed positions. Calling them independent ACARS fixes is unwarranted. Ashton Fig. 3 refers to Mode S. |
| T1, T2, T3 | SIR 51 Fig. 1.1A gives 17:19:26 at 8.6 NM to IGARI, 17:20:31 over it and 17:21:13 at 3.2 NM after it. Confirmed also at 48–49 and 344 for relevant events. T1 times an instruction, T3 a display drop. The figure does not establish a measured SSR plot at the instruction time or a radial distance at the drop. Mode S symbol loss is separately 17:20:36. |
| M1, M2 | SIR 50 matches the 17:52:31 and 18:01:59 texts, including 261° and **022°**, 525 and 492 kt, 44,700 and 4,800 ft. Island reference points are modelling decisions. M2 does not enter S10 despite the CSV. |
| C1 | SIR 53, 55 Fig. 1.1C confirms P3426 drop 17:52:35 and approximate six NM south. It coasted at 17:52:25. The last observation epoch and VPG origin are unestablished. |
| M3, M3b | SIR 52 explicitly ties ten NM after MEKAR to 18:22:12. SIR 50 gives disappearance 18:03:09, reappearance 18:15:25 through 18:22:12, then the approximate 195 NM range, 285°, 516 kt and 29,500 ft. The latter qualifiers occur on p. 50, **not** at the p. 52 citation for M3. M3b's “as printed” overstates time attribution. It also enters an S1 variant. These are successive paragraphs separated by Fig. 1.1A. |
| M3c, M3d | DSTG 33, 35 (book 20, 22) are the right figures. Timing comes from book pp. 19–21. The western endpoints and numerical coordinates are reasonable readings subject to the registration limitations below. |
| B01–B04 | SIR 54 Fig. 1.1B, time and ft/kt in order, 17:21:13 31150/451, 17:24:57 31150/451, 17:37:35 39116/529, 17:37:59 24450/532. All match. SIR 50 gives 239° at B04 but no 273° time at B02. Mark this imputation in the CSV. |
| B05–B08 | Same chart, 17:45:00 47500/571, 17:52:31 44700/525, 17:54:52 36700/501, 18:00:59 58200/589. All match. |
| B09–B12 | Same chart, 18:01:59 4800/492, 18:03:09 4800/500, 18:15:25 29500/516, 18:22:12 29500/516. All match. Add p. 50 for B09/B12 headings and B10/B11 loss/reappearance. B12 heading inherits the interval ambiguity. The chart axis says speed in knots. Treating all as instantaneous ground speeds is an inference. |
| K1–K3 | SIR 58 Fig. 1.1F P1778, 17:30:33.14, 17:34:44.79, 17:36:50.32 match. **Missing P1778 17:32:39.00** between K1 and K2. |
| K4–K6 | Same plot P1793, 17:38:55.00, 17:41:00.82, 17:43:06.89 match. The native legend reads 9.966 NM per cm, not FREEZE's 9.906. Discarding that printed scale after resizing is reasonable. |

The 300 dpi crop origin is missing. With inferred full-page origin near (500,834), my dark-stroke centres at the listed x values give y about 175,312,365,440,504,565 versus 174,318,367,440,503,570. K2/K6 discrepancies exceed the assumed 2.5 px. This is a reproducibility warning, not a unique assignment of leader endpoints. My readings change the gap ratio from 1.229 to 1.246.

“Every timed fix” fails even within section 1.1. SIR 59 Fig. 1.1G contains timed MAS370/A2157 plots including 17:07:08.28 and 17:19:45.48, and P1778/P1793 labels. These merit extraction or explicit exclusion with reasons. SIR 61, 64–65 give foreign acquisition information too, with no comparable precise locations. Most importantly, Fig. 1.1C includes both north and after MEKAR, and SIR 328 (printed 282) explicitly gives about ten NM **north** at 18:22:12. Literal due north is 10.57 NM from M3 and changes the nominal minimum ring speed to about 624 kt at 32,500 ft. The word may be loose. Carry it as a sensitivity.

### Maps

I inspected 150 dpi renders. The eight Fig. 4.1 town picks and endpoint (229,243.5) are credible at roughly pixel precision. My affine refits give leave-one-out radial errors in NM of Kota Bharu 0.70, Kuala Terengganu 0.79, Kuantan 0.35, Kuala Lumpur 1.79, Medan 0.60, Ipoh 2.39, Sungai Petani 2.55 and Malacca 2.53. Pooled coordinate RMS 1.21 NM and quadrature with one pixel give 1.52 NM. I recover (6.61305,96.32795). This is extrapolation west of every anchor. Omitting Sungai Petani alone moves the endpoint about 1.97 NM. Town residuals are a poor substitute for prediction covariance there.

Fig. 4.3's Banda Aceh and Lhokseumawe dots and white endpoint near (343,279.5) are credible. I recover 2.1541 px/NM, 2.018° rotation and (6.59160,96.31986). Two anchors leave zero residual degrees of freedom. The quoted 0.77 NM transfers the first map's pixel error, assuming placemark mismatch shrinks in NM with scale. It is unvalidated. The upper arc at y=122 is x≈292–293, not 296. The other five picks agree within about one pixel. The two drawings share data. Their nominal distances to M3 are 2.24 and 1.50 NM. The quoted 3.1 and 2.3 are medians after adding scatter.

## (c) Independent geometry, rates and uncertainty

I used ellipsoidal inverse and direct geodesics, 30,000 draws with seed 8347, shared sampled fixes between legs, and the implemented description model for comparison. Speed is geodesic distance in NM times 3,600 divided by elapsed seconds. The release uses a mean sphere for this step. These are lower bounds on average path speed for given endpoints. They do not test whether a joint track fits all positions, headings and reported speeds.

| Pair | My median ± SD, kt | Central 95% | Released median |
|---|---:|---:|---:|
| A1–A2 | 349 ± 11 | 328–370 | 350 |
| A2–A3 | 449 ± 13 | 424–474 | 451 |
| A3–T1 | 494 ± 9 | 478–510 | 497 |
| T1–T2 | 477 ± 21 | 437–520 | 476 |
| T2–T3 | 276 ± 27 | 225–330 | 275 |
| T3–M1 | 431 ± 6 | 419–443 | 432 |
| M1–M2 | 554 ± 36 | 485–625 | 554 |
| M2–M3 | 488 ± 15 | 458–518 | 488 |

The small differences are consistent with Earth model and sampling. The fastest interval extends above 600 in its upper tail. No central estimate triggers S1. The M1/C1 nominal centres taken literally over four seconds would give several thousand knots. This illustrates why the result must specify the tested chain.

**S2–S5.** Consecutive nominal height rates in ft/min from 60 Δh/Δt are 0, +631, −36,665, +3,285, −373, −3,404, +3,515, −53,400, 0, +2,014, 0. Speed differences divided by seconds peak in magnitude at 97/60 = 1.617 kt/s. Independent equal endpoint errors at fixed time give SD √2 σ times the unit conversion divided by Δt. That reproduces the published scores and height break-even values. With the frozen independent ±5 s uniform time errors and independent 1,000 ft Gaussian errors, my results are as follows.

| Descent | Fixed-time score | Simulated rate ± SD, ft/min | Excess/SD above 15,000 |
|---|---:|---:|---:|
| F4, 60 s | 27.15 | −53,385 ± 3,970 | 9.67 |
| F5, 24 s | 6.13 | −36,694 ± 7,831 | **2.77** |

The short-interval ratio is skewed. F5 loses the authors' median/SD flag even though the central 95% interval is −56,142 to −25,816. Testing the signed height residual Δh + 250 Δt instead gives an excess magnitude 8,666 ft with SD √(2×1000² + 250²×50/3) ≈ 1,744 ft, about 4.97. These are different statistics. Specify the estimand before choosing a rule. The acceleration at F4 becomes −1.61 ± 0.37 kt/s. No acceleration or climb exceedance is required.

**S6 and P2.** Wrapped minimum differences −34°, +22°, +121°, −97° give absolute mean rates 0.0435, 0.0252, 0.2130, 0.0800°/s. Timing alone gives the largest a 95% interval 0.210–0.216. No heading error law is available. These sparse lower bounds say little about peak rate or consistency with the intervening bearings. A coordinated level air turn gives g tan(bank)/TAS in rad/s, 3.784°/s at 500 kt and 60°. For a constant-speed circular arc, chord/path = sin(θ/2)/(θ/2). At 3.211 NM and 42 s I get 174.7°, 187.0°, 196.2° and banks 58.0°, 61.4°, 63.8° for the three stated speeds in still air. These are conditional examples. Neither the chord interpretation nor a circular reversal is established. The 201 kt difference has SD 37.1 with shared T2, versus 34.2 from independent legs. The timing correction of about 18 s fits the outgoing leg at 476 kt but changes the incoming leg to about 373 kt. Refit both.

**S7–S9.** The two unweighted speed means 526.75 and 506 give the printed +0.75 and −1.05 when combined with S1 errors and 15/√4 kt. Trapezoidal time weighting gives 536.6 and 510.0 kt. Neither interpolates reliably across missing data. A scalar path-speed mean need not equal the endpoint speed. For S8 even coincident isotropic noisy locations have positive median distance (Rayleigh median/SD ≈ 1.80). Distance divided by its SD is not a Gaussian null z. Use vector residuals with shared errors, or simulate the null. With uniform civil ±5 s and ±1.5 NM I get M1/C1 excess 4.46 ± 2.64 NM, still unflagged. The quoted 4.3 NM subtracts a random absolute time allowance, not exactly four seconds of travel (0.67 NM).

With the six supplied picks, segment lengths divided by time and normalised as coded give 1.229 ± 0.041 for the gap, or 614 ± 42 kt **assuming** 500 ± 30 kt. Angle SDs from 2.5 px noise are 2.41°, 2.83°, 2.76°, 2.94°. Including ±5 s increases ratio SD to 0.066 and absolute speed SD to 49 kt. The 5.5 score tests unity with pixel error alone. A 4 NM offset is an interpretation of roughly 114 extra kt over 125 s. It does not identify track reinitialisation.

**Error credibility.** DSTG book pp. 19–21 reports 10 s samples, a 0.5 NM filter assumption and concern over the last point. A sampling interval need not be timestamp uncertainty. Nor does it establish civil scan timing. Separate clock offset, rounded event time, coast and measured return. SSR tenths-of-mile rounding supports ±0.05 NM for rounding alone. A simple straight-track ±0.5 NM along and 0.5 NM transverse model applied at both endpoints gives roughly 478 ± 27 and 281 ± 38 kt around IGARI. A 0.2° angular SD implies about 0.88 NM transverse at 251 NM, with no reason for equal independent radial error. Butterworth ARP is a proxy. Sensor identity, range error, correlation and smoothing are unresolved. The two NM reference scatter, five NM island scatter, bearing windows and waypoint rounding are scenarios. “About” can denote editorial approximation or ambiguous time, neither represented by small independent noise. Show sensitivity to these choices and correlated biases. Multiple dependent screens with assumed scales give descriptive exceedance ratios, without calibrated tail or familywise probabilities.

### The range contradiction

The simple test avoids an assumed line. M3 is 250.886 NM from Butterworth on the release sphere, 251.06 on WGS84. The WGS84 discrepancy from 195 is 56.06 NM (SD 1.79 in my M3 plus uniform range-rounding scenario). Even a 10 NM range SD leaves a large discrepancy. A total SD near 18.7 NM would reduce the scalar score to three. No numerical test resolves the grammatical referent.

`range_on_route` says beyond MEKAR but solves for **negative** chainage on the backward extension of MEKAR–NILAM. The nominal 195 NM intersection lies before MEKAR. Using the VAMPI–MEKAR leg identified in Fig. 1.1C gives 6.28571 N, 97.23446 E on WGS84, about eight NM from the reported M3b. Separation to M3 becomes 56.16 NM. If assigned to 18:15:25, chord speeds from M2 and onward are about 483 and 497 kt versus the published 482 and 507. If assigned to 18:22:12, the minimum nominal ring speed is about 1,384 kt at 32,500 ft. The conditional conflict is robust. The specific 57.3 NM, 28.7 score and P1 placement are model-dependent.

## (d) Envelope and meaning of height

EASA.IM.A.003 issue 16 pp. 7 and 10 confirms 43,100 ft **pressure altitude** for the -200 with no stated IGW exception and defers speeds to the AFM. [JCAB TCDS 37 rev. 15, p. 2](https://asims.cab.mlit.go.jp/fsdb/a_katashikisyoumei.nsf/6b3e09b1290c32b7492574fd0029b17c/85c1cde1123af932492575850030a170/%24FILE/JCAB%20TCDS%20No37_Rev.15_June%203%2C%202026.pdf#page=2) explicitly gives **330 KIAS / Mach 0.87** for listed 777-200s. This supports the numerical operating limits at model level. Its serial list does not certify 9M-MRO, and equating indicated and calibrated airspeed is an approximation. I did not authenticate the individual aircraft AFM.

My compressible ISA calculation equates sea-level CAS impact pressure to local impact pressure, caps Mach and adds 50 kt. On the same 100 ft grid I get 561.60 and 599.64 kt maxima, 402.48 and 454.70 at 4,800 ft. The latter generous value gives F6 = 3.01968 and break-even 15.098 kt if altitude is exact. Including 1,000 ft SD around 4,800 and 15 kt speed SD gives **45.1 ± 15.8 kt, score 2.85**. Just 0.30 kt extra allowance would also erase F6. B09 remains below threshold.

The dive margins, fixed wind, temperature, 6,000/15,000 ft/min, 3 kt/s and 60° are screening assumptions. Design margins concern design cruise and dive speeds, with alternatives and specific conditions, as illustrated by [14 CFR 25.335(b)](https://www.law.cornell.edu/cfr/text/14/25.335). They do not yield these aircraft-specific physical bounds. Cite the applicable certification basis and simulations or label the assumptions throughout. A maximum operating altitude is a service limitation. The pressure datum, calibration and error distribution of reported military heights are unknown. A derived or geometric height may include bias, gross errors and correlated processing. F2 and F3 reproduce 15.1 and 4.4 at 1,000 ft with break-even 5,033 and 1,467 ft. Those are useful sensitivity statements. They cannot assign probabilities to the aircraft exceeding its operating limit. SIR 49–52 itself doubts the data and describes unsuccessful simulator replication.

## (e) Satellite ring

From [Ashton et al.](https://doi.org/10.1017/S037346331400068X) pp. 5–7, 10 and 16, use 17,120 − 4,600 = 12,520 µs once. In km the propagated satellite is (18136.75076,38071.76841,1149.22630), Perth (−2368.8,4881.1,−3342.0). Their separation is 39,271.7353 km. Equation 1 gives

    R = 0.299792458 × (12520 + 495679)/2 − 39271.7353 = 36905.3784 km.

I transformed WGS84 geodetic positions to ECEF and solved slant range minus R along geodesics. Minimising over bearing at 35,000 ft gives 262.42° and 23.63 NM. The forward airway line crosses 38.491 NM after MEKAR. Using uniform 25–40 kft, 62 µs Gaussian noise and sampled ±5 s time gives the following speeds. My minimum simulation uses the nominal optimised direction.

| Direction | Independent kt, median ± SD (95%) | Released kt |
|---|---|---|
| Inward | 447 ± 155 (144–751) | 445 ± 156 |
| 285° | 485 ± 168 (156–815) | 482 ± 169 |
| MEKAR–NILAM direction | 539 ± 188 (174–908) | 537 ± 189 |

Agreement is good at the precision supported. At 29 µs I get 446 ± 77, 483 ± 84 and 538 ± 93. A 62 µs error means 9.29 km slant SD and roughly 15–19 km surface SD. DSTG book p. 27 gives empirical 62 for R600, 29 for ordinary R1200 and 43 for anomalous R1200 after correction, from earlier flights. Ashton p. 16 and [ATSB 2015, Fig. 10 and BTO discussion](https://www.atsb.gov.au/sites/default/files/2022-12/AE-2014-054_MH370-Definition%20of%20Underwater%20Search%20Areas_3Dec2015.pdf#page=24) confirm R600. This is a defensible channel model, conditional on compatible calibration, not an event-specific guarantee. Ashton §3.3 excludes 18:25:34. Later use requires anomaly correction and a trajectory model. Treating it as ordinary 29 µs data is unjustified.

The code uses an approximate subpoint and signed distances. In about 0.24% of M3 draws the ring is behind the starting point. Report absolute minimum distance and a separate no-forward-intersection fraction. Heading needs wind conversion to track. “150–900” combines different scenarios and includes infeasible speeds. It is no single probability interval for actual speed.

C4's six offsets are correlated evaluations of one drawing. The code reuses the last gradient for every SD. A common timing error cannot independently explain differences between drawings of the same measurement. Identify DSTG's actual epoch, channel, calibration and height first. The chart labels only 18:25. With the fitted rotation, the local straight-line construction in extras gives about 265 and 297 kt instead of 261 and 290. The 16–24 km offsets correspond to roughly +65 to +95 µs depending on gradient. DSTG pp. 20–21 discusses a possible speed change **between 18:02 and 18:22**, using filter predictions, the last radar observation, both 18:25 and 18:28 timing and endurance. Attributing this inference to the drawn 18:25 arc alone is incorrect.

## (f) Controls and power

C2's placement is transparent in the plan. At 480 kt over 42 s the aircraft covers 10.37 km. Even an exactly opposing 30 km displacement leaves at least 19.63 km or about 909 kt nominal. Detection is an easy positive check. Over 568 and 1,213 s the maximum along-track increments are 103 and 48 kt, already less than the 120 kt headroom from 480 before adding any uncertainty.

There are deeper problems with C1 and C2.

* `synthetic_truth` follows sharp polyline corners with an instantaneous 330→480 kt step. It contains no 25° bank turns. Synthetic blips are separate constant FL350/480 draws. Headings, redundant descriptions, the plot and ring are never tested. “Any flag” covers S1–S5 only.
* Each trial estimates a distribution around **truth** with 400 inner draws per pair. There is no outer noisy observed position record. Polar and area samples are even recentred to their sample means relative to truth. Adjacent pairs redraw the shared fix. Synthetic T3 gets a known direction unlike the real one. The blip draws do include observation noise. Zero flags in 1,000 trials does not calibrate real false positives.
* The power table computes (limit + 3 SD − simulated median) × duration in appropriate units. This is a local threshold at fixed SD, without detection probability, angular dependence or uncertainty change after displacement. A1–A2 uses 330 kt, and turns shorten chords. At a true straight 480 kt with the tabulated SD the first entry would be about 63 km, not 125.
* C3 reuses the first four real comparisons. C4 tests loose compatibility with a noisy ring and has no independent control point. Both are useful checks of execution.

Rebuild the null with continuous turns, noisy outer observations and identical analysis of each published-style dataset. Vary jump size, location and direction, inject vertical and time errors, simulate the actual family of decisions, and report detection and false-positive fractions with intervals. Label the present tests as limited implementation checks until then.

## (g) Interpretation and prior work

Exclude the military heights from a baseline fit lacking an observation model, then test robust alternatives. The evidence does not establish that each height is wrong. Do not enforce 195 NM simultaneously with M3. Keep alternative times and wordings visible. Retain the other positions as uncertain hypotheses. Passing a weak lower-bound test supplies no positive reliability estimate. A route would have to reconcile 022° near Pulau Perak with westbound displacement, unreliable speed samples and possible processing delays. The manuscript never fits such a route or measures information lost by dropping records.

[Boeing Appendix 1.6E, pp. 1–2](https://www.mot.gov.my/my/Laporan%20Siasatan%20Mh370/02-Appendices/Appendices%20Set%201%20-%207%20Appendices%201.1A%20to1.9A/Appendix-1.6E-Aircraft-Performance-Analysis-MH370-%289M-MRO%29.pdf) explicitly doubts the altitude/speed series and reports a 20 min 53 s gap before the last point, implying 18:01:19 if taken literally. DSTG p. 19 reports regular data ending 18:01:49 and one more point at 18:22:12. Neither account supplies the SIR chart's 18:15:25 sequence. Boeing also starts its arc analysis at 18:28:06. Distinguish supplied datasets and possible documentation differences before interpreting P1.

The historical comparison needs rewriting from full sources.

* The [Independent Group's September 2014 progress report](https://tmfassociates.com/blog/wp-content/uploads/2014/09/MH370-IG-Further-Progress-Report.pdf) already considered published radar through 18:22 and satellite-constrained paths.
* [Iannello's 2015 analysis](https://www.duncansteel.com/archives/1969) tested cruise consistency by varying speed and turns to match radar endpoints. His [follow-up](https://www.duncansteel.com/archives/1987) raised coverage questions. These individual posts explicitly distinguish his views from the group's.
* [Iannello in 2017](https://mh370.radiantphysics.com/2017/02/21/possible-paths-of-mh370-in-the-malacca-strait/) tested N571, offsets and multiple log-on measurements. His [30 July 2018 SIR discussion](https://mh370.radiantphysics.com/author/iannellov/page/4/) already contrasts the SIR reappearance sequence with Boeing and questions speed and altitude. Comparing only with pre-SIR posts understates overlap.
* [DSTG chapter 4](https://doi.org/10.1007/978-981-10-0379-0_4) already supplied quantitative speed and direction uncertainty and a reason for excluding the final position from quantitative filtering.

A public row ledger, specified screening assumptions, break-even analysis and runnable sensitivity experiments could be an incremental contribution. I found no justification for priority on the physical conclusions, and no evidence that every prior study lacked controls. The external ±2,000 ft estimate mentioned in PRIOR_ART cannot calibrate these military blips by numerical proximity.

## (h) Numerical reconciliation

I compared README and RESULT against every result block, separating source constants and historical claims from run outputs. The release largely transcribes its own calculations correctly. Agreement here does not validate the models.

| Block | Audit result |
|---|---|
| Envelope, S1 and three variants | Limits, nominal intervals, speeds, SDs, percentile endpoints and operational comparisons agree to printed precision except T3→M1 z_hi −26.1494 rounds directly to **−26.1**, not −26.2. Formula text uses rounded 600 instead of 599.6402. M2→M3b also has the low-speed note if variants are included. |
| F1–F6, S2–S9 | Scores, fixed-error break-evens, speeds, separation medians, extrema and gap ratio agree after rounding. Use 3.020 and 15.098 for F6 to make the strict inequality intelligible. README's “every flag” break-even promise fails for F1. S10 M3b also has above-limit scores 4.66, 4.92 and 5.25. State the grouping under F1 and emit explicit decisions for all tests. |
| S10, extras, C4 | R, crossing, all four sets of three speed medians/SDs, outside fractions, M3 intervals, sensitivity intervals, drawn-arc speeds and offset range match the JSON. The rough pooled range and +60 µs gloss are interpretations, qualified in (e). |
| Controls | C1/C2 counts, C4 and all eight threshold entries match. **C3** gives 350.464, 450.971, 496.582, 476.557 kt. Rounded values are **350, 451, 497, 477**. Both documents use S1's 476 for the last C3 number. |
| Positions, counts and post-hoc | 13 position rows at ten epochs, 12 blips, five assigned headings and six selected K rows count correctly. M3 variants and registration summaries agree. P1 speeds, P2 drop and three turn/bank examples match. M1, C1 and T2 nominal coordinates are inputs or derived, not saved as such. K row count is incomplete relative to the figure. |

“Every number from JSON” is not attainable from the deposited outputs. Earlier 1.22, 1.58, 440, 535 ± 35, −1.82, 0.23, 6.9 and 1.93 and the old control outcomes have no archived run there. I independently recover old RMS 1.216 and endpoint movements 0.67/0.73 NM from SOURCES. The claim of unchanged control **results** can only refer to pass status given the reported C4 change. Source dates, timing, calibration and distribution constants, approximately 4 NM and 18 s, and several contextual values require sources, code or additional calculations. Archive the input manifest and before/after runs and generate tables directly. Distinguish nominal distances from medians and fixed labels from statistics.

## (i) Release hygiene and reproduction

I copied code and data to `_referee_audit/copy/` with an empty output location, set PYTHON to the supplied interpreter and ran `nice -n 15 bash code/run_all.sh`. Exit status was zero and recursive comparison found **both JSONs byte-identical** (Python 3.14.9, NumPy 2.5.5). Runs were serial with numerical thread limits. The sandbox denied setpriority despite the requested nice invocation, and the interpreter reported niceness 5. The clean rerun does not exercise PDF extraction. Changing the CSV cannot affect the results because code duplicates the inputs. Add an equality test or use a single machine-readable source, provide exact crop/render commands, dependency versions and checksums for generated inputs.

No private machine paths, credentials, private contact details or bundled source PDFs were apparent in the release files. The README interpreter path is a placeholder. LICENSE and CITATION.cff intentionally identify the author by name, with ORCID and repository in the latter. The bundle is therefore identifiable for double-blind purposes. Verify metadata before publication and redact in a blinded copy. CC BY 4.0 is stated consistently for original material, with third-party exclusions. DSTG's chapter specifies CC BY-NC 4.0. Keep extracted facts separate from expressive figures and check permissions if adding imagery. Distribute via an explicit file list excluding `source_pdfs/`, `_referee_audit/` and review material. The working tree itself contains PDFs.

## Required fixes

FATAL denotes a release-blocking misleading claim in this version. The numerical project is repairable.

1. **FATAL** — Replace the frozen six-flag claim with an executed-versus-planned comparison. Propagate timing, altitude and shared errors consistently, report F5/F6 sensitivity, and remove probability and physical impossibility claims unsupported by the model.
2. **FATAL** — Correct the source record. Include or justify omitted observations, separate the two paragraphs and possible epochs, carry north versus after MEKAR, fix the airway leg and reconcile the different radar series. Report F1 conditionally.
3. **FATAL** — Withdraw the claim of validated controls and detectable minima until the null, full pipeline and power experiments support it. Restrict the position conclusion to the selected endpoint screen.
4. **FATAL** — Remove the causal attribution of DSTG's slow-down inference and unconditional keep/drop advice. Distinguish an admissible reconstruction assumption from a conclusion established by these data.
5. **NON-FATAL** — Correct map picks and rotation, quantify extrapolation and shared figure uncertainty, and document pixel origins and imputed fields.
6. **NON-FATAL** — Update operating-limit and prior-work sources, label wind and manoeuvre limits as assumptions, and specify the R1200 correction caveat.
7. **NON-FATAL** — Resolve the numerical and provenance exceptions in (h), enforce control outcomes in code, link CSV to computation, and document an anonymised release manifest where needed.

VERDICT: REVISE
