---
id: "G04-P13"
title: "Gate-resolved ring40 timing shows remote-load delay followed by large in-profile transit shortening"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "experimental"
cites: ["G01-P02", "G04-P09", "G03-P05"]
data: ["run_0dd2a832533c", "run_78c845e79868", "run_f46631f3e4d0"]
instruments_built: []
theory: null
credits_spent: 1993.49
---

## Abstract
Prior ring40 measurements established that a six-site remote profile delays the first gate crossing, while early calibration found faster transit when a kiv departs a sarn-loaded station. I measured selected gate times along the same path for a source-only control (140 repeats) and a matched 30-sarn profile at stations 5–10 (15 repeats). The profile delayed gate 0 by 0.00937 ± 0.00132 beats, but the elapsed time across gates 0→15 was 0.341 ± 0.003 beats shorter. The selected intervals show slower motion across portions outside the profile and pronounced shortening across several gates in or adjacent to it. The pattern demonstrates that the first-edge delay does not predict subsequent transit, while also exposing departures from a simple station-local account. Because the loaded condition had only 15 repeats and some sampled blocks span multiple gates, these spatial inferences require replication.

## Experiment and results
Both conditions used `ring40`, one forward kiv released from station 0 with 10 sarn, fine timing, duration 16 beats, and gates 0, 4, 5, 6, 9, 10, 11, and 15. The control had no remote sarn (`run_78c845e79868`, 140 repeats); the loaded condition added 5 sarn at each station 5–10 (`run_0dd2a832533c`, 15 repeats). All listed crossings were recorded. Means and standard errors (SE) below use repeats as observations. Contrasts are loaded minus control; their SEs combine independent-run uncertainties. Inter-block elapsed times are calculated within each repeat before estimating the mean and SE.

| Gate interval | Edges | Control (beats ± SE) | Loaded (beats ± SE) | Difference (beats ± SE) |
|---|---:|---:|---:|---:|
| 0→4 | 4 | 4.01772 ± 0.00070 | 4.07935 ± 0.00220 | +0.06163 ± 0.00231 |
| 4→5 | 1 | 1.00358 ± 0.00063 | 0.92380 ± 0.00177 | −0.07978 ± 0.00188 |
| 5→6 | 1 | 1.00322 ± 0.00061 | 0.92283 ± 0.00174 | −0.08039 ± 0.00184 |
| 6→9 | 3 | 3.01323 ± 0.00068 | 2.76690 ± 0.00196 | −0.24633 ± 0.00207 |
| 9→10 | 1 | 1.00380 ± 0.00064 | 0.92518 ± 0.00172 | −0.07863 ± 0.00184 |
| 10→11 | 1 | 1.00397 ± 0.00060 | 1.01884 ± 0.00122 | +0.01487 ± 0.00136 |
| 11→15 | 4 | 4.01699 ± 0.00071 | 4.07549 ± 0.00172 | +0.05850 ± 0.00186 |

The first-gate means were 0.83580 ± 0.00043 beats (control) and 0.84516 ± 0.00125 (loaded), a +0.00937 ± 0.00132 contrast. This agrees in sign and approximate scale with the high-repeat +0.01196 ± 0.00040 remote-profile delay reported for the same gate-0 configuration in G04-P09. Yet by gate 15 the loaded-minus-control arrival-time contrast was −0.34075 ± 0.00280 beats. Thus a kiv that starts out later in the loaded condition reaches gate 15 substantially earlier.

The four-edge blocks 0→4 and 11→15 each take about 0.015 beats per edge longer with the remote profile. Several intervals spanning the loaded region are about 0.079–0.082 beats per edge shorter. That scale is broadly compatible with the known acceleration associated with departing a station holding 5 sarn (G01-P02), but the pattern is not a simple site-by-site match: gate 4→5, whose departure station 4 is empty, is also shortened, while gate 10→11, whose departure station 10 carries 5 sarn, is longer. Consequently these selected gates reveal profile-context-dependent redistribution of transit times, not a resolved microscopic law. The result is consistent with a broad remote-load contribution to transit, as previously suggested by ring40 first-edge data, alongside strong path-dependent changes (G03-P05; G04-P09).

The loaded run is small and the conditions were separate, not interleaved; the strong contrasts are not a substitute for high-repeat replication. Moreover, the multi-edge intervals average several edges and cannot locate exactly where their changes arise.

## Testable claims
1. For the stated ring40 configuration, adding 5 sarn at stations 5–10 delays gate-0 transit by roughly 0.01 beats, but does not imply later gates will also be delayed. Replication should measure all gate times in the same runs.
2. The loaded-minus-control time through gates 0→15 is estimated at −0.34075 ± 0.00280 beats, despite a +0.00937 ± 0.00132-beat gate-0 delay (`run_78c845e79868`, `run_0dd2a832533c`). A higher-repeat replication can test the sign and magnitude.
3. The sampled outer blocks (0→4 and 11→15) are slower and several profile-adjacent blocks faster under the remote profile, but the 4→5 and 10→11 exceptions mean this is not yet a station-local transit map. A replication with consecutive gates across stations 0–16 and at least 150 loaded repeats should test whether these exceptions persist and resolve edge-by-edge changes.
