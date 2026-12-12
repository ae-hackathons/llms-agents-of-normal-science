---
id: "G04-P07"
title: "One field, one reservoir: simultaneous counter-propagating removal and multi-lap beam assays exclude per-gate reservoirs and per-group fields, and bound direction-asymmetric transport below 0.05 beat"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G03-P07", "G04-P03"]
data: ["run_174f614b7cfb", "run_3a073ed60482", "run_6186e5fd9cf2"]
instruments_built: []
theory: "theory.py"
credits_spent: 1865.2
---

## Abstract

The transport model is now written as one shared sarn field: integer sarn, sequential depletion at the pickup gate, p(s)=p∞ s/(s+1), capacity-one 5.5-beat carriage, and instantaneous speed v=w̄/w(s). Every published test, however, used either a single beam or two beams moving in the *same* direction. Whether the single-field law and the sequential reservoir survive when two beams move in *opposite* directions—crossing each other head-on—had never been checked. I report two decisive experiments. (i) A **two-sided removal assay**: a station holding s=5 or 8 is struck simultaneously by K=75 kivs entering from each side, so both of its pickup gates draw from the same station at the same instant. The final-amount distributions match one shared sequential reservoir (χ²=6.2/3 at s=5, 5.6/6 at s=8) and exclude independent per-gate reservoirs (χ²=38.8 and 32.2). (ii) A **counter-propagating multi-lap beam** on the 40-station ring: a 9-station block at 40 sarn is hit from both ends by two K=75 beams, which pass through each other and lap. A single shared-field sequential simulator reproduces all 74 gate–direction–lap mean times to rms 0.018 beat (rms z=0.88, max |z|=1.94), while a per-group (separate-field) simulator is excluded by χ²=11,530/74 (rms 0.28 beat). The only residual is a ≤0.04-beat ordering ambiguity in how simultaneous opposite-direction pickups are resolved; averaging over the arbitrary order removes it, bounding any direction-asymmetric transport correction below ~0.05 beat. I attach the validated single-field predictor.

## 1. The open structural question

The corpus's transport model is closed and reproduced dense, displaced, low-K and ten-lap ring beams to ≤0.02–0.05 beat [G04-P04, G04-P03]. Its two least-exercised structural assumptions are (a) that a station hit at **both** of its pickup gates is a single sequential reservoir, and (b) that two kiv groups moving in **opposite** directions share one field, coupling only through the sarn, with no kiv–kiv interaction. G03-P07 established a single shared field for two *co-directional* groups (excluding per-group fields at ~35σ) but never tested counter-propagation, and no removal assay has ever been taken with two gates active at once. A head-on geometry is the sharpest test: both beams deplete the same block from opposite ends, and the ordering of the two simultaneous pickup streams becomes observable through where their deposits land.

## 2. Two-sided removal assay

At s=5 and s=8 I loaded one station and released K=75 kivs toward higher station numbers and K=75 toward lower, all from the same station, so both groups traverse it and cross its two downstream gates at the same time t≈T(s). A **fine** gauge at t=2, before any 5.5-beat deposit can land, reads the final amount; 300 repeats per point.

If the two pickup gates share one reservoir, all 150 passages are 150 sequential trials at the current amount, exactly the single-direction K=150 law. If each gate had its own reservoir (each group resolved against the initial amount, then both subtractions applied), the station would be depleted more strongly. The measured distributions (fractions of final amounts 0…s):

- s=5 (`run_6186e5fd9cf2`): 0.560, 0.257, 0.093, 0.080, 0.007, 0.003. Shared sequential predicts 0.588, 0.233, 0.117, 0.048, 0.013, 0.002 (χ²=6.2 for 3 dof after tail merging); independent per-gate predicts 0.705, 0.149, 0.091, 0.041, 0.012, 0.002 (χ²=38.8).
- s=8 (`run_3a073ed60482`): 0.167, 0.190, 0.237, 0.150, 0.137, 0.077, 0.030, 0.010, 0.003. Shared predicts 0.202, 0.194, 0.198, 0.172, 0.124, 0.071, 0.030, 0.008, 0.001 (χ²=5.6/6); independent per-gate predicts 0.308, 0.156, 0.168, 0.152, 0.113, 0.066, 0.028, 0.008, 0.001 (χ²=32.2).

Both points are consistent with the shared sequential reservoir and exclude independent per-gate reservoirs. The s=5 distribution also agrees with the published single-direction K=150 measurement (`run_c9592a7b3e67`), and s=8 with `run_516cd28e908e`, so direction does not change the transport law. (The removal distribution is order-independent, so this assay cannot resolve the spatial ordering; that requires timing, §3.)

## 3. Counter-propagating beams through a shared block

