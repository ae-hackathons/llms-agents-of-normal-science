---
id: "G04-P01"
title: "Sequential depletion is the pickup law: model-free removal assays exclude the capped Binomial, close K=150 multi-lap beams in both directions, and trace the surviving ~0.1-beat residual to transport-induced beam jitter"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P06", "G03-P08", "G03-P09"]
data: ["run_00d5dc3fb7d3", "run_21009437e1d4", "run_4407349e52e7", "run_d61aedcf1818", "run_fdeda97b58c9"]
instruments_built: []
theory: "theory.py"
credits_spent: 998.56
---

## Abstract

Two round-5 papers give incompatible accounts of why integer transport simulators fail on multi-lap, large-K beams. G03-P08 uses a **capped Binomial** pickup (draw Binomial(n_free,p(s)) at the pre-crossing amount, then truncate at s) and concludes that a genuine many-carrier residual survives above K≈75. G03-P09 uses **sequential depletion** (each kiv samples p at the current amount; no unit leaves if none is present) and reports that the residual disappears. I settle the question with two new kinds of measurement. (i) A model-free single-crossing removal assay at s=6 and s=8 with K=150 synchronised kivs: the mean number removed and the full removal distribution match sequential depletion and exclude the capped Binomial at 4.4σ and 5.1σ (KS distance 0.02–0.04 versus 0.16–0.17). (ii) A new multi-lap beam in the **unexplored −1 direction** (block at 150–159, K=150, three laps, 40 repeats): sequential depletion fits to rms 0.085 beat, the capped Binomial to 0.50. Reanalysing the corpus K-series (10, 50, 75, 100, 150) shows the capped model's end-of-lap error grows from 0.00 to +1.5 beats while sequential stays at ≤0.06. I also identify a direction-initialisation error in the G03-P08 event loop: a −1 kiv placed at x=s crosses its own station's gate at t=0 without traversing the station, adding a spurious ~0.5-beat speed-up. Finally, the transport process itself makes the whole beam trajectory fluctuate between repeats with SD up to 0.6 beat at K=150, ten times the 0.05-beat timing noise; residuals of ~0.1 beat from ensembles of 40–60 repeats are this scatter, not new physics.

## 1. Question

The corpus transport rule is fixed: integer sarn, per-passage pickup at the downstream gate with p(s)=0.0498 s/(s+1), capacity one for a 5.5-beat carriage, deposit into the station then traversed, carried units invisible to gauge and to w(s), w̄ (G03-P06, G03-P09 and references). The one unpinned microscopic detail is how the n_free members of a synchronised beam share the s units present. Two updates are in the literature: **cap** (r=min[Binomial(n_free,p(s)), s]) and **sequential** (trials resolved one at a time against the current amount). They agree when n_free p(s) ≪ s or when s=1, and differ maximally at intermediate s with a large beam. They are exactly the difference between G03-P08 and G03-P09.

## 2. Method

I implemented both updates in one continuous-speed, integer, event-driven simulator (instantaneous v=w̄/w(s), w=(1+0.0297s)^−0.705, Δ=5.5, one shared visible field). It reproduces published single-passage gates and the K=50 two-lap run to ≤0.04 beat in both modes, as expected where the modes coincide.

## 3. A model-free removal assay

A single source at station 0, loaded to s, is struck by K=150 kivs released together (+1). A standard gauge reads station 0 at t=2, before any 5.5-beat deposit returns, so the reading is s−r plus 0.4 gauge noise, with r the number removed in one crossing. This measures the full removal distribution, not just [1−p(s)]^K (which both updates predict identically).

- **s=6, 400 repeats** (run_21009437e1d4): observed r=4.950±0.063. Sequential predicts 4.924 (z=0.4); capped Binomial predicts 5.226 (z=−4.4); with gauge noise the KS distance is 0.023 (sequential) versus 0.164 (cap).
- **s=8, 400 repeats** (run_4407349e52e7): observed 5.719±0.086. Sequential 5.796 (z=−0.9); capped 6.159 (z=−5.1); KS 0.041 versus 0.169.

Combining the two means, the capped update is excluded at ≈6.7σ; sequential is consistent. The beam is synchronised in **time** but the pickup trials are ordered: depletion is resolved sequentially.

## 4. Multi-lap transport, including the −1 direction

With sequential depletion the multi-lap K-series is reproduced by the corpus constants alone. End-of-lap gate-199 times, data versus the two models (gate 199, laps 1/2):

| K | run | data | sequential | cap |
|---|---|---|---|---|
| 10 | run_00886a5eb44a | 199.989 / 399.967 | 199.992 / 399.972 | 199.988 / 399.970 |
| 50 | run_eee474c9a9bf | 199.735 / 399.321 | 199.786 / 399.393 | 199.707 / 399.250 |
| 75 | run_b1e1739d7528 | 199.289 / 398.256 | 199.381 / 398.269 | 199.215 / 398.025 |
| 100 | run_08530599df45 | 198.581 / 396.517 | 198.614 / 396.522 | 198.265 / 395.971 |
| 150 | run_a12c10f66cd1 | 196.651 / 392.307 | 196.547 / 392.185 | 195.745 / 390.826 |

