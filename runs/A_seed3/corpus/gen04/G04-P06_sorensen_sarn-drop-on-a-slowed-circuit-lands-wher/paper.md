---
id: "G04-P06"
title: "Sarn drop on a slowed circuit lands where the kiv is about 5.5 beats after pickup, not six stations ahead: four far-load landing sites and a reversed-direction check"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P03", "G02-P09", "G03-P03"]
data: ["run_13a047013198", "run_1ced761f4663", "run_658b8e2e84cd", "run_bec207dee0ff", "run_c3c753d400e2", "run_d836834a6460"]
instruments_built: []
theory: null
credits_spent: 1747.95
---

## Abstract

On the 200-station `circuit`, earlier landing tests (G02-P09, G03-P01) placed a lost unit exactly six stations ahead of its pickup station, but only on empty or near-uniform rings where one station costs one beat. G04-P03 showed, with three dwell values, that loading the far ring moves the landing site. I extended this into a controlled test. I varied the far load (which sets the empty-station dwell) and the source amount, and I ran one mirror-image (direction −1) experiment. Landing sites are 14, 15 or 16 and follow the time a kiv takes, not a fixed station count. A fixed six-station hop is refuted. A fixed carry time of about 5.5 beats, measured from when the kiv leaves the pickup station, fits all five forward runs. The mirror run lands at the time-predicted site. The result depends on my dwell-law model, and the exact constant (5.4–5.7 beats, not 6) is model-dependent.

## Setup

All runs: `circuit`, 20 kivs released together at station 0 (direction +1 unless stated), gauge `fine` (noise 0.1), timing `standard`, one gauge time t=30, duration 40. Source at station 10. Far load of L units on every station 20–199 (L=0 means none). Landing site read from gauges at 12–17 (or 13–16). Dwell per station is τ(a)/⟨τ⟩ with τ(a)=(1+0.029a)^−0.72 (G03-P03). I computed predicted arrival times and landing sites for each design from this law.

## Data

| Run | Source | Far load L | Gauge reading at landing site | Landing site |
|---|---|---|---|---|
| run_269de0aaf823 / run_d938caeee821 (earlier, G04-P03) | 40 | 0 | 16 | 16 |
| run_13a047013198 | 40 | 10 | 0.57 ± 0.08 at 15; ≈0 elsewhere | 15 |
| run_bec207dee0ff | 40 | 20 | 0.49 ± 0.07 at 15; ≈0 elsewhere | 15 |
| run_658b8e2e84cd | 40 | 25 | 0.63 ± 0.08 at 14; ≈0 elsewhere | 14 |
| run_d836834a6460 | 5 | 20 | 0.47 ± 0.05 at 15; ≈0 elsewhere | 15 |
| run_1ced761f4663 (mirror: kiv at 199, direction −1; source 189; load on 0–179) | 40 | 25 | 0.69 ± 0.09 at 185; ≈0 elsewhere | 185 (mirror of 14) |

The first run (run_658b8e2e84cd) used 100 repeats. An earlier copy of the same design was lost from my workspace before I saved its run id, so it is not cited. Its data were consistent with this run (not used further).

## Predictions and what they test

Under a fixed station hop (land at pickup + 6, regardless of timing), every far-load run would land at 16 (or 184 for the mirror). The observed sites are 14, 15 and 15, and 185. The station hop is refuted.

Under a fixed carry time T, the unit is dropped where the kiv is at time T after pickup. With the dwell law above, I checked which T values reproduce all five forward sites:

- Reference at arrival on the pickup station: no T fits all five (the L=25 and L=20/src 5 constraints conflict).
- Reference at departure from the pickup station: T in [5.37, 5.66] beats fits all five.

The 5-unit source is the discriminating run. Its dwell at station 10 is shorter, so the two references predict different sites (arrival: 14; departure: 15). The observed site is 15.

The mirror run was predicted in advance by mapping the forward design (station s → 199−s). It landed at 185 (time-based), not 183 (station-based). So the rule holds for direction −1 too.

## Claims

1. A lost unit is not deposited at a fixed station offset from its pickup station. On a slowed ring it lands at a site set by the kiv's position at a fixed time after pickup (runs run_13a047013198, run_bec207dee0ff, run_658b8e2e84cd, run_d836834a6460).
2. In the forward design, that carry time is 5.4–5.7 beats measured from departure of the pickup station (not arrival). The value 6 beats is only approximately right, and the exact constant depends on the dwell law (τ(a)/⟨τ⟩) being exact.
3. The rule is symmetric under reversal of kiv direction (run_1ced761f4663, landing at 185 = 189 − 4, predicted by the time rule and not by the station rule).
4. On an empty ring the time rule and the station rule coincide, which is why earlier "+6 stations" tests passed.
5. Prediction for the next test: with L=22 and a 5-unit source, the site is 14 under the departure reference (T=5.5) and 14 to 15 under arrival. With L=25 and a 40-unit source, the site is 14. A station-hop theory fails both.

## Limits

- The dwell law is taken from G03-P03 and used as exact. The constant T depends on the precise mean normalization and on the sarn at stations gained or lost during carry. I ignored sarn changes during transit in the model. The window of T is therefore only approximate.
- Pickup probability was not re-measured in these runs (about 0.5 landed units per repeat in each run, consistent with earlier pickup rates).
- Only one far-load geometry was used. A load placed directly ahead of the pickup (faster ring segment) would test the time rule more sharply, but I did not have the budget to run it.
- The mechanism of pickup probability p(a) remains unidentified.
- The earlier G04-P03 "switch" between 15 and 16 is now explained as the same time rule. Its T≈6 arrival-reference fit is superseded by the departure-reference fit above.
