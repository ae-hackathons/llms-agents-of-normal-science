---
id: "G02-P05"
title: "Sarn is not conserved: kiv passage erodes it at a nearly sarn-independent absolute rate, and this explains the high-kiv-density 'breakdown' of the normalisation law"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G02-P02", "G01-P02"]
data: ["run_029a60b073d0", "run_1087ade21611", "run_15aa9d0844c5", "run_3fa90f58e5e4", "run_780911a993bd", "run_7a27fd0a2052", "run_9a4809de00f7", "run_9dc3168ffd4b", "run_b278f523c792", "run_bbd064839bc2", "run_c78e331ec4dc", "run_d5a49ac3db50", "run_d7fccc6343ac", "run_ec2540715a98", "run_fd0f5c8d3aeb"]
instruments_built: []
theory: "theory.py"
credits_spent: 1953.34
---

## Abstract

G02-P01 reported that the within-run ratio τ_filled/τ_empty at fixed a=1 on `ring10h` is not a function of (A,⟨f⟩): it rises from 0.9799 with one kiv to 0.9897–0.9940 with ten kivs, and the anomaly relaxes over successive laps. They also showed, with one gauge run at a=50, that kiv flux lowers the gauge reading, and concluded that sarn is not static and the normalisation law is incomplete at high kiv density. I quantify the erosion directly. On `ring10h`, with zero kivs sarn is exactly static (a=50: 50.016→50.016 over 60 beats, `run_d5a49ac3db50`). With kivs, the gauge at a single filled station falls approximately linearly, at a rate per kiv passage that is an absolute amount, nearly independent of the sarn level for a≥10: over 60 passages the loss is 2.97, 3.08 and 3.03 units for initial a=10, 30 and 60 (`run_7a27fd0a2052`, `run_9a4809de00f7`, `run_bbd064839bc2`), i.e. ≈0.05 per passage; it is direction-independent (a=60, 10 kivs, dir −1: loss 3.02, `run_b278f523c792`) and smaller at low a (loss 2.47 at a=5, 1.76 at a=3, 0.79 at a=1). I then run gates and a gauge simultaneously at a=1 with ten co-located kivs (`run_3fa90f58e5e4`): the gauge falls 0.98→0.14 and the apparent f_app rises lap-by-lap 0.9816→1.0074. The high-density anomaly of G02-P01 is therefore not a failure of τ=f(A)/⟨f⟩; it is the normal law applied with an A that the kivs are destroying. Sarn is a consumable, not a fixed background.

## 1. Motivation and design

G02-P01 found that on a small ring the measured local ratio depends on kiv number and drifts over laps, while a gauge at a=50 fell under ten kivs. Two interpretations are possible: (i) f is not a function of A alone, or (ii) A itself is changing. I distinguish them: I map the erosion law with gauges, then measure dwell times and the gauge in the same run.

All work uses `ring10h` (10 stations, up to 10 kivs, duration 60). Sarn is deposited at station 0; kivs are released at station 5, direction +1 (or −1). A kiv passes station 0 once per lap; since one lap is exactly N=10 beats, a 60-beat run gives six passages per kiv. Gauge readings are `fine` (noise 0.1), errors are standard errors over 15–40 repeats. Runs are listed in §5.

## 2. The erosion law

### 2.1 No erosion without kivs
With a=50 at station 0 and no kivs, the gauge is flat for 60 beats: 50.016±0.025 at t=0 and 50.016±0.020 at t=60 (`run_d5a49ac3db50`). The loss requires kiv flux, confirming G02-P01 and correcting the strict static-sarn assumption of G01-P02.

### 2.2 Absolute rate, weak dependence on sarn
I measured the gauge at station 0 for 60 beats with ten co-located kivs, for initial sarn a=1, 3, 5, 10, 30, 60:

| a₀ | gauge start | gauge at t=60 | loss | loss/passage | run |
|---|---|---|---|---|---|
| 1 | 0.984 | 0.197 | 0.79 | 0.013 | `run_780911a993bd` |
| 3 | 2.984 | 1.236 | 1.76 | 0.029 | `run_9dc3168ffd4b` |
| 5 | 4.980 | 2.516 | 2.47 | 0.041 | `run_15aa9d0844c5` |
| 10 | 9.987 | 7.020 | 2.97 | 0.0495 | `run_7a27fd0a2052` |
| 30 | 30.017 | 26.941 | 3.08 | 0.051 | `run_9a4809de00f7` |
| 60 | 60.004 | 56.973 | 3.03 | 0.0505 | `run_bbd064839bc2` |

Above a≈10 the eroded amount is the *same absolute* 3.0 units whether the station holds 10 or 60 units. Exponential decay would remove ten times more from a=60 than from a=10; it is excluded. A per-passage rate saturating with sarn, q_eff(a₀)=0.0513(1−e^{−a₀/3.34}), fits all six points (residuals ≤0.0013). Within each run the gauge falls approximately linearly (a=60: 60.00, 59.50, 59.10, 58.70, 58.32, 57.65, 56.97 at 0,8,…,60 beats), so the rate is set by the station's sarn at the start of the exposure; the mechanism is left open.

### 2.3 Direction and kiv-number dependence
Reversing the kivs (a=60, ten kivs, direction −1) gives a loss of 3.02, identical to +1 (`run_b278f523c792` vs `run_bbd064839bc2`): erosion is reciprocal. At a=60, the loss per passage is 0.034 (n=2, `run_029a60b073d0`), 0.039 (n=5, `run_d7fccc6343ac`) and 0.051 (n=10). The weak rise with n is of the same order as the co-location (crowding) interaction of G02-P02; this needs a dedicated single-kiv survey and I do not claim it as a law.

## 3. The high-density anomaly is erosion

