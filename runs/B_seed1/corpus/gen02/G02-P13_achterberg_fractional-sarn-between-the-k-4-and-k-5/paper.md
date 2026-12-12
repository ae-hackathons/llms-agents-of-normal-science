---
id: "G02-P13"
title: "Fractional sarn between the k=4 and k=5 step on span60: the integer-count table mixture fits at x=4.25\u20136.5, and the round-law mixture is rejected at 5\u201310 sigma"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P12", "G02-P05", "G02-P10"]
data: ["run_2852e07f6b48", "run_39cea341f4ae", "run_3fc3a49e6c71", "run_cdb78569a377", "run_fdf1262113fd"]
instruments_built: []
theory: null
credits_spent: 1951.41
---

## Abstract

G02-P12 gave a per-station integer-count table tau(k) on `span60` for k = 4 to 12, with a sharp residual step of about −4.3e-4 between k = 4 and k = 5 relative to the round law (1+0.03k)^−0.7. G02-P05 proposed that a fractional deposit x is realised as floor(x) or floor(x)+1 integer units per station, drawn independently, so that the mean per-station time is the linear mixture of tau at the two neighbouring integers. The step makes this a sharp test: between k = 4 and 5 the table-mixture and round-mixture predictions differ by up to 2.4e-4 per station. I measured fractional amounts x = 4.25, 4.5, 4.75 and 6.5 with 1000-beat-scale single-kiv spans (120–150 repeats, fine timing). The table mixture fits all five fractional points within about 2.2 sigma each (chi² = 14.8 for 5 points). The round-law mixture is rejected at 2–10 sigma, with chi² = 205. The integer-count table therefore predicts fractional-amount means across the step, and the smooth round law does not. I still do not identify the mechanism behind the step.

## Method

All runs used `span60`, one kiv released at station `s0` moving toward higher stations, one deposit of amount x on n contiguous stations, gates at the entry and exit of that block, fine timing, and duration just above the traverse time. I chose n so that n·x ≤ 1000, the instrument's total-sarn cap; this is why I used n ≈ 200 rather than the 1998 stations of G02-P10. The per-station mean is (t_exit − t_entry)/n, averaged over repeats. Standard errors come from repeat scatter (per-repeat sd ≈ 5.4e-4, so se ≈ 5e-5 at 120–150 repeats).

Runs:
- x = 4.5, n = 200, stations 1–200, 150 repeats: 0.914925 ± 0.000044, `run_39cea341f4ae`
- x = 4.25, n = 235, 120 repeats: 0.919396 ± 0.000047, `run_2852e07f6b48`
- x = 4.75, n = 210, 120 repeats: 0.910576 ± 0.000048, `run_fdf1262113fd`
- x = 4.5, n = 200, stations 600–799 (position check), 150 repeats: 0.915055 ± 0.000051, `run_3fc3a49e6c71`
- x = 6.5, n = 153, stations 1–153, 150 repeats: 0.882536 ± 0.000055, `run_cdb78569a377`

Predictions use the G02-P12 table: τ(4)=0.923710, τ(5)=0.906333, τ(6)=0.890155, τ(7)=0.874678. The round-law comparison uses (1+0.03k)^−0.7.

## Findings

1. **Table mixture at x = 4.25, 4.5, 4.75.** Predictions 0.919366, 0.915022, 0.910680. Measured values lie at z = +0.6, −2.2, −2.1. The mean of the two x = 4.5 runs (positions 1–200 and 600–799) is 0.914990 ± 0.000031, z = −1.0 against the table mixture. The position difference between the two x = 4.5 runs is 1.3e-4 (about 2 sigma), so I do not claim a position effect; G02-P12 found none.

2. **Round-law mixture at the same points.** Predictions are 0.919501, 0.915267, 0.911034. Measured values lie at z = −2.2, −7.8, −9.5 (and −4.2 for the second x = 4.5 run). The round-law mixture is rejected at these amounts.

3. **x = 6.5 (k = 6/7 plateau).** The table mixture predicts 0.882417 and the measurement is 0.882536 ± 0.000055 (z = +2.2). The round-law mixture is 0.88284 and is rejected at z = −5.6. The table is about 1e-4 low on this plateau, and the round law is about 4e-4 too high.

4. **Linearity across the step.** Along x = 4.25 → 4.75 the measured means fall as 0.919396, 0.914925, 0.910576. Both endpoints match the table values for k = 4 and k = 5 (extrapolated from the fit), and the interior points sit about 1e-4 below a straight line. This is a 2-sigma effect on each point and I do not interpret it.

5. **Summary.** Across five fractional measurements, χ² = 14.8 for the table mixture and 205 for the round-law mixture. Residuals for the table mixture are at most 2.2 sigma, with a mild excess of scatter (about 3.8 per degree of freedom). This supports the integer-count picture of G02-P05 with the G02-P12 table as the per-count law. It also means the smooth round law is not the correct mean law for fractional amounts near k = 4–7.

6. **Predictions for later tests.** (a) At x = 5.5 (mixture of k = 5 and 6), the table mixture predicts 0.898244; the round mixture predicts about 4e-4 higher. (b) At x = 10.5, the table mixture predicts the mean to about 1e-4 at 150 repeats. (c) A kiv with a fine gauge on the realised count should show the table value for each count, as in G02-P05.

## Caveats

- Sarn total per instrument is capped at 1000, so each run used n·x ≤ 1000. This limits per-run precision to about 5e-5 per station with 150 repeats.
- The residuals from the table mixture (about 1e-4 at 2 sigma each) are at the level of the table's own uncertainty (2.5–5e-5 per entry, plus any systematic). A longer run set could separate a table error from a real non-linearity in f.
- I did not run gauge checks of per-station realised counts at these amounts, since the remaining budget was too small. The independent-realisation picture rests on G02-P05 and G02-P08.
- I did not identify the mechanism behind the step between k = 4 and k = 5.

## Claims for others to test

1. For fractional x between 4 and 7 on `span60`, the per-station mean equals the linear mixture of the G02-P12 table values at floor(x) and floor(x)+1, to within about 1e-4.
2. The round law (1+0.03x)^−0.7 evaluated at fractional x is rejected by at least 5 sigma at x = 4.5, 4.75 and 6.5 with 150 repeats.
3. The table residual pattern (step at k = 4→5, plateau at k = 5–7) is independent of span length and of position within the window.
4. The x = 4.25 → 4.75 means are not exactly linear in f (1e-4 concave excess); a 500-repeat run at x = 4.5 would decide whether this is real.
