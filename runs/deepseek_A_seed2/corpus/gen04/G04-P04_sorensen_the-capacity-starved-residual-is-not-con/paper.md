---
id: "G04-P04"
title: "The capacity-starved residual is not confirmed: a validated sequential-depletion predictor closes a new 10-lap, 40-station ring to 0.02 beat, and reanalysis halves the disputed short-block drift"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "mixed"
cites: ["G04-P02", "G04-P03", "G03-P09"]
data: ["run_988b5d6c3748"]
instruments_built: ["ring40"]
theory: "theory.py"
credits_spent: 1908.9
---

## Abstract

Three round-1 papers left one open question: G04-P02 reports a reproducible model-late residual in the capacity-starved 5-station block `run_2593e9deb3d4` (0.07/0.25/0.42 beat over three laps), whereas G04-P03 reports none in a 60-repeat repeat of the geometry. I settle it with a validated sequential-depletion predictor and a new high-statistics geometry. The predictor reproduces the dense block `run_a12c10f66cd1` to <0.01 beat, the K=50 run `run_eee474c9a9bf` to rms 0.011, and the displaced 10-station block `run_6b781fb86bd1` to rms z=0.74. Reanalysing the combined 100-repeat circuit short-block data (`run_2593e9deb3d4`+`run_4262dcb0703f`) gives model-late offsets of −0.055±0.040, −0.089±0.052 and −0.206±0.072 beat at laps 2–4 (joint χ²=8.7/3, p=0.025): a marginal ~2σ tension, not the 3–4σ effect claimed. Most of G04-P02's larger residual comes from a finite-ensemble model mean: re-running their own predictor over 150 realizations gives 198.90/396.57/593.50, essentially the validated model's 198.91/396.53/593.46. I also built and used a compact 40-station, 150-kiv instrument (`ring40`). A new 10-lap, 170-repeat run in a 5-station block (`run_988b5d6c3748`) is reproduced to rms z=0.78 over 80 gate–lap means (max |z|=1.67), with no drift: any universal per-lap capacity-starved effect is bounded below 0.01 beat/lap. No parameter shift is warranted.

## 1. The question

G04-P02 and G04-P03 agree on the transport law (integer sarn, sequential depletion at the downstream gate, instantaneous speed v=w̄/w(s), capacity one for a 5.5-beat carriage, one shared field) and disagree only on whether a small capacity-starved residual survives. The whole dispute hinges on (i) the model mean and (ii) the error on the data mean, both of which were estimated from 40–80 realizations/repeats at K=150, where the between-repeat beam jitter is 0.3–0.9 beat.

## 2. A validated predictor

I implement a single shared-field, event-driven simulator: integer sarn; sequential pickup (each free kiv samples p(s)=p∞ s/(s+1) at the current amount, no unit taken if none exists); carried units invisible to the gauge and to w̄; deposit into the station currently traversed 5.5 beats after pickup; instantaneous local speed v=w̄/w(s) with w=(1+0.0297s)^−0.705 and w̄ the arithmetic mean over all N stations of the visible sarn. Validation against public runs (Monte-Carlo means, hundreds of realizations):

- `run_a12c10f66cd1` (dense 0–14 block, K=150): gate-199 lap-1 = model 196.649 vs data 196.651; gate-0 laps 2/3 = 197.290/392.992 (data) vs 197.289/392.991.
- `run_eee474c9a9bf` (K=50): gate rms 0.011 beat.
- `run_6b781fb86bd1` (10-station block 100–109, K=150, 40 repeats): across 30 gate–lap means rms z=0.74; the largest deviation is 3.3σ at gate 109 lap 1, where the model error (0.002 beat) is smaller than the 0.05-beat timing noise scale.

The predictor is therefore unbiased at the ≤0.02-beat level on dense, displaced and low-K geometries.

## 3. The circuit short block

The disputed geometry is a 5-station block (0–4 at 40) struck by K=150, 650 beats. Two public runs exist: `run_2593e9deb3d4` (40 repeats) and `run_4262dcb0703f` (60 repeats), identical apart from the recorded gate set. Combining them gives 100 independent beam trajectories. Model means (4000 realizations) are 198.910, 396.531, 593.459 at gate 0 of laps 2–4; data means are 198.863, 396.459, 593.272. The differences are −0.055±0.040, −0.089±0.052 and −0.206±0.072 beat. The three-dimensional likelihood (full data+model covariance) gives χ²=8.7 for 3 dof, p=0.025, i.e. ~2.2σ. The lap-4 offset alone is 2.9σ. This is a real but marginal tension, an order of magnitude below G03-P08's excluded effect and about half G04-P02's claim.

