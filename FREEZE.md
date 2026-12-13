# FREEZE: MH370 radar internal-consistency and kinematic check

Frozen 2026-12-13, before any statistic was computed from the radar fixes.

**What I had already seen at freeze time:** to find out which data exist, I read SIR 2018
section 1.1 (PDF pages 47-67), and DSTG 2016 chapter 4 text, and I looked at SIR Figures 1.1B, 1.1C
and 1.1F and DSTG Figures 4.1 and 4.3 (at a zoom, to choose digitising points). The SIR itself already
says the military altitude and speed values change "well beyond the capability of the aircraft", so
the altitude flags below are expected and are not a discovery. By eye, the 18:22 point in DSTG
Fig 4.3 sits a few tens of pixels east of the drawn 18:25 arc. No distance, speed or sigma had been
computed when this file was written.

## Hypothesis

H0 (consistency): every published timed radar record of MH370 between 16:42 and 18:22:12 UTC is
compatible, within its stated or inferred uncertainty, with (a) the other records and (b) the
kinematic envelope of a B777-200ER, and the 18:22:12 fix is compatible with reaching the 18:25:27
BTO ring at a speed the aircraft can fly.

A fix (or a reported value) is flagged when a statistic that involves it is outside the envelope by
more than 3 sigma after error propagation. Flags are reported with their sigma. "Debunked" and
"confirmed" are not used.

## Data (sources and SHA256 in SOURCES.md)

1. SIR 2018 (Malaysian ICAO Annex 13 team, MH370/01/2018, 2 July 2018), section 1.1:
   - text-anchored fixes: 17:19:26 "8.6 nm to IGARI" (Fig 1.1A), 17:20:31 "over IGARI",
     17:21:13 "3.2 nm after passing IGARI" (Fig 1.1A), 17:52:31 "10 nm south of Penang Island"
     (military), 17:52:35 P3426 "approximately 6 nm south of Penang" (civil, Fig 1.1C),
     18:01:59 "in the area of Pulau Perak" (military), 18:22:12 "10 nm after MEKAR" and "about
     195 nm from Butterworth" (military);
   - Figure 1.1B: per-blip military altitude and ground speed at 12 times (labels are printed
     numbers, so they are read, not digitised);
   - headings stated in the text (273, 239, 261, 022, 285 deg);
   - Figure 1.1F (civil Kota Bharu PSR plot, labelled times 17:30:33 to 17:43:06): digitised in
     pixels; used only for scale-free tests (speed ratios, turn angles), because the printed
     "1 cm = 9.906 NM" scale is lost in the rescaled reproduction.
2. DSTG (Davey et al. 2016, Springer open access) Figures 4.1 and 4.3: digitised 18:22:12 end
   point of the military track. Georeferenced from Google Earth placemark dots of named towns,
   affine fit lon/lat -> pixel. Digitisation uncertainty = leave-one-out RMS residual of the
   reference dots, plus 1 px for line width. Fig 4.3 has only two placemark dots (Banda Aceh,
   Lhokseumawe), so it gets a 4-parameter similarity fit and is validated by the drawn 18:25 arc
   against my computed arc (an independent reference curve).
3. Ashton et al. 2015 Table 9 positions at 16:42:31, 16:55:53, 17:07:19 (0.1 deg rounding) for the
   pre-diversion control segment; Table 2 (GES Perth), Table 4 (satellite state at 18:25:00 plus
   velocity) for the BTO ring.
4. Reference coordinates: Malaysian eAIP (CAAM), current cycle, ENR 4.4 (IGARI, VAMPI, MEKAR,
   NILAM) and AD 2 (WMKP Penang, WMKC Kota Bharu, WMKK KLIA, WMKB Butterworth ARPs; VPG and VBT
   VORs). 2026 coordinates are assumed equal to the 2014 ones within 0.1 nm (stated limitation).

**Change from the suggested design, and why.** The suggestion was to digitise positions for
every fix and to measure digitising error on waypoints. In the published material the only
figures with real geography are DSTG 4.1 and 4.3 (Google Earth). SIR Fig 1.1C says "pictorial
form and not to scale", so digitising it would give a false precision, and it is not used for
positions. No figure marks IGARI, VAMPI, MEKAR or NILAM on a true map, so digitisation error is
measured on town placemarks instead (leave-one-out). Most timed fixes are anchored by text
("10 nm after MEKAR"); their uncertainty is a stated description error, not a digitisation error.

## Uncertainty model (Monte Carlo, 20,000 draws per statistic)

- Time: military PSR and civil PSR times are scan-quantised: uniform +/-5 s (10 s update, DSTG
  ch. 4), sigma 2.9 s. SSR and Fig 1.1A times: uniform +/-2.5 s. ACARS-derived Ashton times: 1 s.
- "X nm after/before waypoint W": along-route distance X +/- 0.5 nm (rounding, uniform) plus
  cross-route 0.5 nm (Gaussian); W from eAIP.
- "X nm south of Penang Island" (military): reference point = southern coast of the island,
  5.255 N 100.22 E, with 2 nm (Gaussian, each axis) reference ambiguity; bearing 180 +/- 15 deg
  (uniform); distance X +/- 1 nm.
- "approximately 6 nm south of Penang" (civil): reference = Penang VOR VPG with 2 nm ambiguity;
  bearing 180 +/- 15 deg; distance 6 +/- 1.5 nm.
