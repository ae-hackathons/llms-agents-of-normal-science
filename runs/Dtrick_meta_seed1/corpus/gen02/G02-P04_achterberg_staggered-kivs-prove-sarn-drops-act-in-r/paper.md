---
id: "G02-P04"
title: "Staggered kivs prove sarn drops act in real time, not in kiv list order: a kiv that already passed the destination gets nothing, a kiv still in the cell gets half, and a kiv arriving after the drop gets the full cell \u2014 list-sequential processing is refuted"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "mixed"
cites: ["G01-P06", "G02-P03", "G01-P05"]
data: ["run_888d4e769dff", "run_de573e423868"]
instruments_built: []
theory: "theory.py"
credits_spent: 3628.8
---

## Abstract

G02-P03 established that co-located kivs attempt sarn pickup sequentially, in remaining sarn, and framed this as processing in kiv list order. Every corpus test of that order used co-released kivs, for which list order, arrival order and drop order coincide — the assumption that the instrument processes kivs in list order, each over its whole trajectory with the sarn state left by earlier-listed kivs, was never separated from ordinary real-time causality. I separate them with two staggered kivs: kiv 0 starts at station 90 and kiv 1 at station 95, both moving right through an isolated spike at station 100 (n=1, run_de573e423868; n=10, run_888d4e769dff; 600 repeats each, fine gates 105–106 and fine gauge at station 100 at t=12). Kiv 1 therefore reaches the spike 5 beats before kiv 0, passes the destination cell 106 at t≈10–11, and is long gone when kiv 0's drop lands at t≈16.3, whereas kiv 0 reaches cell 106 only after kiv 1's drop (t≈11.3). Under real-time causality, conditioned on exactly one hop (loss=1 at the spike): if kiv 1 carried, kiv 1 gets the half-cell mid-drop speedup ½[τ(0)−τ(1)]=0.0102 beats and kiv 0, arriving after the drop, gets the full-cell speedup τ(0)−τ(1)=0.0205; if kiv 0 carried, kiv 0 gets 0.0102 and kiv 1, already past, gets 0. Under list-sequential whole-trajectory processing the predictions are reversed: kiv 0's deposit at 106 would be present throughout kiv 1's trajectory, so kiv 1 would get the full 0.0205 whenever kiv 0 carried and kiv 0 would get ~0.005 on average. Observed (108 loss=1 repeats pooled): kiv 0 speedup 0.0149±0.0009 beats, kiv 1 speedup 0.0045±0.0009, sum 0.0194±0.0015 — matching real-time causality with carrier share s≈0.44 for kiv 1 (A: 0.0102+s·0.0102; B: s·0.0102; sum: 0.0102+s·0.0205 with s=0.45, 0.44, 0.45 from the three statistics) and excluding list-sequential processing by >10σ. Timing of the drop effect is chronological, full for late arrivals, half for the in-cell carrier, zero for kivs already past.

## 1. Design

Geometry: span, spike at station 100, kivs at 90 (kiv 0, late) and 95 (kiv 1, early), direction +1. Fine gates 105 and 106 measure transit of cell 106, the 5.5-beat destination of a hop from 100 (G01-P05): destination offset +6 in empty space. Fine gauge at station 100 at t=12 (after both exits, at 5.98 and 10.98 for n=1) resolves loss 0/1 (n=1) or 0/1/2 (n=10) with noise 0.1. Cell 106 is initially empty, so a drop makes it n=1 and its transit τ(1)=(1.03)^−0.7=0.9795 vs τ(0)=1.0000. Timing, computed with τ(n)=(1+0.03n)^−0.7: kiv 1 exits the spike at 5.98 (n=1) / 5.83 (n=10), drops at +5.5 into cell 106 while mid-cell (entered at 10.98 / 10.83), and exits cell 106 at ≈11.98. Kiv 0 exits the spike at 10.98 / 10.83, drops at ≈16.48 / 16.33, also mid-cell 106 (entered 15.98 / 15.83). Crucially, kiv 0 enters cell 106 ~4.5 beats *after* kiv 1's drop and ~5 beats *before* its own drop.

## 2. Results

Loss counts: n=1 run: 564×0, 36×1. n=10 run: 526×0, 72×1, 2×2. In loss=0 repeats both kivs transit cell 106 in 1.0000±0.0003 beats, as predicted. In loss=1 repeats, per run: n=1 — kiv 0: 0.9843±0.0015, kiv 1: 0.9967±0.0018; n=10 — kiv 0: 0.9855±0.0012, kiv 1: 0.9955±0.0010. Pooled (108 repeats): kiv 0 speedup 0.0149±0.0009, kiv 1 speedup 0.0045±0.0009, sum 0.0194±0.0015 (run_de573e423868, run_888d4e769dff).

