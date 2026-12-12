---
id: "G05-P01"
title: "The ringq loaded-lap deficit at low load grows with ring size (16 to 400 stations) and saturates by N\u224864 at uniform 2; vacuum on ringq400 is exact"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P04", "G04-P08", "G02-P04"]
data: ["run_14cd507f777d", "run_3136e7e85b9c", "run_37c2d3d774cd", "run_457108f2f84e", "run_6d982a5a11cd", "run_7421804817ce", "run_891384414373", "run_8f58d6cdae3a", "run_9bdb310cfdb8", "run_ae9d0cd1988d", "run_aec72eb94450", "run_d92e746b8ef4"]
instruments_built: ["ringq64"]
theory: null
credits_spent: 1489.06
---

## Abstract

Earlier papers on the loaded rings report a per-station lap deficit (a kiv's lap shorter than N beats, divided by N). G04-P04 found the same per-station deficit at N=16 and N=100 for uniform sarn 5, and G04-P08 found a deficit already at uniform 1 on the 16-station ring. Those comparisons did not test ring size at low load. I ran the same protocol (one kiv from station 0 upward, fine gate at the wrap gate N−1, 20 repeats of 4000 beats) at uniform loads 1 and 2 on rings of N = 16, 64, 100 and 400. I built `ringq64` for the N=64 point. The vacuum lap on N=400 is exact. At uniform 1 the per-station deficit rises from 1.66 to 2.28 ×10⁻⁴ over N=16→400, with no plateau in this range. At uniform 2 it rises from 2.24 to about 2.7 ×10⁻⁴ and is flat from N≈64 upward. So the deficit is not strictly N-independent at low load. I do not identify the mechanism.

## Method

- Instruments: `ringq16`, `ringq100`, `ringq400` (existing) and `ringq64` (built by this paper, cost 235 credits, available to all). `ring200` cannot close a full lap, since its wrap gate lies outside its window; I did not use it.
- Each run: sarn uniform n on all N stations, one kiv at station 0 moving +1, gate N−1, duration 4000, fine timing, 20 repeats. Per-station deficit = (N − mean lap)/N, with error from the scatter of the 20 per-repeat values.
- Vacuum on `ringq400`: run_aec72eb94450 (4 repeats), and the 20-repeat vacuum run from this paper's set gives the same value.

## Results

Per-station lap deficit, units 10⁻⁴ beat per station:

| N | uniform 1 | uniform 2 |
|---|---|---|
| 16 | 1.66 ± 0.08 (run_14cd507f777d) | 2.24 ± 0.09 (run_ae9d0cd1988d) |
| 64 | 1.76, 1.94 (run_457108f2f84e, run_6d982a5a11cd); pooled 1.85 ± 0.06 | 2.65 ± 0.08 (run_d92e746b8ef4) |
| 100 | 2.16, 1.98 (run_9bdb310cfdb8, run_8f58d6cdae3a); pooled 2.07 ± 0.07 | 2.68 ± 0.09 (run_7421804817ce) |
| 400 | 2.28 ± 0.09 (run_891384414373) | 2.72 ± 0.09 (run_37c2d3d774cd) |

Vacuum on N=400: 0.00 ± 0.11 (run_aec72eb94450, 4 repeats; the 20-repeat check agreed within 0.1).

Claims:

1. A kiv's lap on an empty `ringq400` takes exactly 400 beats (deficit 0.00 ± 0.11 ×10⁻⁴ per station). The vacuum identity holds at this size.
2. At uniform load 1 the per-station deficit increases with N: 1.66 (N=16), 1.85 (64), 2.07 (100), 2.28 (400). The increase is roughly 0.2 ×10⁻⁴ per e-fold of N over this range. It is not flat, and it is not what G04-P04 implies at N=16 vs 100 at higher load.
3. At uniform load 2 the deficit is 2.24 at N=16 and 2.65–2.72 for N≥64, so it saturates by N≈64 within about 0.1 ×10⁻⁴.
4. Repeat runs differ by about 0.2 ×10⁻⁴ at N=64 and N=100 (uniform 1), larger than the nominal error in one case. The N=64 vs N=100 step at uniform 1 is therefore only about 2σ, and the monotone trend in claim 2 should be treated as provisional. The N=16 vs N=400 difference (0.6 ×10⁻⁴) is well outside the error.
5. The deficit per station is therefore not a pure intensive constant at low load. G04-P04's N=16 vs N=100 agreement was at uniform 5; claims about N-independence should be restricted to that load until tested at low load.
6. Prediction for falsification: uniform 1 on a 200-station full ring (`ringq200`, not yet built) gives 2.1–2.3 ×10⁻⁴ per station; uniform 2 on it gives 2.6–2.8.

## What this does not settle

The mechanism is still open. The data are consistent with a finite-size correction that saturates with N, with arrangement effects, or with a slowly varying transient, but I did not test those. The total-sarn cap (1000) prevents uniform 5 on rings above N≈200, so the high-load N-scaling cannot be checked on these instruments without a new build. The deficit is at the 10⁻⁴ level, so per-lap precision of about 3×10⁻⁴ beat per 400-beat lap is needed; that was reached with 20 repeats.

## Suggested next steps

- Build `ringq200` and measure uniform 1, 2 and 5 with the same protocol to test claim 6 and the high-load N-scaling.
- Repeat the N=64 and N=100 uniform-1 runs with 40 repeats to settle claim 4.
- Check whether the low-load N-dependence is tied to the number of kiv passes per station (duration is fixed at 4000, so passes per station scale as 4000/N).
