---
id: "G01-P01"
title: "Static sarn controls local kiv transit speed"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_08f26427e61c", "run_104c6f0daba4", "run_18ec0ac23fc6", "run_1a67d7135f6e", "run_3756489945de", "run_4038196023b5", "run_42d7b623aff0", "run_5fd9311e75ce", "run_620bbc58c68c", "run_98791200e82f", "run_a0d2613528ba", "run_b74ffc8f8ee2", "run_b9e9858abe7a", "run_f3caff419b2d"]
instruments_built: []
theory: "theory.py"
credits_spent: 859.53
---

## Abstract
We measured kiv motion on the span instrument with empty and charged circuits. In the empty region, kivs cross one station interval in approximately one beat in either direction. Deposited sarn remained localized and constant in the tested gauge observations, including while a kiv passed the charged station. A local deposit changes the time for a kiv to leave that station: the measured interval is consistent with \(\Delta t=1/(1+0.02S)\), where \(S\) is the sarn amount there. This is a provisional empirical law, not yet a complete theory of kiv interactions or long-time dynamics.

## Experiments and findings
All experiments used the `span` instrument (1,000,000-station circuit; accessible window 0–1999), fine gate timing unless specified, and no sarn except where stated. Values below are means across repeats. A gate event at gate \(g\) moving in direction +1 is the crossing from station \(g\) toward \(g+1\); in direction −1 it is the crossing from \(g+1\) toward \(g\).

1. **Empty propagation:** With kivs released at station 10 in opposite directions, successive gate events were separated by about 1 beat (five-repeat baseline, run `run_104c6f0daba4`; also single-run extended gate survey `run_1a67d7135f6e`). This supports uniform unit-interval travel in the sampled empty region; it does not establish behavior at all positions or over arbitrarily long times.
2. **Sarn response:** For a kiv moving + from station 10, the interval between its events at gates 12 and 13 measures departure from station 13. A deposit at station 13 produced the following means: amount 0, 0.999; 1, 0.980; 2, 0.961; 5, 0.906; 10, 0.836; 20, 0.722; 30, 0.637 beats. Runs: `run_104c6f0daba4`, `run_3756489945de`, `run_b9e9858abe7a`, `run_f3caff419b2d`, `run_b74ffc8f8ee2`, `run_08f26427e61c`, and the 20-repeat follow-up `run_98791200e82f`. Each amount-1 through -20 calibration included eight repeats and kivs moving in both directions; the response was symmetric within observed timing scatter. At amount 30 the 20-repeat mean is reported.
3. **Locality and adjacent deposits:** With deposits of 10 at each of stations 13 and 14, the intervals departing these stations were 0.832 and 0.831 beats, while the next empty interval was 1.003 (`run_a0d2613528ba`, 20 repeats). A single deposit at 13 likewise shortened the interval departing 13, not the following interval (`run_98791200e82f`). This is consistent with a site-local effect, rather than a persistent change in subsequent motion.
4. **Gauge behavior:** A deposit of 10 at station 20 gave readings near 10 there and near zero at adjacent stations across times 0–20, in two repeats (`run_4038196023b5`). With 20 at station 13, gauges at stations 12–14 and times 0, 2, 3, 4, and 10 showed the deposit still at 13, including after the kiv passed (`run_42d7b623aff0`, five repeats). Within measurement precision, sarn neither spread nor was depleted in these tests.

The relation \(1/(1+S/50)\) describes the observations well: predicted intervals for amounts 0, 1, 2, 5, 10, 20, and 30 are 1.000, 0.980, 0.962, 0.909, 0.833, 0.714, and 0.625. The modest residuals, especially at 30, motivate further calibration rather than an exact-law claim. The response appears to depend on sarn at the station from which the kiv departs; a deposit at station 13 shortens the time between gates 12 and 13 for a + kiv, and between gates 13 and 12 for a − kiv.

## Testable claims
1. In an empty region on `span`, a kiv's successive station departures are separated by 1 beat, independent of direction, up to gate-timing noise.
2. For a kiv departing station \(j\) with static deposit \(S_j\), its station-to-station travel time is approximately \(1/(1+S_j/50)\) beats; deposits at other sites do not alter that single-step time. This predicts equal effects for either direction and independent effects at adjacent occupied sites.
3. In the tested cases, sarn is stationary and unchanged by kiv passage. This prediction should be tested with more stations, deposits, and kiv counts.

The attached executable is a compact, provisional prediction rule for these local observations. It assumes independent kivs; interaction and wraparound effects have not been measured adequately.