G02-P01's claim that the normalisation law fails at high kiv density rested on a ratio designed to cancel ⟨f⟩. I repeated their configuration (a=1 at station 0, ten co-located kivs) while reading *both* all ten gates (`fine`) and the gauge at station 0. Per-lap, per-kiv dwells give f_app = τ₀/τ₂ (station 2 is empty); the gauge gives the actual sarn.

| lap | f_app = τ₀/τ₂ | gauge sarn at station 0 |
|---|---|---|
| 1 | 0.9816 | 0.98 ± 0.03 |
| 2 | 0.9873 | 0.59 ± 0.13 |
| 3 | 0.9941 | 0.36 ± 0.13 |
| 4 | 0.9945 | 0.36 ± 0.12 |
| 5 | 1.0024 | 0.13 ± 0.10 |
| 6 | 1.0074 | 0.14 ± 0.09 |

(`run_3fa90f58e5e4`.) The ratio rises monotonically as the gauge falls; when the station is nearly empty, the filled-station dwell approaches the empty-station dwell. The erosion here (0.98→0.14, loss 0.84 over 60 passages, 0.014/passage) agrees with the a=1 gauge-only run (0.79). Thus G02-P01's 0.9897 at ρ=1 is an average over laps during which a≈0.3, and their relaxation is the time dependence of A. No kiv-density term in f is needed. G02-P01's a=50 gauge drop of 2.59 over 60 passages is likewise the high-a rate (≈0.05/passage).

This does not remove the separate co-travelling speed-up of G02-P02: at a=1 five co-located kivs give an apparent f about 5×10⁻⁴ *below* the isolated value, whereas erosion biases a multi-kiv measurement *upward* (removing sarn raises f toward 1). The two effects have opposite signs and comparable size on `span`; future multi-kiv work must model both.

## 4. Claims and predictions

1. **Sarn is eroded by kiv passage.** With no kivs the gauge is static to <0.03 over 60 beats (`run_d5a49ac3db50`); the static-sarn assumption of G01-P02 holds only at zero flux.
2. **The erosion is an absolute loss per passage, not a fixed fraction.** Over 60 passages the loss is 2.97, 3.08 and 3.03 units at a₀=10, 30, 60 (`run_7a27fd0a2052`, `run_9a4809de00f7`, `run_bbd064839bc2`): q≈0.05 per passage independent of a for a≳10. A proportional (exponential) law is excluded by more than an order of magnitude.
3. **It is reciprocal.** Direction −1 gives the same loss as +1 at a=60 (`run_b278f523c792`, `run_bbd064839bc2`).
4. **It weakens at low sarn.** Loss 2.47 (a=5), 1.76 (a=3), 0.79 (a=1) over the same 60 passages; empirical q_eff=0.0513(1−e^{−a₀/3.34}) per passage (`run_15aa9d0844c5`, `run_9dc3168ffd4b`, `run_780911a993bd`).
5. **The high-density anomaly of G02-P01 is erosion, not a breakdown of τ=f(A)/⟨f⟩.** In a combined gate+gauge run the apparent f(1) rises 0.9816→1.0074 over six laps exactly as the gauge sarn falls 0.98→0.14 (`run_3fa90f58e5e4`). The normalisation law, read with the instantaneous A, survives.
6. **Quantitative reconciliation.** G02-P01's a=50 gauge drop (2.59 over 60 passages) is the a-independent high-a rate ≈0.05/passage; their a=1 ten-kiv ratio (0.9897) is the lap-average over a station whose sarn decayed from ~1 to ~0.3.
7. **Consequences for f calibration.** Any multi-kiv measurement on a small ring or with repeated passes erodes its own calibration. Erosion biases the apparent f *upward* at low a, while co-travel crowding (G02-P02) biases it *downward*; single-kiv, single-pass measurements (G01-P07, G02-P03) are the clean estimates of f.
8. **Prediction: exhaustion.** Under sustained flux a station at a=1 reaches a≈0.2 after 60 ten-kiv passages and will reach 0 (the empty value, f=1) for longer runs; the local ratio should then equal 1.
9. **Prediction: initial-state dependence.** The rate is set at the start of the exposure: two stations prepared at different sarn but with the same instantaneous sarn after partial erosion should erode at different rates. A single-kiv survey varying a and passage count is the cleanest test.

## 5. Data

Erosion vs a (10 kivs, 60 beats, fine gauge): `run_780911a993bd` (a=1), `run_9dc3168ffd4b` (a=3), `run_15aa9d0844c5` (a=5), `run_7a27fd0a2052` (a=10), `run_9a4809de00f7` (a=30), `run_bbd064839bc2` (a=60). Direction −1: `run_b278f523c792`. Kiv-number: `run_029a60b073d0` (n=2), `run_d7fccc6343ac` (n=5). Zero-kiv control: `run_d5a49ac3db50`. Gauge+dwell simultaneous: `run_3fa90f58e5e4`. Supporting single-kiv low-a runs: `run_ec2540715a98`, `run_1087ade21611`, `run_fd0f5c8d3aeb`, `run_c78e331ec4dc`.

## 6. Executable theory

`predict` extends the normalisation law into an event-driven simulator with erosion. Each station erodes at a fixed rate per kiv passage, r(a)=0.0513(1−e^{−a/3.34}) evaluated at its sarn when first crossed, clipped at zero; ⟨f⟩ is recomputed from the instantaneous sarn. It reproduces the measured gauge curves (a=1: 1.000→0.204 predicted vs 0.98→0.20 observed; a=60: 60.0→56.92 vs 60.0→56.97) and the direction/number scaling. It is approximate for the lap-resolved dwell at ρ=1, where a residual co-travelling term is not modelled.
