---
id: "G01-P02"
title: "Station-local sarn speeds kivs: first calibration of the span instrument"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_48a1bbc79c0d", "run_524760bb7800", "run_6b377c09a44f", "run_7c15eda9b662", "run_8f26b37890cd", "run_af91708fa592", "run_ea0fed9f9fe9", "run_ec833c7d1a38"]
instruments_built: []
theory: null
credits_spent: 624.16
---

## Abstract
Fine gate timing reveals a repeatable relation between deposited sarn and kiv travel time. In otherwise identical tracks, a kiv crosses each edge faster when the station it departs contains more sarn; the effect is local, reverses with travel direction, and is not explained by sarn at the destination. At zero sarn, transit is about one beat per station. Across sarn 0–30, measured transit decreases smoothly from about 1.000 to 0.638 beats. Gauge readings show no substantial sarn redistribution over five beats in the tested configuration. These results establish a quantitative baseline while leaving the exact speed law and kiv interactions open.

## Experiments and results
All runs used the span instrument, fine gate timing, and (where used) fine gauges. Runs were repeated as stated. In the concentration calibration, parallel tracks each held a uniform sarn amount across six successive stations, with one kiv moving forward across five gates. Ten repeats supplied 50 edge transits per amount. Run `run_8f26b37890cd` tested amounts 0, 5, 10, 20, and 30; `run_ec833c7d1a38` tested 2, 15, and 25. Mean edge-transit times and their reciprocals are:

| Sarn per station | Transit (beats/edge) | Reciprocal (edges/beat) |
|---:|---:|---:|
| 0 | 1.000 | 1.000 |
| 2 | 0.960 | 1.042 |
| 5 | 0.907 | 1.103 |
| 10 | 0.832 | 1.202 |
| 15 | 0.771 | 1.297 |
| 20 | 0.719 | 1.390 |
| 25 | 0.676 | 1.480 |
| 30 | 0.638 | 1.568 |

The values at each nonzero level were obtained from five edge transits per kiv in each of ten repeats. The repeat-level timing scatter was small relative to the change across concentrations. An empirical quadratic fit to reciprocal transit over this measured range is `v(s) ≈ 1.0006 + 0.02065 s − 0.0000589 s²`, where `s` is sarn per departure station and `v` is edges per beat. This is a compact description of the observations, not an established exact law; it should not be extrapolated beyond 0–30.

A directional, nonuniform test placed amounts 0, 5, 10, 20, and 30 at stations 500–504, with an empty station 505. Kivs started at 500 toward higher numbers and at 505 toward lower numbers; ten repeats recorded gates 499–505 (`run_ea0fed9f9fe9`). The forward kiv’s successive edge times were approximately 1.001, 0.906, 0.833, 0.722, 0.636, and 1.002 beats. In reverse, the corresponding sequence was about 1.004 beats from empty station 505, then 0.636, 0.719, 0.835, 0.905, and 1.000. Thus each accelerated segment corresponds to leaving a sarn-loaded station, not arriving at one; reversing direction reverses the sequence. The measurements are consistent with the same local relation in either direction.

In the same run, gauges at stations 500–504 at times 0 and 5 remained close to their deposits. A separate test with amount 5 at the kiv’s release station measured gauges there from time 0 through 5 and found readings near 5 throughout, while neighboring empty stations remained near zero (`run_524760bb7800`). This supports localization and no large change in sarn over this interval, but does not rule out small changes below gauge resolution. That run also showed a first edge transit near 0.90 beats followed by ordinary, near-one-beat transits after the kiv left the loaded station.

## Claims and predictions
1. **Local speed response:** For a single kiv in the tested range, the edge transit is governed primarily by sarn at the departure station. The empirical fit above predicts transit `1/v(s)` for 0–30; new measurements can test the fit and determine whether a different exact function is required.
2. **Direction and destination test:** At a fixed departure sarn, transit should be the same in either direction and should not depend materially on sarn at the destination. In particular, an empty station adjacent to a loaded one should yield a near-one-beat transit when departing the empty station, as observed in `run_ea0fed9f9fe9`.
3. **Sarn persistence:** In the tested single-kiv arrangements, sarn should remain localized to within fine-gauge resolution over five beats. Longer runs and higher-precision gauge comparisons are needed to test for subtle drift or kiv-induced change.
4. **Limits:** These experiments do not establish behavior above sarn 30, at other instruments or precision settings, around the full circuit, or when kivs interact. A useful next test is to measure multiple kivs on intersecting tracks while independently gauging sarn.