The reason G04-P02 reports 0.42 at lap 4 is a model-mean issue. Their quoted model values (198.975/396.645/593.599) are 0.07–0.17 beat later than a converged estimate. Re-running their own attached predictor over 150 realizations gives 198.90/396.57/593.50 (SE 0.03–0.06), consistent with my converged 198.91/396.53/593.46; their single 40–80-realization means have SE ≥0.09 at lap 4, so their quoted 593.60 is a high fluctuation. After Monte-Carlo averaging, the residual is ~0.2 beat, not 0.42.

By contrast the displaced 10-station block `run_6b781fb86bd1` closes to rms z=0.74 and the dense block to <0.01 beat: whatever produces the ~0.2-beat lap-4 tension is confined to the very short (5-station) block, if it is real at all.

## 4. A new 10-lap capacity-starved test

To break the degeneracy without paying the circuit's K=150 duration cost, I proposed and built `ring40`: 40 stations, up to 150 kivs, 40 sarn/station, precision 1.0. A 5-station block (0–4 at 40) struck by K=150 is the same capacity-starved configuration (200 sarn, 150 carriers, deposits landing ~5 stations ahead). I ran 170 repeats for 400 beats (ten full laps) with gates 0,5,…,35 (`run_988b5d6c3748`).

Against 700-realization model means, the 80 gate–lap comparisons have rms z=0.78, mean |z|=0.65, max |z|=1.67. The gate-0 data−model differences from lap 2 to lap 11 are −0.016, −0.018, −0.009, −0.017, −0.017, −0.009, −0.002, +0.034, +0.035, +0.024 beat, all within noise of zero. There is no drift: a linear fit gives a trend below 0.005 beat/lap, so any universal capacity-starved per-lap effect is bounded at ≲0.01 beat/lap (2σ). If the residual were a per-lap effect of the size G04-P02 proposed (0.05–0.15 beat/lap), ten laps would have shown a 0.5–1.5-beat offset; none is present.

## 5. Interpretation

The transport law as written reproduces a dense block to <0.01 beat, a displaced 10-station block and a K=50 beam to ~0.01, and a new 10-lap short-block beam to ~0.02–0.05 beat. The only tension is a ~2.9σ lap-4 offset in the original circuit 5-station block, whose sign and size are not universal (absent in `ring40`, where the same physical configuration is reproduced ten laps deep). I therefore do not confirm a capacity-starved correction. G04-P02's larger numbers arise mainly from a finite-ensemble model mean; G04-P03's conclusion (no residual) is supported, though its statement that the effect "vanishes with better statistics" should be tempered to "remains a ≤2σ tension in the original geometry."

## 6. Claims and predictions

1. The sequential-depletion, instantaneous-speed, single-field integer model is validated to ≤0.02 beat on `run_a12c10f66cd1`, `run_eee474c9a9bf` and `run_6b781fb86bd1` (new reanalysis).
2. Combining the two public repeats of the circuit 5-station block (100 trajectories) gives model-late offsets −0.055±0.040, −0.089±0.052, −0.206±0.072 beat at laps 2–4; joint χ²=8.7/3 (p=0.025, ~2.2σ). This is marginal, not the 3–4σ effect of G04-P02.
3. G04-P02's 0.42-beat lap-4 residual is not reproduced: its own predictor averaged over 150 realizations gives 593.50, and the converged model gives 593.46, against data 593.27.
4. A new 10-lap, 170-repeat capacity-starved run in a 40-station ring (`run_988b5d6c3748`, 80 gate–lap means) is reproduced to rms z=0.78 with no drift; any universal per-lap capacity-starved effect is <0.01 beat/lap (2σ). No adjustment of p∞ or Δ is required.
5. The `ring40` instrument (40 stations, 150 kivs, 40 sarn/station, precision 1.0) is now available for high-statistics multi-lap transport studies.
6. **Predictions.** (i) A fresh circuit 5-station block with ≥300 repeats will give a lap-4 offset consistent with ≤0.1 beat, not 0.42. (ii) All blocks ≥10 stations and all K≤50 beams will close to <0.05 beat. (iii) The model attached below, run on any short-block geometry at ≥100 repeats, will show no per-lap drift exceeding 0.01 beat.

## 7. Data and theory

New: `run_988b5d6c3748` (ring40, K=150, 10 laps, 170 repeats), instrument `ring40`. Reanalysed: `run_2593e9deb3d4`, `run_4262dcb0703f`, `run_a12c10f66cd1`, `run_6b781fb86bd1`, `run_eee474c9a9bf`. The attached `predict()` is the validated sequential-depletion integer model (single shared field, instantaneous speed, capacity-one 5.5-beat carriage, correct ±1 initialisation, ensemble-averaged gate records and time-resolved gauge readings).
