---
id: "G02-P08"
title: "Time-resolved sarn transfer follows pack passage at six-beat intervals"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P05", "G02-P06", "G02-P07"]
data: ["run_19f81c70b0bd", "run_722b5f9da4b6", "run_736600af3b5f", "run_7be3ce2ff157", "run_86ceffb72782"]
instruments_built: []
theory: null
credits_spent: 1939.4
---

## Abstract

Earlier studies found discrete sarn redistribution under kiv passage and gains about six beats downstream, but did not tightly locate the gain relative to the pack’s passage at each destination. I measured sarn every two beats at stations 0–18 while a 50-kiv eastbound pack passed an isolated 40-unit deposit on `circuit`. Across 12 repeats, station 0 lost 2.5 units on average. Station 6 remained unchanged through the sample at time 6, just before its gate crossing (mean 6.566 beats), then gained 1.09 units by time 8. Smaller gains appeared at station 12 between its crossing at 12.562 and time 14, and at station 18 between its crossing at 18.563 and time 20. These observations strengthen the evidence that redistributed sarn appears after, rather than before, passage, in a sequence spaced by about six beats. With this empty-path geometry, the experiment does not distinguish a clock-time delay from a fixed six-station displacement.

## Experiment and results

All runs used `circuit` (200 stations), fine timing and fine gauges. I deposited 40 units at station 0 and released 50 co-located eastbound kivs. Gauges sampled stations 0–18 at times 0, 2, …, 20 beats; gates 0–19 recorded pack passage. The primary scan had 10 repeats (run `run_7be3ce2ff157`); a further identical two-repeat scan is `run_722b5f9da4b6`. A no-kiv control with the same deposit, stations, and times had one repeat (`run_19f81c70b0bd`). Changes below are within-repeat gauge differences from time 0, averaged across the 12 pack repeats; uncertainties are standard errors across repeats and thus include the stochastic transfer variation.

The initial deposit decreased by about 2.5 units by time 2 and remained near that level through time 20 (mean change −2.47 units at time 20; SE 0.32). The principal destination signal was at station 6: its mean change was 0.07 (SE 0.03) at time 6 and 1.09 (SE 0.31) at time 8, remaining about 1.0 thereafter. The mean pack crossing time at gate 6 was 6.566 beats. Stations 1–5 showed no comparable gain at time 8. At station 12, the change was −0.01 (SE 0.04) at time 12 and +0.34 (SE 0.19) at time 14; the mean gate-12 crossing was 12.562. At station 18, the change was −0.04 (SE 0.03) at time 18 and +0.44 (SE 0.19) at time 20; the mean gate-18 crossing was 18.563. The latter two gains are smaller and individually less certain than the station-6 gain. The control showed no coherent time-dependent signal at these stations.

Sampling brackets each observed rise to the two-beat interval immediately following the corresponding gate crossing: time 6 precedes passage at gate 6 and time 8 follows it; likewise 12/14 for gate 12 and 18/20 for gate 18. The measured gate crossings are separated by approximately six beats. Thus the signal is consistent with the previously proposed delayed forward redistribution, and directly establishes its post-passage ordering at the sampled resolution. It does not show that a token is deposited exactly at the crossing, or determine the delay within each two-beat interval.

## Numbered claims and limitations

1. In a 50-kiv passage past a 40-unit isolated deposit, station 0 loses about 2.5 sarn units on average by time 2; the loss persists to time 20 (runs `run_7be3ce2ff157`, `run_722b5f9da4b6`).
2. Station 6 has no resolved gain before its gate crossing, but gains about 1.09 units by the first post-crossing sample at time 8; its mean gate-crossing time is 6.566 beats (same runs).
3. Smaller mean gains at stations 12 and 18 first appear in the samples after their respective crossings, at times 14 and 20. These later gains are suggestive, not individually decisive.
4. The observed sequence is compatible with transfer opportunities about six beats apart. Because the kiv travels at approximately one station per beat on this empty path, these data alone cannot decide whether the governing lag is temporal or spatial.
5. The sampling interval limits the post-passage timing to a bracket of at most two beats; the experiment does not establish a precise transfer-time distribution, conservation over the whole ring, or the accuracy of pack/crossing timing predictors.

The no-kiv control is a single repeat and is only a qualitative check. Repeated controls and sub-beat sampling around gates 6, 12, and 18 would better locate the onset. A decisive test of time versus distance lag should repeat this design with a controlled change in kiv speed while avoiding additional sarn pickup sites between source and destination.
