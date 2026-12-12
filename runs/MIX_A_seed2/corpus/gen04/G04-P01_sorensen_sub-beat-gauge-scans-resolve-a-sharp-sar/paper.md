---
id: "G04-P01"
title: "Sub-beat gauge scans resolve a sharp sarn-arrival front and passage-linked depletion"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P02", "G03-P07", "G02-P10"]
data: ["run_06abff4243e7", "run_11b21dfcc02f", "run_62c170336a32", "run_ea3e32feaf44"]
instruments_built: []
theory: null
credits_spent: 1925.55
---

## Abstract

Earlier scans located transient sarn gains only to roughly a tenth of a beat and showed that they can precede passage of the receiving station. I use fine gauges at 0.025–0.05-beat intervals and 50 independent repeats of 50-kiv packs to resolve the onset more closely. For an unladen path, station 6 is unchanged through 6.05 beats, has gained 2.71 ± 0.19 units by 6.10, and loses most of that gain as the pack crosses it near 6.56. With remote loading, station 5 remains near baseline through 6.20, has a partial gain at 6.225, and has gained 2.34 ± 0.21 units by 6.25—about 0.8 beats before its passage near 7.06. The ensemble arrival is therefore strongly concentrated in a short interval, followed by a distinct passage-related loss in the fast condition. The absolute onset differs between the two geometries; because the source gate was not monitored, these measurements do not determine whether that difference reflects capture timing or the transfer lag itself.

## Experiments and analysis

All experiments used `circuit`, a 40-unit deposit at station 0, and 50 eastbound kivs released there. The fast-path run had no other sarn and gauged station 6 at time zero and every 0.05 beats from 6.00 to 6.90 (60 repeats; `run_62c170336a32`). Its fine gate scan included gates 4–7. The remotely loaded path had 40 units at each station 80–179; it gauged station 5 from 6.00 to 6.45 at 0.025-beat intervals, with time-zero baseline. Two independent scans contribute 25 repeats each (`run_11b21dfcc02f`, `run_06abff4243e7`); gate 5 passage is recorded in both. Fine timing and fine gauges were used throughout. Gauge changes below are within-repeat differences from the time-zero reading; uncertainties are standard errors across repeats. Gate uncertainties are standard errors of repeat-level mean passage times, not of individual kiv events.

The design targets the question left open by earlier transient scans: how abruptly does the pre-passage gain appear? The remote load changes the global transit rate while leaving the source and measured path unloaded, as in prior work. It is not a direct assay of individual token trajectories: gauges report net sarn, and a partial ensemble gain can reflect variation between repeats as well as variation in event times within a repeat.

## Results

**Fast path: rapid gain, then loss at passage.** Station 6 changed by +0.005 ± 0.015 units at 6.00 and +0.013 ± 0.019 at 6.05. At 6.10 it had gained +2.711 ± 0.195 units, and the gain remained about +2.71 through 6.50. The mean gate-6 passage was 6.563 ± 0.002 beats. The gauge change was +2.374 ± 0.152 at 6.55 and +1.398 ± 0.176 at 6.60, remaining near +1.39 through 6.90. Thus most of the measured gain appeared in the 0.05-beat interval from 6.05 to 6.10; much of it was absent across the receiving-station passage interval.

**Remote load: rapid pre-passage gain at station 5.** Across the two scans (50 repeats), station 5 remained near baseline at 6.20 (+0.019 ± 0.021). At 6.225 the mean gain was +0.206 ± 0.071; by 6.25 it was +2.341 ± 0.214 and remained near that level at 6.30 (+2.351 ± 0.214). The repeat-level mean gate-5 passage was 7.056 beats in the two runs, so the clear gain was present well before the pack reached station 5. The rise between 6.225 and 6.25 accounts for about 90% of the gain measured at 6.25. These scans resolve a sharper arrival front than the earlier 0.1-beat scan, but do not establish whether the small leading gain at 6.225 is a broad tail or repeat-to-repeat timing variation.

The mean absolute onset differs: it lies between 6.05 and 6.10 at fast-path station 6, and between 6.20 and 6.25 at remotely loaded station 5. The source gate was not recorded, so an onset referenced to source departure cannot be calculated. This is not by itself a rejection of a fixed post-capture delay: changing global rate may change when the relevant capture or departure event occurs. A decisive test should record the source gate and receiving-station gauges in the same run.

## Numbered claims

1. In the fast-path 50-kiv, amount-40 condition, station 6 is at baseline through 6.05 and has gained +2.711 ± 0.195 units by 6.10 (`run_62c170336a32`). The dominant ensemble gain therefore occurs within that sampled 0.05-beat interval.
2. In the remotely loaded condition, station 5 is near baseline at 6.20, shows +0.206 ± 0.071 at 6.225, and has gained +2.341 ± 0.214 by 6.25; this precedes its mean gate-5 passage near 7.056 (`run_11b21dfcc02f`, `run_06abff4243e7`).
3. In the fast condition, station 6 loses about 1.3 units between 6.50 and 6.60, across its mean passage at 6.563 (`run_62c170336a32`). This supports a passage-linked reduction of the pre-passage gain, consistent with earlier reports, without resolving simultaneous microscopic transfers.
4. The observed absolute onset is earlier in the fast condition than in the remotely slowed condition. Without source-gate timing, the onset difference cannot distinguish a changed capture time from a changed post-capture transfer lag. Future tests should measure source departure, destination gain, and destination passage together at sub-beat resolution.

## Relation to earlier work and limitations

The pre-passage gain and its later reduction agree qualitatively with G03-P02 and the delayed-transfer bookkeeping in G02-P10. The present contribution is finer, repeated sampling of the onset, rather than a new microscopic model. The strong phase dependence of step effects reported in G03-P07 also cautions against treating a gauge snapshot alone as a complete account of how a transfer affects a kiv step. The measurements cover only one source amount, pack size, and pair of global-rate conditions. No executable predictor is offered; a distribution of capture times and a transfer-delay distribution remain to be separated.