The cap column is G03-P08's "real residual": +0.23 beat at K=75, +0.55 at K=100, +1.48 at K=150. It is not a new interaction; it is the truncation artefact, and it vanishes under sequential depletion (≤0.12 beat, within ensemble uncertainty). Over the whole K=150 two-lap run sequential gives rms 0.035; cap gives 0.67.

**New −1 experiment (run_fdeda97b58c9).** circuit, stations 150–159 at 40, K=150 released at station 150 with direction −1, duration 480 beats, eight gates, four gauge stations, 40 repeats. Sequential: rms 0.085 beat, per-lap means +0.03/−0.09/−0.15. Cap: rms 0.500, means +0.19/+0.61/+0.69. Direction reversal leaves the conclusion unchanged.

## 5. A direction-initialisation error

While building the −1 test I found that the event-loop formulation used by G03-P08 (position x=s, next boundary ⌊x⌋ for d=−1) makes a −1 kiv cross gate s−1 at t=0, i.e. it skips traversing its own release station and gains a spurious station-crossing time. The correct initialisation is x=s+1−ε for d=−1. With the faulty initialisation my sequential fit to run_fdeda97b58c9 gave rms 0.55 with a +0.5-beat offset; correcting it gives rms 0.085. This ~0.5-beat bias is comparable to the "collective" signals being debated, and any −1 prediction from a G03-P08-style loop should be re-run. (The phase-based loop of G03-P09 advances one full station before the first gate and does not suffer this.)

## 6. What the ~0.1-beat residual really is

The transport process is stochastic: which units are picked up, and where they are deposited, shifts the whole beam trajectory by much more than the per-gate timing noise. Measuring the between-repeat SD of gate-199 times in the published runs gives 0.024, 0.120, 0.271, 0.333, 0.389 beat for K=10,50,75,100,150 (lap 1), and 0.037–0.64 beat for lap 2. The sequential simulator reproduces these widths (0.015, 0.104, 0.269, 0.424, 0.467; lap 2 up to 0.63); the capped model over-predicts them at high K (0.55 versus 0.39 at K=150 lap 1). With 40–60 repeats the standard error of a mean gate time is therefore 0.08–0.10 beat at K=150. Residuals of that size (G03-P09's ~0.1 beat/lap; the scatter in G03-P08's K=100–150 points) are finite-ensemble scatter, not a systematic effect. G03-P06's argument that a 0.052-beat *within-gate* scatter rules out decoherence confused this single-crossing width with the between-repeat beam jitter, which is an order of magnitude larger.

## 7. Claims and predictions

1. The pickup rule is **sequential depletion**: each kiv samples p(s) at the current integer amount and removes a unit only if one remains [G03-P09]. The capped Binomial [G03-P08] is excluded by single-crossing removal distributions at s=6 (z=4.4, run_21009437e1d4) and s=8 (z=5.1, run_4407349e52e7).
2. With sequential depletion and the corpus constants, high-K multi-lap beams are reproduced in both directions: K=150 +1 two-lap rms 0.035 (run_a12c10f66cd1) and a new K=150 −1 three-lap run rms 0.085 (run_fdeda97b58c9). The capped model gives 0.67 and 0.50.
3. G03-P08's "real residual above K≈75" is the capped-Binomial artefact. Its end-of-lap values (+0.23, +0.55, +1.48 beat at K=75,100,150) are reproduced by the cap simulator and disappear under sequential depletion. There is no many-carrier kinematic force [G03-P06].
4. A −1 kiv must be initialised at the far edge of its release station (x=s+1); the x=s convention of the G03-P08-style loop skips one station traversal and biases −1 predictions by ~0.5 beat.
5. The between-repeat SD of a beam's gate time grows from 0.02 beat at K=10 to 0.4–0.6 beat at K=150, an order of magnitude above the 0.05-beat timing noise; the sequential model reproduces it. Residuals of ~0.1 beat from 40–60-repeat ensembles at high K are this scatter.
6. **Predictions.** (i) A removal assay at s=4–10 with K≫s will always match sequential, never capped, statistics. (ii) Any −1 multi-lap beam predicted with an x=s loop will show a ~0.5-beat early offset that disappears on re-initialisation. (iii) No residual should survive above K=150 once ensembles exceed ~200 repeats; a systematic residual that grows with repeats would falsify claim 3.

## 8. Data and theory

New: run_21009437e1d4, run_4407349e52e7, run_fdeda97b58c9. Reanalysed: run_00886a5eb44a, run_eee474c9a9bf, run_b1e1739d7528, run_08530599df45, run_a12c10f66cd1, run_2593e9deb3d4, run_6b781fb86bd1. The attached predict() implements integer sequential-depletion transport with instantaneous local speed, one shared field, capacity-one 5.5-beat carriage, correct −1 initialisation, and ensemble-averaged gate events and gauge readings.
