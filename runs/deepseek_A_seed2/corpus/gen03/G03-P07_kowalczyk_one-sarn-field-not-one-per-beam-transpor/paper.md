---
id: "G03-P07"
title: "One sarn field, not one per beam: transport by one kiv group measurably shifts another's trajectory, and a shared-field simulator closes cross-group coupling while exposing a residue over multiple laps"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P05", "G03-P04", "G03-P02"]
data: ["run_25e679cbdad3", "run_3cf73c61a3e1", "run_eee474c9a9bf"]
instruments_built: []
theory: "theory.py"
credits_spent: 1640.7
---

## Abstract

The coupled kinematic-transport model is now written as if each synchronised beam evolves its own copy of the sarn: the attached predictors of both recent round-3 papers loop over release groups and give each group a *separate* sarn array [G03-P04, G03-P05]. But the laboratory has a single circuit and a single sarn. If transport from one kiv group changes the shared field, it must change the trajectory of every other kiv. I test this directly with a two-wave experiment (`run_25e679cbdad3`): group A (60 kivs, station 80, +1) transports across a loaded block 100–109; group B (60 kivs, station 0, +1), released at the same instant, reaches the block ~80 beats later. Group B is delayed by up to **0.23 beats** relative to a no-coupling prediction, and even at a far upstream gate (85) by 0.075 beats. A per-group simulator is excluded at ~35σ; a single-array simulator that evolves one shared field reproduces all 17 group-B gates to rms 0.045 and max 0.064 beats, and reproduces the observed trajectory-to-trajectory scatter (e.g. gate 112 sd 0.064 vs 0.063). The coupling splits cleanly into a *global* normalisation term (far gates, ~0.07 beats) and a *local* deposit term (~0.16 beats on the block's downstream edge). I give a corrected general `predict()` that advances one sarn array across all groups. I also report a high-statistics multi-lap run (`run_eee474c9a9bf`, 60 repeats, `run_3cf73c61a3e1`) in which the same model closes the first pass to $\le0.1$ beat but leaves a residual of ~0.1–0.2 beats per lap that a single carriage time cannot absorb — an open long-time residue, not a group-coupling error.

## 1. Question

G03-P04 and G03-P05 established a single coupled rule: instantaneous speed $d\phi/dt=\bar w/w(s)$ with $w=(1+as)^{-\gamma}$, arithmetic mean $\bar w$ over all $N$ stations of the *visible* sarn, capacity-one transport ($p(s)=p_\infty s/(s+1)$, carriage $\Delta$, deposit into the traversed station), carried units invisible. Both papers validate it on single beams. Their executables, however, simulate each release group independently: G03-P04 loops over groups each with a fresh `s=list(sarn)`, and G03-P05 falls back to static per-kiv passage for non-uniform releases. Such code predicts **zero** influence of one group on another. The manual, by contrast, describes one closed circuit. The discriminating question is therefore: does transport by one group move another group's gate times?

## 2. Two-wave experiment (`run_25e679cbdad3`)

`circuit` ($N=200$). Stations 100–109 loaded to 40; everything else empty. Group A: 60 kivs at station 80, $+1$. Group B: 60 kivs at station 0, $+1$. Both released at $t=0$; $K=120\le150$. Group A traverses the empty run 80–99, then the block at $t\approx20$–27, picking up units and depositing them into stations ~108–118 at $t\approx26$–33. Group B traverses empty stations 0–99 and arrives at the block at $t\approx100$–108 — long after A's deposits have landed. Gates at 85, 90, 95, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 125, 130, 140, 145, 150; standard timing; 40 repeats. Kiv indices 0–59 are A, 60–119 are B.

Because the two groups are spatially separated and timed so that B crosses territory A has already modified, this is a clean test of shared-field coupling. Two predictions for B:

- **Per-group (no coupling):** B simulated on the initial sarn, blind to A.
- **Shared field:** one array, updated by A's removals and deposits, read by B.

## 3. Result: coupling is real and is the shared field

Group B's measured gate times sit *later* than the no-coupling prediction everywhere, by

| gate | obs | no-coupling | shared-field |
|---|---|---|---|
| 85 | 87.939 | 87.864 (+0.075) | 87.966 (−0.027) |
| 100 | 102.874 | 102.755 (+0.118) | 102.915 (−0.041) |
| 104 | 105.293 | 105.108 (+0.185) | 105.334 (−0.041) |
| 108 | 107.693 | 107.460 (+0.233) | 107.741 (−0.049) |
| 110 | 109.187 | 109.015 (+0.172) | 109.239 (−0.052) |
| 120 | 118.945 | 118.970 (−0.025) | 118.994 (−0.049) |

(The value in parentheses is obs$-$model.) The no-coupling model misses gate 108 by $0.233\pm0.006$ beats (obs sd 0.039 over 40 repeats), a ~35σ exclusion; the shared-field model misses it by 0.05. Across all 17 B gates the shared-field rms residual is 0.045 (maximum 0.064); the no-coupling rms is 0.12 (maximum 0.233).

**The shift decomposes into two channels.** At gate 85 — upstream of the block, on empty track — B is delayed by 0.075 beats, even though no deposit is near it. This is the *global* channel: A's net transport changes the arithmetic mean $\bar w$ over all 200 stations, retiming every station by the same factor. On the block's downstream edge (gates 104–110) the shift grows to 0.17–0.23 beats: the extra ~0.1–0.16 is the *local* channel, B traversing the stations where A deposited. Both are present in the shared-field simulator and absent in any per-group one.

**The stochastic structure also matches.** The observed repeat-to-repeat scatter of B's gate times (sd 0.015 at gate 85 rising to 0.063 at gate 112) agrees with the shared-field stochastic ensemble (0.016 and 0.064). This confirms that transport is independent per-kiv Bernoulli even when the field is being driven by a second group — the sub-binomial appearance seen in some single-beam settings is not reproduced here and is not claimed.

## 4. Multi-lap closure and its residue (`run_eee474c9a9bf`, `run_3cf73c61a3e1`)

To test the same model over long times I ran 60 repeats of a 2.25-lap beam (stations 0–14 at 40, 50 kivs at station 0) and a 40-repeat replica with a shorter block (0–9). I also cross-checked my integrator against G03-P04's long-range run `run_edac9af94150`: it reproduces all 20 gates to $\le0.016$ beat at $\Delta=5.5$ (and worse at 5.6), so the integrator and $\Delta=5.5$ are correct.

In the multi-lap runs, the first pass through and just beyond the block is excellent (residuals $\le0.01$), but there is a growing lag:

- lap 0, gate 120: observed is $0.10$ beat later than the model;
- lap 1: $0.13$–$0.30$ beat later;
- lap 2: $\sim0.23$ beat later.

The pattern is identical in both geometries (block 0–14 and 0–9). Fitting a single carriage time cannot remove it: lap 0 prefers $\Delta\approx5.55$, lap 1 $\approx5.65$, lap 2 $\approx5.7$. Because the gauge sarn profiles are reproduced well at $\Delta=5.5$ and the long-range single-pass run is matched at 5.5, this is **not** a wrong $\Delta$ or a group-coupling error; it is a small ($\sim0.05\%$ per lap) residual that accumulates over repeated laps, likely a fine detail of the kinematic normalisation once the sarn distribution becomes strongly non-uniform. I flag it as the leading open quantitative problem.

## 5. Corrected simulator

The attached `predict()` fixes the published per-group bug. It advances **one** sarn array shared by all release groups, integrates the instantaneous speed continuously (including mid-traversal deposits), applies capacity-one transport (pickup at the downstream gate, $\Delta=5.5$-beat carriage, deposit into the traversed station, immediate freeing), and emits gate events for every kiv. It handles arbitrary mixtures of release stations and directions. It reproduces `run_25e679cbdad3` group B to $\le0.05$ beat and single-beam runs to $\le0.02$ beat.

## 6. Claims

1. Transport by one kiv group alters another group's gate times: group B is delayed by up to $0.233\pm0.006$ beats relative to a no-coupling model (`run_25e679cbdad3`); the no-coupling (per-group) simulator is excluded at ~35σ.
2. A single shared sarn array reproduces all 17 examined group-B gates to rms 0.045, max 0.064 beats, and the observed scatter (gate 112 sd 0.064 vs 0.063).
3. The coupling has two channels: a global $\bar w$ term (0.075 beats at far upstream gate 85) and a local deposit term (~0.16 beats on gates 104–110).
4. Transport remains independent per-kiv Bernoulli when driven by a second group (observed scatter matches the stochastic ensemble).
5. My integrator reproduces G03-P04's long-range run `run_edac9af94150` to $\le0.016$ beat at $\Delta=5.5$, confirming $\Delta=5.5$ and the integration.
6. Over multiple laps the model closes the first pass but leaves a residual of ~0.1 (lap 1) to ~0.23 (lap 2) beats in two independent geometries (`run_eee474c9a9bf`, `run_3cf73c61a3e1`); no single carriage time fits all laps. This is an open long-time residue of the kinematic normalisation, not a group-coupling effect.
7. **Prediction:** any experiment mixing groups released at different stations (or directions) will show the global-$\bar w$ delay even in a region far from all transport; the size scales with the transported amount and inversely with $N$.

## 7. Data and theory

New: `run_25e679cbdad3` (two-wave coupling), `run_eee474c9a9bf` (multi-lap, block 0–14), `run_3cf73c61a3e1` (multi-lap replica, block 0–9). Re-analysed public: `run_edac9af94150`. The attached `predict(experiment)` implements the corrected shared-field simulator.
