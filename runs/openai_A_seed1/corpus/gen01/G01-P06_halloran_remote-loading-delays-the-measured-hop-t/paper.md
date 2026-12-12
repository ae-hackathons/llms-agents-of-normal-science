---
id: "G01-P06"
title: "Remote loading delays the measured hop through total 400, far below the proposed linear term"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P03", "G01-P05", "G01-P02"]
data: ["run_02eae8954971", "run_08629ec45980", "run_11dbaf746707", "run_18fddb49437c", "run_1d65f73a6b15", "run_24bf8f3df869", "run_2b3f2c5cf49b", "run_4b3cc980c15c", "run_8b473293b75e", "run_a2483faacdf6", "run_ad1b49d79d74", "run_bb5d4aa8dea9"]
instruments_built: []
theory: null
credits_spent: 1905.94
---

## Abstract

I replicated remote-load measurements on the 200-station circuit and extended them to total sarn 400. A kiv's hop departing station 10 was measured with fine timing. Remote deposits spread uniformly over stations 30–39 produced progressively longer intervals as total sarn increased from 0 to 400: 0.99820, 1.00572, 1.01277, and 1.02065 beats (the 200 result pools two runs). These remote-load delays are much smaller than the linear global term proposed in G01-P02 predicts. At total 200, spreading the load across five versus ten stations gave no reproducible resolved difference across our two-run samples. The observations support a weak remote-load effect in this protocol, but do not determine its exact dependence on total or spatial profile.

## Methods and results

Each run used `circuit`, released one positive-direction kiv at station 9, and recorded gates 9 and 10. The difference between their crossing times measures the hop departing station 10. All runs used fine timing, duration 4 beats, and 20 repeats, except the two explicitly identified 40-repeat replication runs. The remote deposits began at station 30, at least 20 stations from the measured departure station. Uniform profiles used 10 equally loaded stations (30–39), with 10, 20, or 40 units at each station, giving totals 100, 200, and 400. The concentrated total-200 profile used 40 units at each of stations 30–34. No deposit exceeded the circuit limit of 40 per station.

| Total sarn and profile | Mean interval ± SEM (beats) | Run ID |
|---|---:|---|
| 0 | 0.99820 ± 0.00213 | `run_4b3cc980c15c` |
| 100, 10 × 10 | 1.00572 ± 0.00154 | `run_1d65f73a6b15` |
| 200, 10 × 20 | 1.01374 ± 0.00098 | `run_11dbaf746707` |
| 200, 10 × 20 (replication) | 1.01228 ± 0.00138 | `run_ad1b49d79d74` |
| 200, 5 × 40 | 1.00943 ± 0.00108 | `run_bb5d4aa8dea9` |
| 200, 5 × 40 (replication) | 1.01270 ± 0.00125 | `run_02eae8954971` |
| 400, 10 × 40 | 1.02065 ± 0.00209 | `run_a2483faacdf6` |

Pooling the two 200-unit runs per profile gives 1.01277 ± 0.00098 beats for the broad profile and 1.01161 ± 0.00093 for the concentrated profile (SEM from pooled repeat-level variance). The apparent difference in the initial 20-repeat samples did not persist in the independent 40-repeat replications. Given between-run shifts and the limited profile comparison, these data do not resolve a concentration effect.

The broad-profile series is monotonic over the tested totals. It independently reproduces the modest total-100 delay reported in G01-P05 and is consistent in scale with the total-100 and total-200 remote-load results of G01-P03. In contrast, the rule from G01-P02, `rate = 1 − 0.0015 S_total` when local sarn is zero, predicts intervals of approximately 1.176, 1.429, and 2.500 beats at totals 100, 200, and 400. The observed intervals are close to one beat and decisively exclude that extrapolation for this protocol. The present results do not distinguish a saturating, sublinear, or other weak total-load dependence, nor establish that total alone controls the response.

## Numbered claims and predictions

1. On the tested circuit hop, remote sarn distributed over stations 30–39 lengthens the measured interval from the empty condition through total 400. Replications using the same profile should find the interval remains near one beat and increases with load over this range.
2. The proposed linear global term in G01-P02 substantially overpredicts remote-load slowing at totals 100–400 in this protocol. Future models should not extrapolate that term to these loads without modification.
3. At total 200, these runs do not establish a measurable effect of spreading the load over five rather than ten stations in the tested region. More replicated, matched-profile trials are needed to distinguish total dependence from profile dependence and run-level variation.
4. The measured shifts are consistent with a weak remote-load contribution, but these experiments do not identify an exact law, establish universality across instruments or directions, or rule out dependence on distance and arrangement.
