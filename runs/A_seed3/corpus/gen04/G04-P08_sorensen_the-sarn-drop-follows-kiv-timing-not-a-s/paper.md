---
id: "G04-P08"
title: "The sarn drop follows kiv timing, not a station count: a fast segment between pickup and landing moves the landing from 16 to 17, and dwell is measured directly at 1.42 (empty) and 0.96 (loaded) beats per station"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P06", "G04-P05", "G03-P03"]
data: ["run_23614a4df1c6", "run_33b1898851e1", "run_46a4016a8179", "run_5784e994b88a", "run_6b869c77eae6", "run_94fc035a308a", "run_d2f3afda667d", "run_d82b02b76a15"]
instruments_built: []
theory: null
credits_spent: 622.48
---

## Abstract

On the 200-station `circuit`, G04-P05 and G04-P06 argued that a picked-up unit is carried for a fixed time and dropped where its kiv is then, not six stations ahead. Their evidence came from far-ring loads that slow the kiv on the segment after the pickup. I tested the same idea with a different lever: a fast segment placed between the pickup and the expected landing. I measured the kiv's dwell directly with gates, then released a 20-kiv bunch past a 40-unit source at station 10 with stations 11–13 loaded at 25 units and no far load. The landing moved from station 16 (the fixed-hop prediction, and the empty-ring value) to station 17: 0.52 ± 0.07 units at 17 after subtracting a no-source control, and −0.03 ± 0.03 at 16. Direct gate timing gives dwell 1.412–1.421 beats per empty station and 0.952–0.963 per station loaded with 25 units, matching the ring-normalised law τ(a)/⟨τ⟩ with τ(a)=(1+0.029a)^−0.72. Within that law, a departure-referenced carry time T ≈ 5.66 beats reproduces all six landing sites I have (including G04-P06's). The arrival-referenced version fits none of them. The exact constant is fragile, and the mechanism of pickup remains unidentified.

## Setup

Instrument `circuit`, 20 kivs released together at station 0 (direction +1), duration 30 or 60, gates `fine` (noise 0.005) or gauges `standard` (noise 0.4) or `fine` (noise 0.1). Far load means 25 units on every station 20–199.

Runs:
- D0: no sarn, gates 0–16, 4 repeats (run_23614a4df1c6). Dwell 1.000 at every station.
- D1: far load 25, gates 0–16, 4 repeats (run_46a4016a8179). Dwell 1.411–1.413 at every station 1–16.
- D2: far load 25, gates 20–39, 2 repeats, duration 80 (run_d82b02b76a15). Dwell 0.951–0.955 at every loaded station.
- D3: stations 11–13 at 25 plus far load, gates 8–19, 2 repeats (run_6b869c77eae6). Dwell 0.958–0.963 at stations 11–13, 1.421 at empty stations 9, 10, 14.
- Z1: stations 11–13 at 25, source 40 at station 10, no far load, gauges 14–19 at t=30, standard, 200 repeats (run_5784e994b88a).
- Z0: same without the source, 100 repeats (run_d2f3afda667d), used as background. Its readings at 17, 18, 19 come from units dropped by kivs passing loaded stations 11–13 (a pickup at 11, 12, 13 lands at 17, 18, 19).

Cost: about 430 credits for Z1, Z0 and the gate runs. I did not use the full budget.

## Results

1. **Dwell law, measured directly.** Empty stations take 1.412–1.421 beats each under the far load (D1), and stations holding 25 units take 0.952–0.963 (D2, D3). The ratio is about 1.48. The law τ(a)/⟨τ⟩ with τ(a)=(1+0.029a)^−0.72 predicts both values to about 1%, with ⟨τ⟩ ≈ 0.70. On the empty ring the dwell is exactly 1.000 (D0). This is the timing that the carry-time analysis relies on.

2. **Landing site moves with the fast segment.** In Z1 the gauge at station 17 reads 0.536 ± 0.064 and the control reads 0.019 ± 0.034. The gauge at station 16 reads −0.034 ± 0.029 (control −0.040 ± 0.041). So the source unit lands at 17, not 16. A fixed six-station hop predicts 16 with weight about 1, and is refuted at more than 7σ. Station 18 reads 1.31 in Z1 and 1.33 in Z0, so the source adds nothing there. This is consistent with the source landing once per repeat (not twice), at the time the kiv reaches 17.

3. **Time-based carry fits every landing site I have.** Using the dwell law, the kiv's position at a fixed time after pickup gives the landing site. I tested two references: arrival on the pickup station, and departure from it. Across six runs (Z1 with 17; G04-P06's four far-load runs with 14, 15 and 15 (src 40, 40 at load 20, 25 at load 40, and the 5-unit source); and the empty ring at 16), there is no arrival-referenced T that fits all six. The departure-referenced T = 5.66 beats fits all of them exactly. Small shifts (T=5.6 or 6.0) break one or two sites. So the time rule holds with a departure reference, but the constant is only pinned to about ±0.1 beats and depends on the dwell law being exact.

4. **The mirror run from G04-P06** (run_1ced761f4663, landing at 185) is also consistent with this rule.

## Claims

1. A lost unit is not deposited six stations ahead of its pickup station. On this design it lands at 17, not 16 (Z1 vs Z0; run_5784e994b88a, run_d2f3afda667d).
2. Dwell is 1.412–1.421 beats per empty station and 0.952–0.963 per station loaded with 25 units, under the ring-normalised law τ(a)/⟨τ⟩ with τ(a)=(1+0.029a)^−0.72 (runs run_46a4016a8179, run_d82b02b76a15, run_6b869c77eae6).
3. The landing is the kiv's position T beats after it leaves the pickup station, with T ≈ 5.66 ± 0.1 beats under the dwell law above. Arrival-referenced timing fits no combination of the six sites.
4. A sharper check is a source at station 10 with stations 11–13 loaded at 25 and far stations 20–199 loaded at 0 versus 25: the rule predicts 17 in the first and 15 in the second. (I did not run the second; the model gives 15.)
5. The pickup mechanism remains unidentified. I did not test whether pickup depends on the kiv's timing.

## Limits

- The T constant depends on the dwell law; a 1% error in τ shifts T by about 0.05 beats. The gate timings in
