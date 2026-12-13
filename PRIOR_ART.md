# Prior work on the same radar data

The blog posts and the IG report below were not re-read in full for this release. The entries come from their
titles, short excerpts and the referee reports (R1 and R2, section (g)), plus the DSTG book and SIR Appendix 1.6E,
which were read. Treat the blog entries as pointers, not summaries. No priority is claimed for any physical
conclusion here.

| Work | What it did (as far as checked) | Overlap with this release |
|---|---|---|
| Malaysian SIR 2018, section 1.1.3 and p. 328 (printed p. 282) | States that the military altitude and speed changes "blip to blip" were beyond the aircraft's capability, that only lat/lon is reasonably accurate, and that a simulator could not reproduce some of the variations. Gives the 18:22:12 end as "10 nm after MEKAR" (p. 52) and "about 10 nautical miles north of MEKAR" (p. 328). | The doubt about the heights is the SIR's own. This release adds per-value ratios under stated error assumptions and break-even errors. It does not establish that any single height is wrong. |
| SIR Appendix 1.6E, Boeing performance analysis (pp. 1-2) | Radar from two sources in 10 s intervals; the altitude and ground-speed series "not entirely reliable due to their inconsistent values"; regular radar to 18:01:19 and a final point at 18:22:12 after a 20 min 53 s gap; satellite arcs start at 18:28:06. | Same doubt about heights and speeds. Boeing's series ends at 18:01:19, DSTG's at 18:01:49 and the SIR text at 18:01:59 / 18:03:09 with reappearance 18:15:25. These are different accounts; this release does not reconcile them. |
| DSTG, Davey et al. 2016, chapter 4 (https://doi.org/10.1007/978-981-10-0379-0_4) | Kalman-filtered the radar (10 s samples 16:42:27 to 18:01:49, plus 18:22:12) with a 0.5 nm measurement sigma; quantified speed and direction uncertainty; excluded the 18:22 point from quantitative filtering; discussed a possible speed change between 18:02 and 18:22 using filter predictions, the last radar point, the 18:25 and 18:28 timing and endurance. | DSTG had sampled radar position estimates; this release has only published descriptions and figures. It does not re-estimate the track or test DSTG's inference. |
| Independent Group, *Further progress report*, September 2014 (https://tmfassociates.com/blog/wp-content/uploads/2014/09/MH370-IG-Further-Progress-Report.pdf) | Considered the published radar through 18:22 together with satellite-constrained paths. | The 18:22 -> 18:25:27 ring screen here overlaps with this. |
| Victor Iannello, guest posts on Duncan Steel's site, 2015 (https://www.duncansteel.com/archives/1969, https://www.duncansteel.com/archives/1987) | Tested cruise consistency by varying speed and turns to match radar endpoints; raised radar coverage questions. The posts state that they are his own views, not the group's. | The endpoint speed screen overlaps directly. |
| Victor Iannello, 2017, *Possible paths of MH370 in the Malacca Strait* (https://mh370.radiantphysics.com/2017/02/21/possible-paths-of-mh370-in-the-malacca-strait/) | Tested N571, lateral offsets and the multiple log-on measurements. | Overlaps with S10 and the M3 variants. |
| Victor Iannello, 30 July 2018 SIR discussion (https://mh370.radiantphysics.com/2018/07/30/mh370-safety-report-raises-many-questions/) | Contrasted the SIR reappearance sequence with Boeing's account and questioned the speed and altitude values. | Overlaps with the source-record notes and the altitude screen. |
| "Digital radar data KLumpur LSTRP analysis" (mh370-caption.net) | Analysis of the Kuala Lumpur radar segment with an altitude estimate of about +/-2,000 ft. | Not used. That estimate concerns a different sensor and cannot calibrate the military blips. |

What this release may add: a public row ledger with source pages, stated screening assumptions, break-even
errors and runnable sensitivity code. That is an incremental contribution, not a new physical finding.
