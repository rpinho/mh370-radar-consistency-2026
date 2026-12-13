# TIMELINE (file-system times only)

These are file-system birth and modification times on the working machine (local time, UTC-5). No
independent registration was made: no timestamping service, no public pre-registration, and no commit
before the computation. A reader has to take these times on trust. Any file can be rewritten and its
times changed, so they show order, not proof.

## Historical: release 1 (superseded)

| UTC-5 time | file (working copy) | event |
|---|---|---|
| 2026-12-13 09:27:56 | SIR_2018.pdf (birth) | Malaysian report downloaded |
| 2026-12-13 09:36:18 | rendered SIR Fig 1.1B page | figures viewed; Fig 1.1B labels read by eye |
| 2026-12-13 09:42:30 | zoom of DSTG Fig 4.3 near the 18:22 point | DSTG figures viewed at zoom, before the freeze (disclosed in FREEZE.md) |
| 2026-12-13 09:45:32 | FREEZE.md (birth = last modification) | design frozen |
| 2026-12-13 09:45:56 | zoom of SIR Fig 1.1F label points | civil PSR attach points read (after the freeze) |
| 2026-12-13 09:49:44 | radar_check.py (birth) | analysis code first written |
| 2026-12-13 09:50:08 | run.log (birth) | **first computation on real radar values** (the first run of radar_check.py; it crashed after the S8 step and was rerun at 09:52) |
| 2026-12-13 09:55:59 | RESULT.md, first version | first result written |
| 2026-12-13 10:01:41 | run_after.log (birth) | rerun after input verification (sourced town, Batu Maung and Perak coordinates) |
| 2026-12-13 10:02:48 | results.json (release 1) | results used in release 1 (superseded) |

FREEZE.md was written about 4.5 minutes before the first computation on the radar values. Before the
freeze I had read the SIR text, the Fig 1.1B printed values and the DSTG figures by eye; FREEZE.md says
so and lists what was seen.

Release 1 recorded two changes after the freeze (it missed others; see RESULT.md, Executed versus planned):
1. The "south of Penang Island" reference point (RESULT.md, Input verification).
2. The S1 pair chain: the 17:52:35 civil fix was moved from the speed chain to the S8 agreement test,
   because its 4 s separation from the military 17:52:31 fix makes a speed meaningless. This was a code
   fix during the first run.

Neither change created or removed a flag.

## Version 2 (after referee R1)

The referee could not authenticate the order above: the release copies carry later file times, and the
original logs were not included. That is correct; the times above are self-report. The plan is therefore
described as a disclosed internal plan for exploratory work, written after the author had read the SIR's
adverse judgement and the printed values.

| UTC-5 time | event |
|---|---|
| 2026-12-13 10:13 | release 1 packaged |
| 2026-12-13, after the R1 report | version-1 code and outputs archived in the working record; version 2 code written, run and packaged |

| 2026-12-13, after the R2 report | version 2.1: wording, source record and input-check changes; only the Fig 1.1G entries in results.json changed |

FREEZE.md was not edited; its hypothesis and "flag" wording are superseded by RESULT.md. The known
deviations are listed in RESULT.md, "Executed versus planned"; that list may not be complete.
