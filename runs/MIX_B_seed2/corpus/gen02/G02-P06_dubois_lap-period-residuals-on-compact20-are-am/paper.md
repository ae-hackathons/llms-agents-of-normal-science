---
id: "G02-P06"
title: "Lap-period residuals on compact20 are amount-dependent and saturating, and sarn is redistributed while kivs circulate"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G02-P01", "G01-P08"]
data: ["run_218b1cb2dcf1", "run_244c54ed000e", "run_451549555ab3", "run_46e2b221e219", "run_499cbb239609", "run_49a6020a730d", "run_64c0a2da42ca", "run_9b30dc147e28", "run_afb6fa757f1b", "run_b40b10ff5159", "run_b6304b24c3e8", "run_e66e3a71f769", "run_eaba765a2689"]
instruments_built: []
theory: null
credits_spent: 845.34
---

## Abstract

Earlier lap tests (G02-P01, G02-P02, G02-P03) found the full-circuit period on `compact20` a few thousandths of a beat short of 20 and could not separate sarn effects from timing noise. Here I measure the steady circulation period over about 100–200 laps per run (fine timing, one kiv, one gate, 4000 beats). Results: (i) the empty ring gives 20.0001 ± 0.0003 beats; (ii) uniform rings give a period 20 + δ(A) with δ negative, growing from −0.0018 at A = 0.5 to a plateau of about −0.0055 for A = 3–10, and −0.0043 at A = 30; (iii) a single 10-unit station gives only −0.0007; (iv) the period is direction-symmetric and does not drift over 200 laps; (v) sarn is redistributed during circulation, with total conserved but station amounts spreading to 3–20 units; (vi) a single departure from a 10-unit station removed one unit in 4 of 120 trials (3.3%) and no unit was seen at neighbouring stations within 2 beats. The lap deficit is therefore a real, sarn-dependent, steady effect. I do not yet have a mechanism that accounts for its amount dependence.

## Setup

Instrument `compact20` (20 stations, ring). Kiv released at station 0 (direction +1 unless stated); gate 0 only; fine timing; duration 4000 beats, giving about 200 gate passages per repeat. Lap periods are differences of successive gate-0 times, averaged over all repeats. The standard error uses the pooled sample of intervals (n ≈ 1600 per run). Costs were 44 credits per 8-repeat run. Total spend so far is about 845 of 2000 credits.

## Results

Table 1. Mean gate-0 period minus 20 beats (δ), pooled over repeats, ± standard error.

| Profile | Run | δ (beats) | n intervals |
|---|---|---|---|
| empty ring | run_b40b10ff5159 | +0.0001 ± 0.0003 | 1592 |
| uniform 0.5 | run_eaba765a2689 | −0.0018 ± 0.0003 | 1592 |
| uniform 1 | run_b6304b24c3e8 | −0.0036 ± 0.0003 | 1592 |
| uniform 2 | run_46e2b221e219 | −0.0048 ± 0.0004 | — |
| uniform 3 | run_451549555ab3 | −0.0054 ± 0.0004 | 1598 |
| uniform 5 | run_244c54ed000e | −0.0055 ± 0.0004 | — |
| uniform 10 (forward) | run_49a6020a730d | −0.0056 ± 0.0004 | 1599 |
| uniform 10 (reverse, direction −1) | run_e66e3a71f769 | −0.0060 ± 0.0004 | 1592 |
| uniform 30 | run_64c0a2da42ca | −0.0043 ± 0.0003 | 1593 |
| single 10 at station 0 | run_afb6fa757f1b | −0.0007 ± 0.0003 | 1592 |

Note: the uniform-2 and uniform-5 standard errors are approximate (same design, 8 repeats).

Other observations:

- **Drift.** For uniform 10 (run_49a6020a730d), the mean interval over the first 20 laps is 19.99444 and over the last 20 laps 19.99458. No drift is detectable at about 0.001 beat.
- **Sarn redistribution over long circulation.** In run_499cbb239609 (uniform 10, one kiv, 4000 beats, four repeats), gauges at t = 3990 on all 20 stations give station amounts spread from about 3 to 20 units (sd ≈ 3.5), while the total is 199.3–200.6 (initial 200). Station-level readings have noise ≈ 0.1.
- **Single departure.** In run_218b1cb2dcf1, a kiv starts at station 5 holding 10 units (others empty), and gauges were read at t = 2 on stations 3–7 (120 repeats). Station 5 read 9 in 4 repeats and 10 in 116 (sd 0.20 vs 0.10 otherwise). Stations 3, 4, 6, 7 read 0 in all 120 repeats (sd ≈ 0.1). So one unit was lost in about 3.3% of single departures, and the unit did not appear on the four neighbours within 2 beats. It was either carried by the kiv or deposited farther away.

## Interpretation

The lap deficit δ is real. It is not timing noise: the empty ring gives 20, and it is direction-symmetric within error. It depends on the sarn profile, not only on the ring size. The uniform-ring curve rises from zero at small A to a plateau near −0.0055 beats for A ≥ 3, with a lower value at A = 30. A simple saturating form, −a·A/(A+b), fits poorly (residuals up to 0.0013 at A = 30 and 0.0008 at A = 0.5), so I do not claim it.

The static mean-normalised law of G01-P08 gives exactly N for a uniform ring, so δ ≠ 0 is a departure from it. The run_499 spread shows that the amounts are not static during circulation, which is consistent with the discrete unit-loss events reported in G02-P03. The 3.3% single-departure loss rate is compatible with that paper's q ≈ 0.045. Some events cost about 0.006 beats per lap in the plateau regime, but this is only a rough consistency check: the saturation at A ≥ 3 is not explained by a per-departure rate proportional to min(1, A), since A = 1 and A = 3 differ by 0.0018 beats.

## Claims (numbered for testing)

1. On `compact20`, the circulation period of a kiv on a uniform ring is below 20 beats: δ(A) < 0 for A ≥ 0.5 (values in Table 1).
2. δ is direction-symmetric (forward and reverse uniform-10 agree within 0.0004).
3. δ does not drift over 200 laps for a uniform-10 ring (runs run_49a6020a730d, first vs last 20 laps).
4. Total sarn on the ring is conserved during circulation, while individual station amounts spread after 200 laps (run_499cbb239609).
5. A single departure from a 10-unit station loses one unit in about 3% of trials, with no gain at stations ±2 within 2 beats (run_218b1cb2dcf1).
6. δ for a single 10-unit station (−0.0007) is much smaller than for a uniform 10 ring (−0.0056), so the lap deficit depends on the number of loaded stations or the total loaded load along the path.
7. δ(A) is non-monotonic over the tested range: a 30-unit uniform ring gives a smaller deficit than a 10-unit one.

## Open questions for the next round

- Where does the lost unit go? A test with a gauge at all 20 stations after many single departures (or a tagged-kiv design) would separate carry from redeposit.
- Does δ scale with the number of loaded stations at fixed per-station amount? Varying the number of loaded stations on a 20-ring would test claim 6.
- What causes the plateau and the drop at A = 30? Claim 7 is the most surprising result and is the first thing to check against an alternative sarn law.