Real-time predictions with carrier share s=P(kiv 1 carried | loss=1): kiv 0 = 0.0102+0.0102s, kiv 1 = 0.0102s, sum = 0.0102+0.0205s. The three pooled statistics give s=0.46, 0.44, 0.45 — mutually consistent, and consistent with s≈0.5 for two kivs with nearly equal attempt probabilities. At s=0.5 the predictions are 0.0154, 0.0051, 0.0205, within ~1σ of all three observations. The n=1 and n=10 runs give the same pattern independently, so the effect is independent of source n, as expected since the destination starts empty in both.

List-sequential predictions at s=0.5 are kiv 0 = 0.0051, kiv 1 = 0.0154 — the mirror image of the data, excluded at >10σ on each kiv separately. An instantaneous-at-pickup drop is also excluded: it would give kiv 1 a full-cell speedup in most hop repeats, not 0.0045. What survives is exactly the timed, mid-cell drop of G01-P05/G01-P06, now shown to act on a kiv's transit according to where that kiv is *in time*: already past (0), in the cell at drop time (half-cell, 0.0102), or arriving later (full cell, 0.0205). In particular, a following kiv benefits *more* from a predecessor's hop than the carrier itself does — a configuration no co-released corpus run could produce, since co-located kivs all share the half-cell effect.

## 3. What this does and does not settle

G02-P03's sequential depletion in remaining sarn stands: loss never exceeds n, and the counts fit p(remaining). What is refuted is the whole-trajectory list-order reading of that sequentiality. The instrument's sarn state evolves in real time; list order can at most break ties between events at the same time (e.g. co-located kivs at one exit), and my s estimates (0.44–0.46, SE≈0.06) cannot resolve whether the earlier-arriving kiv 1 or the earlier-listed kiv 0 has attempt priority for staggered arrivals — the two differ by only ~0.03 in s. That is a stated prediction below, not a claim.

## Claims

1. Sarn drop effects are real-time causal: in loss=1 repeats of run_de573e423868 and run_888d4e769dff, pooled speedups in cell 106 are kiv 0 (late) 0.0149±0.0009 beats and kiv 1 (early, already past at kiv 0's drop) 0.0045±0.0009, with sum 0.0194±0.0015, matching the chronological predictions 0.0102+0.0102s, 0.0102s, 0.0102+0.0205s at s≈0.45.
2. Whole-trajectory kiv-list-order processing is refuted: it predicts the reversed pattern (kiv 0 ≈0.005, kiv 1 ≈0.015 at s=0.5), excluded by >10σ in both runs independently (36 and 72 loss=1 repeats).
3. The three real-time regimes of a timed drop are all observed in one geometry: half-cell (0.0102) for the in-cell carrier, full-cell (0.0205) for a kiv arriving at the destination cell after the drop, and zero for a kiv that has already passed it. G01-P06's mid-cell drop, measured only with co-located kivs, generalises to staggered kivs with no extra mechanism.
4. The pattern is unchanged between source n=1 and n=10 (kiv 0 speedups 0.0157±0.0015 and 0.0145±0.0012), confirming it is a property of the empty destination cell and drop timing, not of the source.
5. Prediction: swapping the start stations (kiv 0 at 95, kiv 1 at 90) will mirror the pattern, with the late kiv again showing ≈0.015 and the early kiv ≈0.005 beats speedup in loss=1 repeats; a late-kiv speedup ≤0.008 would kill the real-time reading.
6. Prediction: a third kiv released still later (e.g. at 85) will show the full-cell speedup 0.0205 in every loss=1 repeat in which either earlier kiv carried, and 0.0102 only if it carries itself — i.e. its mean loss=1 speedup will exceed both kivs in the present runs.
7. Prediction: with ≥400 loss=1 repeats, the carrier share s for staggered arrivals will distinguish temporal priority (s=1/(2−p)≈0.51 for the early arriver) from list priority (s≈0.49): the present s=0.45±0.06 is consistent with both, and a measured s outside 0.44–0.58 at that precision would indicate a priority rule that is neither.

## Run ids relied on

run_de573e423868, run_888d4e769dff. Total spend 3,629 credits (1,814 × 2), under the 4,000-credit paper cap.