- "area of Pulau Perak": island coordinate plus 5 nm Gaussian each axis.
- "about 195 nm from Butterworth": range 195 +/- 2.5 nm (uniform, rounding to 5 nm), placed on
  N571 extended beyond MEKAR.
- Military sensor error, added to every military fix: Gaussian, sigma = max(0.25 nm, 0.0035 x
  range from Butterworth) per axis (0.2 deg azimuth error, an assumption).
- Ashton Table 9 positions: uniform +/-0.05 deg in lat and lon.
- Digitised DSTG points: Gaussian, sigma from the LOO fit residual (per figure) plus 1 px.
- Military reported altitudes and speeds (Fig 1.1B): no published error. Each flag is reported
  with sigma for an assumed altitude error of 1,000 ft and speed error of 15 kt, and with the
  break-even error (the error at which the excess drops to 3 sigma).

## Statistics

S1. Average ground speed between consecutive positioned fixes, v = great-circle distance / dt.
    Because path length >= chord, v is a LOWER bound on the true average speed. An upper flag
    (v above GS_max) is an impossibility. A lower flag (v far below cruise) is not an envelope
    violation; it is reported as "needs a turn or slow-down", with the minimum turn needed.
S2. Reported (Fig 1.1B) altitude against the maximum operating altitude.
S3. Reported altitude rate between consecutive Fig 1.1B blips.
S4. Reported ground speed against GS_max at the reported altitude.
S5. Reported speed change between consecutive blips (acceleration).
S6. Turn rate from consecutive text headings.
S7. Reported speed against the position-implied average speed over the same interval.
S8. Internal agreement of two descriptions of the same fix (18:22:12: MEKAR+10 nm against
    195 nm from Butterworth; 17:52:31 military against 17:52:35 civil).
S9. Civil KB PSR (Fig 1.1F), scale-free: speed ratio of each labelled segment to its neighbours,
    and turn angle between segments.
S10. 18:22:12 -> 18:25:27 BTO ring: distance from each 18:22:12 estimate to the ring, both the
    minimum (any direction) and along the stated 285 deg heading / N571 track, divided by 195 s.
    Ring from Ashton eq. 1 with BTO 12,520 us (after the documented -4,600 us log-on
    correction), bias -495,679 us, satellite at 18:25:27 = Table 4 18:25:00 state + 27 s x
    velocity, GES Perth from Table 2, WGS84, aircraft altitude uniform 25,000-40,000 ft, BTO noise
    sigma 62 us (DSTG ch. 5, R600 channel; the log-on request is R600).

## Envelope (B777-200ER, public sources; citations in RESULT.md)

- Vmo 330 KCAS, Mmo 0.87, max operating altitude 43,100 ft (EASA TCDS IM.A.003 for B777).
- Generous "physical" speed limit, used for flags: the dive speeds VD/MD are not public, so I use
  Vmo x 1.15 and Mmo + 0.05 (CS 25.335(b) requires margins of this order between VC/MC and
  VD/MD), ISA temperature, plus a wind allowance of 50 kt (light tropical winds at cruise levels in
  March; generous).
- GS lower plausibility bound: 150 kt (approach speeds, with headwind).
- Climb rate max 6,000 ft/min; descent rate max 15,000 ft/min (generous; descent figure is at the
  top of the end-of-flight descent rates in the ATSB/Boeing simulations).
- Acceleration |dV/dt| max 3 kt/s (generous; speedbrake deceleration at cruise is of order 1 kt/s).
- Turn rate max at 60 deg bank: omega = g tan(60 deg) / V. (Normal ops use 25-30 deg; 60 deg is
  far beyond normal ops but flyable for short periods.)

Flag rule: statistic outside the generous envelope by more than 3 sigma. I also report the excess
relative to the operational envelope (Vmo/Mmo) as context, without flagging on it.

## Controls (must pass before the real result is read)

C1. Null: a synthetic B777 track (480 kt GS at FL350 cruise with 25 deg-bank turns, through
    IGARI, Kota Bharu, south of Penang, Pulau Perak, VAMPI, MEKAR), sampled at the real fix times,
    turned into "published-style" fixes with the same description and noise model, and with
    reported altitudes and speeds equal to truth plus noise (1,000 ft, 15 kt). Pass if at least
    95% of 1,000 realisations give no flag.
C2. Planted error: same track, with a 30 km displacement added to the 17:21:13 fix (the shortest
    positioned gap, 42 s). Pass if it is flagged in at least 95% of 1,000 realisations.
    Changed from "any planted 30 km jump": over the long gaps (568 s, 1,213 s) a 30 km error is
    only a 50-100 kt speed change, which the envelope cannot detect. So C2 is placed where the
    test has power, and RESULT reports the minimum detectable jump for every pair (power table),
    which is the honest statement of what the test can see.
C3. Real civil and ACARS data before 17:21 (Ashton 16:42:31, 16:55:53, 17:07:19; SIR 17:19:26
    and 17:20:31): every pair must be inside the envelope (no flag).
C4. Georeferencing: the drawn 18:25 arc in DSTG Fig 4.3 must lie within 3 sigma of my computed
    ring. If not, the Fig 4.3 point is not used in S10.

If a control fails, the result is reported as failed and the frozen design is not tuned to pass.
