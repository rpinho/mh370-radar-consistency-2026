# Sources

None of the documents below are redistributed here; fetch them from the URLs. SHA256 is of the copy
downloaded on 2026-12-13. Web pages (eAIP, Wikipedia) change over time, so a later download may hash
differently. The coordinate values used are quoted below so they can be checked.

## Primary documents

| Item | URL | SHA256 |
|---|---|---|
| Malaysian ICAO Annex 13 Safety Investigation Team for MH370, *Safety Investigation Report, Malaysia Airlines Boeing B777-200ER (9M-MRO)*, MH370/01/2018, 2 July 2018 (495 pp) | https://www.mot.gov.my/en/MH370%20Investigation%20Report/01-Report/MH370SafetyInvestigationReport.pdf | b39fa554b38c8e156fbb0f09567de0baf32bafaf012b0f2b80133745f3ed1f32 |
| Davey, Gordon, Holland, Rutten, Williams, *Bayesian Methods in the Search for MH370*, SpringerBriefs, 2016, open access, DOI 10.1007/978-981-10-0379-0 (OAPEN copy) | https://library.oapen.org/bitstream/20.500.12657/27976/1/1002023.pdf | 37554ca5f0c0ef14fddb825748d9f9dc9059a26563f783a3e4dfafcd0ced91b2 |
| Ashton, Bruce, Colledge, Dickinson, "The Search for MH370", J. Navigation 68(1), 2015, open access, DOI 10.1017/S037346331400068X | https://doi.org/10.1017/S037346331400068X | 2ff0f10c1cf0bad299e5398ad9019a113963f6a5bd86b96bf4d04d330bc08028 |
| Malaysian ICAO Annex 13 Safety Investigation Team, SIR Appendix 1.6E, *Boeing Performance Analysis - Malaysian Airlines 777 9M-MRO Missing Occurrence* (8 pp) | https://www.mot.gov.my/my/Laporan%20Siasatan%20Mh370/02-Appendices/Appendices%20Set%201%20-%207%20Appendices%201.1A%20to1.9A/Appendix-1.6E-Aircraft-Performance-Analysis-MH370-%289M-MRO%29.pdf | 451226f436f3e99bd72d1bc0d31b381167d39fb0888da49f9bc62a762945e69e |
| EASA Type-Certificate Data Sheet EASA.IM.A.003 Boeing 777, Issue 16, 30 Jul 2020 (copy hosted by the UK CAA; the EASA site serves a bot challenge to scripts) | https://www.caa.co.uk/Documents/Download/3934/ca692457-336e-4190-840e-cd26cf498935/2459 | 60e70d0e34f2fdd9fd43e180136ef782cf0f6d60ce02771247f90ecaf6403863 |

## 777-200ER limits: what was verified

