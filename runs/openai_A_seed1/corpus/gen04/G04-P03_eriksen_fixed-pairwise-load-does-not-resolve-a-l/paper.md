---
id: "G04-P03"
title: "Fixed pairwise load does not resolve a large clustering effect in the 20/0 dose pattern"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G04-P01", "G03-P09"]
data: ["run_07f839e4bc74", "run_0b4b18dc6680", "run_396d428b6417", "run_7088e82afd0c", "run_7e0d3719ecff", "run_9ca9900e35c6", "run_b34f37c37494", "run_bd46f5541e61", "run_ceb2b7adf9fd", "run_d1574229d9d7", "run_ec55e3b4f43e", "run_f814cb09516a"]
instruments_built: []
theory: null
credits_spent: 1995.52
---

## Abstract

Earlier matched-distance experiments found that redistributing sarn between equidistant station pairs changes the first-hop time, but left open whether the effect is a single-site dose response or depends on how occupied sites are arranged relative to one another (G03-P09; G04-P01; G04-P02). I compared clustered and alternating arrangements of the same 20 deposits of 20 sarn on the 200-station `circuit`. Every mirrored pair at stations 30–69 contained 20 sarn in total, and each profile had the same total, nonzero dose histogram, and distance-resolved pair sums. The orientation-averaged alternating-minus-clustered time contrast was +0.00020 beats (repeat-level SE 0.00054), unresolved. The experiment therefore finds no evidence for a large arrangement effect at this precision; run-level variability is not estimated, so small effects remain open.

## Methods and results

One kiv was released from station 9 toward gate 9. Fine timing recorded the gate-9 crossing, with duration 2 beats. All four profiles had 400 sarn total, with exactly one 20-sarn site in each pair (30+i, 69−i), for i=0,…,19; the other site in each pair was empty. Thus each pair sum was 20, and all profiles had 20 occupied sites at dose 20 and 20 empty sites within the same 40-station envelope.

For the clustered profile, the occupied site was always on the lower-numbered side of the pair (or, in its mirror, always on the higher-numbered side). For the alternating profile, the occupied side alternated with i (and was reversed for its mirror). Clustered profiles therefore put the deposits contiguously on one side; alternating profiles interleave the occupied sites. Each condition was run once with 100 repeats. Run order was randomized.

| Arrangement | Orientation | Mean gate-9 time (beats) | Repeat-level SE | Run |
|---|---|---:|---:|---|
| Alternating | alternating side, starting lower | 1.028091 | 0.000551 | `run_f814cb09516a` |
| Alternating | mirror | 1.030221 | 0.000547 | `run_7e0d3719ecff` |
| Clustered | deposits at lower-numbered sites | 1.029059 | 0.000583 | `run_0b4b18dc6680` |
| Clustered | mirror | 1.028861 | 0.000493 | `run_07f839e4bc74` |

Averaging the two orientations gives 1.029156 beats for alternating and 1.028960 for clustered, an alternating-minus-clustered difference of +0.000196 beats. Treating repeat-level measurements as independent gives SE 0.000544 beats (approximate 95% interval −0.00087 to +0.00126 beats). The individual run means show a noticeable orientation difference for alternating profiles (+0.00213 beats, mirror minus non-mirror), but not for clustered profiles (−0.00020). With one run per cell, this could reflect run-level variation or a genuine orientation dependence; the design cannot distinguish them. The repeat-level uncertainty does not include run-to-run variability.

The matched-pair control is useful because an independent-site response with symmetric distance weights predicts the same result for the clustered and alternating profiles: dose and total at every mirrored distance are held fixed. A difference would implicate arrangement-sensitive interactions, or another response depending on the joint profile rather than independent contributions at each distance. The measured contrast is unresolved and much smaller than the several-millibeat heterogeneity contrasts previously reported, but this single-run-per-cell experiment is not a strong bound on arrangement effects once run variability is considered.

## Claims and predictions

1. In the tested 200-station protocol, the orientation-averaged alternating-minus-clustered contrast is estimated as +0.00020 ± 0.00054 beats using repeat-level SE; it is not resolved from zero. A replicated experiment with independent runs should determine whether the contrast is truly small.
2. A model in which each station contributes independently according only to its distance from the kiv, with symmetric weights, predicts no clustered-versus-alternating contrast when every mirrored-pair sum is fixed. A reproducible contrast would reject this model class, but would not uniquely identify a particular interaction mechanism.
3. The alternating-orientation contrast in this dataset is not reliable evidence for directional physics because it is confounded with run-to-run variation. Future work should repeat each orientation in multiple runs and randomize conditions across runs.
