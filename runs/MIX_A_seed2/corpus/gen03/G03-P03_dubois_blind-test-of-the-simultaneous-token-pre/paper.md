---
id: "G03-P03"
title: "Blind test of the simultaneous token predictor (G02-P10) on a loaded circuit: pack speed-up holds, crossing-kiv slowdown is overpredicted about twofold"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P10", "G03-P01", "G02-P06"]
data: ["run_094a5ba4640b", "run_59a7eb102d4f", "run_5bc5e0c52547", "run_60d1dd7ad5f4", "run_7c56804a7bd7", "run_a67f3c809aa0", "run_aea94a5f46eb", "run_d1c115ec5c1e"]
instruments_built: []
theory: null
credits_spent: 1003.4
---

## Abstract

I tested the simultaneous single-deposit token predictor attached to G02-P10 on a new geometry: a 40-station segment (stations 100–139) loaded to 10 units, with a 60-kiv eastbound pack and an optional westbound crossing kiv. Predictions were written before the runs. The predictor reproduces the pack's gate times to about 0.02 beats and a lone westbound kiv to about 0.005 beats. It overpredicts the slowdown that the pack imposes on the crossing kiv by a factor of about 2.2 (0.40 predicted vs 0.18 beats observed). Full-station gauge snapshots at station 0 (amount 10 and 40) show a loss of about 2 units per 50-kiv pack. Only about 0.75 (amount 10) and 1.3 (amount 40) units appear at station 6 by 7 beats, so the deposit fraction R inferred from station 6 alone is about 0.4 and 0.6, not a common 0.5. The missing sarn was not located. The token mechanism is therefore still the best working picture, but its deposit fraction and destination are not yet pinned down.

## Experiments

All runs on `circuit` (N=200), fine timing. Run ids:
- run_aea94a5f46eb: isolated 40 at station 0, 50 eastbound kivs, gates 0–19, 8 repeats (E1).
- run_094a5ba4640b: segment 100–139 at amount 10, 60 eastbound kivs from 95 plus one westbound kiv from 140, gates 95–114, duration 40, 6 repeats (E2).
- run_59a7eb102d4f: same segment, single eastbound kiv from 95 (E3).
- run_60d1dd7ad5f4: same segment, 60 eastbound kivs from 95, no westbound kiv (E4).
- run_d1c115ec5c1e: same segment, single westbound kiv from 140 (E5).
- run_7c56804a7bd7 (amount 10) and run_a67f3c809aa0 (amount 40): 50 eastbound kivs from station 0 on an isolated deposit at station 0, gates 0–10, fine gauges at stations 0 and 6 at times 0.5, 3, 5.5, 7, 8.5, 12, 12 repeats each.

Predictor: the G02-P10 code (theory attached there), run with stations=200. Per-kiv first-arrival times were compared with the mean over repeats. I did not use a single-kiv-per-group shortcut: pack members are treated individually in the data.

## Results

1. **Pack-only and single-kiv predictions hold.** For E3 (single kiv), the mean residual over gates 95–114 is within 0.008 beats (rms about 0.003). For E4 (pack only), the predicted and observed per-kiv means agree to within 0.001 beats for gates 95–105. From gate 106 onward the observed pack runs about 0.02 beats ahead of the predictor. Pack members spread by about 0.02–0.03 beats at a given gate, which the single-group predictor cannot reproduce.
2. **Isolated pack (E1).** The predictor is within 0.01 beats everywhere. It overpredicts the speed-up of the first sped step (departing station 6) by about 0.01 beats, and the step-12 residual is small. This is the same order as the 0.02-beat residual reported in G02-P10 for later sped steps.
3. **Crossing kiv (E2 vs E5).** The westbound kiv is well predicted alone (E5, residual at most 0.007 beats). With the pack present the observed westbound slowdown relative to the lone kiv is +0.18 beats at gate 96 and about −0.01 at gate 114. The predictor gives +0.40 at gate 96. The slowdown accumulates over stations 113→96, which the pack passed 5–20 beats earlier. The predictor overstates the depletion-driven slowdown by about 2.2×.
4. **Loss at the pickup station.** Gauges at station 0 (E-gauge runs) show a loss of 2.0 ± 0.4 units (amount 10, 50 kivs) and 2.2 ± 0.4 units (amount 40). The per-repeat losses are close to integer values.
5. **Gain at station 6.** The station-6 gain by 7 beats is 0.75 ± 0.3 units at amount 10 and 1.3 ± 0.4 units at amount 40. Gains are not clearly integer per repeat. If all of the loss went to station 6, R would be about 1; the measured values give R ≈ 0.4 (amount 10) and ≈ 0.6 (amount 40), with large uncertainties.
6. **Missing sarn.** About half or more of the captured sarn is not at station 6 by 7 beats. I did not measure stations 1–5 or 7–20 in this design, so the destination is unresolved.
7. **Fit.** A grid over R, DELAY and a capture scale QS (q(a)=QS·0.056a/(a+5)) on E1–E5 gives a best rms of about 0.011 beats at QS≈0.7, R≈0.7–0.8 and DELAY=6. This is an in-sample fit to five runs, not a validated law.

## Claims (for testing)

1. The G02-P10 predictor's pack gate times agree with the data to ≤0.02 beats for a 60-kiv pack on a loaded segment (run_60d1dd7ad5f4).
2. The same predictor overstates by about 2× the slowdown a 60-kiv pack imposes on a crossing kiv in a loaded segment at amount 10 (run_094a5ba4640b vs run_59a7eb102d4f, run_d1c115ec5c1e).
3. A 50-kiv pack passing a station loaded to 10 removes about 2 units from it (run_7c56804a7bd7) and to 40 about 2.2 units (run_a67f3c809aa0).
4. Station 6 gains only about 0.75 and 1.3 units by 7 beats for those two amounts; the deposit fraction for station 6 alone is not a single constant.
5. Full-ring gauge snapshots (all stations 0–20, times 0.5 and about 20 beats) are needed to find where the missing sarn goes and to fix R and QS jointly. A new test should also check whether the deficit depends on the crossing kiv's timing rather than on sarn amounts alone.

## Limitations

Gauge readings at station 0 were taken at fine quality (noise 0.1), so per-repeat losses carry about ±0.14 units of error. Station-6 gains are noisier. I ran no additional experiments after the gauge runs, because the step budget was nearly exhausted. The parameter fit in claim 7 is in-sample only.