- **Maximum operating altitude: verified.** EASA.IM.A.003 Issue 16, Section 2 (-200 variant), item 10
  (page 7 of 46): "Maximum Operating Altitude: 13,140 m (43,100 ft) pressure altitude". The -200 section
  covers the Increased Gross Weight (IGW) version of the -200 (Notes, page 10: "An Increased Gross Weight
  version of the Model -200 was approved by JAA on 22 January 1997"), which is the version marketed as the
  777-200ER; the sheet itself uses the name "B777-200ER" only in its cabin-crew data note. The altitude
  item makes no IGW exception. Value used: 43,100 ft. No change.
- **Vmo/Mmo.** The EASA sheet gives no numbers; item 9 reads "Air Speeds: See Airplane Flight Manual". The
  referee (R1, section (d)) reports that JCAB TCDS No. 37 Rev. 15, p. 2
  (https://asims.cab.mlit.go.jp/fsdb/a_katashikisyoumei.nsf/6b3e09b1290c32b7492574fd0029b17c/85c1cde1123af932492575850030a170/%24FILE/JCAB%20TCDS%20No37_Rev.15_June%203%2C%202026.pdf#page=2)
  gives 330 KIAS / M0.87 for the listed 777-200s. That URL returned HTTP 404 to curl again on 2026-12-13, so I
  have not read it myself. R2 reports finding the same page and value through a search index. The values used (330 KCAS, M0.87) rest on that report. The serial list does not
  certify 9M-MRO, the individual AFM was not seen, and equating KIAS with KCAS is an approximation.
- **Screening margins are assumptions, not limits.** 1.15 Vmo and Mmo + 0.05, the 50 kt wind, ISA
  temperature, 6,000 ft/min climb, 15,000 ft/min descent, 3 kt/s and 60 deg bank are screening choices.
  Design dive-speed margins (for example 14 CFR 25.335(b), https://www.law.cornell.edu/cfr/text/14/25.335)
  concern design cruise and dive speeds under specific conditions and do not give aircraft-specific physical
  bounds. The 43,100 ft value is a service limitation in pressure altitude; the datum and calibration of the
  military heights are unknown.

## BTO noise and the R1200 caveat

- 18:25:27 log-on request: R600 channel. Ashton p. 16 and ATSB, *MH370 - Definition of Underwater Search
  Areas*, 3 Dec 2015, Fig. 10 establish the channel and the corrected BTO value (12,520 us). DSTG book
  pp. 26-27 supplies the 62 us SD for R600 (29 us ordinary R1200, 43 us anomalous R1200 after correction),
  all from earlier flights. ATSB Fig. 10
  (https://www.atsb.gov.au/sites/default/files/2022-12/AE-2014-054_MH370-Definition%20of%20Underwater%20Search%20Areas_3Dec2015.pdf#page=24;
  not downloaded here, cited from R1).
- The 29 us run in extras.json is an optimistic sensitivity only: the 18:25:27 burst is R600, and Ashton
  section 3.3 excludes the 18:25:34 value, which needs an anomaly correction and a trajectory model. 62 us is
  a channel model conditional on compatible calibration, not an event-specific guarantee.

## Licences of sources

DSTG chapter 4 is CC BY-NC 4.0. Only facts (times, coordinates read from figures) are used here; no figure
is reproduced.

## Reference coordinates (all downloaded and checked; values as used in code/radar_check.py)

Malaysian eAIP (Department of Civil Aviation Malaysia / CAAM), cycle 2026-11-03:

| Point | Published value | Page | SHA256 of downloaded page |
|---|---|---|---|
| IGARI | 065612.00N 1033506.00E | ENR 4.4, https://aip.caam.gov.my/aip/eAIP/2026-11-03/html/eAIP/WM-ENR-4.4-en-MS.html | e01f19231566929aa4d2dabb3f4b687898d5246166c4a19911f38d521532ad3e |
| VAMPI | 061056N 0973508E | ENR 4.4 | same |
| MEKAR | 063014.04N 0962927.96E | ENR 4.4 | same |
| NILAM | 064523.04N 0955835.04E | ENR 4.4 | same |
| GIVAL | 070000N 0980000E (listed for completeness, not used) | ENR 4.4 | same |
| IGREX | 094327.84N 0942500.12E (listed for completeness, not used) | ENR 4.4 | same |
| Penang WMKP ARP | 051744N 1001620E | AD 2 WMKP, https://aip.caam.gov.my/aip/eAIP/2026-11-03/html/eAIP/WM-AD-2.WMKP-en-MS.html | d634e0fe04af1eb34be7ddb170df1033133d1d9941f64dcf5e87ad208a762f63 |
| Penang VOR VPG | 051646.7N 1001537.4E | AD 2 WMKP and WMKB | (both) |
| Butterworth WMKB ARP | 052802.905N 1002329.995E | AD 2 WMKB, https://aip.caam.gov.my/aip/eAIP/2026-11-03/html/eAIP/WM-AD-2.WMKB-en-MS.html | fe7a40136945efc16d5f7352a492855ad79342f8f06b2dd28b3e85e1cca0e7d9 |
| Kota Bharu WMKC ARP | 061004N 1021727E | AD 2 WMKC, https://aip.caam.gov.my/aip/eAIP/2026-11-03/html/eAIP/WM-AD-2.WMKC-en-MS.html | 7571ca5b1a1969eedd0b9979ff30de26ab3e2ff203e94170d5bda819f52f3ba5 |
| KLIA WMKK ARP | 024436N 1014153E | AD 2 WMKK, https://aip.caam.gov.my/aip/eAIP/2026-11-03/html/eAIP/WM-AD-2.WMKK-en-MS.html | 505c5899e962da33a761da4904322665a3332ebd5e2ce29b6fa805b710f168de |

All eAIP values in the code matched the downloaded pages; nothing changed. These are 2026 coordinates,
assumed unchanged since 2014 within 0.1 nm.

English Wikipedia infobox coordinates (pages downloaded 2026-12-13, URL https://en.wikipedia.org/wiki/<Page>):

| Place | Page | Value used | Value before verification (typed from memory) | Shift | SHA256 |
|---|---|---|---|---|---|
| Kota Bharu | Kota_Bharu | 6.133, 102.250 | 6.1254, 102.2386 | 1.5 km | 7a6ef30f0c74596b27452daf4384d137d02612c5a1846ce56d99198f30f7707b |
| Kuala Terengganu | Kuala_Terengganu | 5.32917, 103.13611 | 5.3302, 103.1408 | 0.5 km | b09b6ed80d6ab3e34e2d6007eee757762db6eac2d702bfdc606548e59adecd72 |
| Kuantan | Kuantan | 3.817, 103.333 | 3.8077, 103.3260 | 1.3 km | 59e0ff32f0dfd202986e5d78cbaa1e16376205e7b37005ec5ddc0bf384facae9 |
| Kuala Lumpur | Kuala_Lumpur | 3.14778, 101.69528 | 3.1390, 101.6869 | 1.3 km | ca5b59ade259c527613ce8f526b68e869c627561e2ab611082f1504d07328284 |
| Medan | Medan | 3.58944, 98.67389 | 3.5952, 98.6722 | 0.7 km | 612cd42fae3030a30e622687e440665338c77698ded3c020a0f444d05d3cac12 |
| Ipoh | Ipoh | 4.59722, 101.07500 | 4.5975, 101.0901 | 1.7 km | 7dcc9a0748ade918702de599fbf178be13e89a94d011392bed216c9fd7d7c6a1 |
| Sungai Petani | Sungai_Petani | 5.650, 100.500 | 5.6470, 100.4876 | 1.4 km | 579fb845293e6173ec1caa5fe8d6f73e3cea2f1c694eb092e86fd15cc0e7619b |
| Malacca City | Malacca_City | 2.19444, 102.24861 | 2.1896, 102.2501 | 0.6 km | ea818fe21a8265d794d03be32bf4c122581edb2288627377c9270441d69f2a5f |
| Banda Aceh | Banda_Aceh | 5.55, 95.3175 | 5.5483, 95.3238 | 0.7 km | 1a907c27c7e6ca1baeacf2106711bf58c2d74da480189b53a44f1fb116de0cb3 |
| Lhokseumawe | Lhokseumawe | 5.18806, 97.14028 | 5.1801, 97.1507 | 1.4 km | 76bf4a397e2ba8e18d195de50d793e680526c9318c8194baa9220295b840ccbc |
| Perak Island (Pulau Perak) | Perak_Island | 5.68056, 98.94083 | 5 40 50 N, 98 56 27 E (same point) | 0 | 39d20e48697a3da85a1286a3401c151bc8e8c7db4fa9bbb9d184ab85a76af8b4 |
| South end of Penang Island: Batu Maung | Batu_Maung | 5.284750, 100.287472 | 5.255, 100.22 (my unsourced guess at the island's south coast, as written in FREEZE.md) | 4.4 nm | 9755d9a0065dd2fff883e13aecd7eb1312ffed0e6f2fe8058366d4abbbcb3f2b |
| Penang Island (centre; context only) | Penang_Island | 5.37, 100.26 (not used) | - | - | ab6427de4e964d98b4a0de6721cd30bfce8bffccd075cfd697d624856e16a070 |

The town coordinates only register DSTG Figs 4.1 and 4.3. Wikipedia's town-centre points do not have to
coincide with Google Earth's placemark points; that difference is part of the leave-one-out residual.

## Sources that could not be retrieved

- mh370.gov.my (connection timeout) and the old mh370.mot.gov.my host (no DNS). Appendix 1.6E was later
  obtained from the mot.gov.my path above. Other appendices were not obtained.
- ATSB "MH370 - Definition of Underwater Search Areas" (26 June 2014; re-hosted at
  https://www.atsb.gov.au/sites/default/files/media/5668327/ae2014054_mh370__search_areas_30jul2015.pdf) and the
  3 Dec 2015 update: HTTP/2 stream reset and HTTP 403 to scripts. Not used.
- link.springer.com, easa.europa.eu, skybrary.aero and aviation.govt.nz serve bot challenges to scripts; these
  were not bypassed.
- FAA TCDS T00001SE (no direct PDF) and JCAB TCDS No. 37 (HTTP 404 to curl): see above.
- The 2015 Factual Information: not obtained separately; its radar text is reproduced in SIR 2018 section 1.1.