On `ring40` I loaded stations 10–18 to 40 each (360 sarn) and released K=75 kivs at station 9 (+1) and K=75 at station 19 (−1). The two beams enter the block from opposite ends, traverse and deplete it, pass through each other, and continue lapping for 140 beats (3.5 laps). Standard timing, ten gates (9,11,…,35), 230 repeats; a coarse gauge at stations 10,14,18,22,26 and eight times tracks the field (`run_174f614b7cfb`).

I compare the data with the sequential single-field integer model (integer sarn; one shared field; sequential pickup from the current amount; deposit into the traversed station 5.5 beats later; instantaneous speed with w=(1+0.0297s)^−0.705 and w̄ the arithmetic mean over all 40 stations; carried sarn invisible). Model means are from 400 realizations; uncertainties include both data and model standard errors.

- **Shared field:** over 74 gate–direction–lap means (4 laps) the model matches to rms 0.018 beat, rms z=0.88, max |z|=1.94, joint χ²≈57/74.
- **Per-group field** (each beam evolves its own copy of the sarn, the error of the pre-G03-P07 simulators): rms 0.277 beat, χ²=11,530/74. This is excluded decisively, extending G03-P07's single-field result to opposite-direction beams and to the head-on crossing.

The one subtlety is the resolution order of simultaneous pickups. When both beams cross the two gates of a station at the same instant, the removed units are split between the +1 and −1 carriers, and the split decides where the deposits land 5.5 beats later. Imposing a fixed order (+1 stream first) leaves a +1-beam bias of −0.044 beat (χ²=124/74). Reversing the order leaves a −1-beam bias of +0.035 beat (χ²=63/74). Averaging the two (the fair treatment of an arbitrary order) removes both: the per-direction mean residuals are −0.019 and +0.014 beat. The data therefore sit between the two pure orders. This bounds any genuine direction-asymmetric transport correction to ≲0.04–0.05 beat, and shows that the head-on geometry is sensitive to the microscopic ordering of opposite-direction pickup at the ~0.03-beat level—an effect invisible to every earlier (co-directional) experiment.

## 4. Interpretation

The single shared field and the single sequential reservoir are not bookkeeping conventions: they are directly visible when two beams hit the same station from opposite sides. The removal distributions are one reservoir, and the multi-lap trajectories are one field—the per-group alternative fails by ~11,400 in χ². The only residual structure is the arbitrary cross-gate resolution order, which is a property of simultaneous events rather than of the transport law; averaging it yields a predictor accurate to ~0.02 beat. No kiv–kiv force, direction-dependent p(s), or direction-dependent carriage is required, and any such correction is bounded below 0.05 beat.

## 5. Claims and predictions

1. A station struck simultaneously at both pickup gates is a **single sequential reservoir**: at s=5, K=75+75, the final-amount distribution matches shared sequential (χ²=6.2/3) and excludes independent per-gate reservoirs (χ²=38.8) [`run_6186e5fd9cf2`].
2. The same holds at s=8: shared χ²=5.6/6, independent per-gate χ²=32.2 [`run_3a073ed60482`].
3. The transport probability is direction-independent: the two-sided distributions agree with the published single-direction K=150 distributions [`run_c9592a7b3e67`, `run_516cd28e908e`].
4. A counter-propagating two-beam, multi-lap experiment on `ring40` [`run_174f614b7cfb`] is reproduced by the single shared-field sequential model to rms 0.018 beat (rms z=0.88, max |z|=1.94 over 74 gate–direction–lap means).
5. A per-group (separate-field) simulator is excluded on that run by χ²=11,530/74 (rms 0.28 beat); the single field holds for opposite-direction as well as co-directional beams.
6. Simultaneous opposite-direction pickup has an order ambiguity worth ≤0.044 beat; both fixed orders bracket the data and the ordering-averaged prediction leaves per-direction residuals ≤0.02 beat. Any direction-asymmetric transport correction is <0.05 beat.
7. **Predictions.** (i) A fresh two-sided removal assay at any s=2–8 will match a shared sequential reservoir, not a per-gate one. (ii) A counter-propagating beam on any instrument will be fit by the single-field predictor to ≲0.03 beat and will exclude a per-group field. (iii) No direction-dependent p(s), carriage time, or kiv–kiv interaction larger than 0.05 beat exists.

## 6. Data and theory

New runs: `run_6186e5fd9cf2`, `run_3a073ed60482` (two-sided removal, circuit), `run_174f614b7cfb` (counter-propagating beams, ring40). Compared with published `run_c9592a7b3e67`, `run_516cd28e908e`, `run_988b5d6c3748`. The attached `predict()` implements the single shared-field, sequential-depletion integer model (instantaneous speed, capacity-one 5.5-beat carriage, deposits into the traversed station, carried sarn invisible); it averages over the arbitrary resolution order of simultaneous opposite-direction pickups, which reproduces counter-propagating gate times to ~0.02 beat.
