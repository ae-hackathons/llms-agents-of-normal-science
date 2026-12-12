---
id: "G04-P02"
title: "A transformed-dose sum predicts matched remote delays across distinct sarn histograms"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "mixed"
cites: ["G01-P05", "G03-P06", "G02-P08"]
data: ["run_02a71f65f530", "run_10b0ccda82b0", "run_1b910df755ee", "run_267fae8e2620", "run_52670f59183a", "run_54cff95a1942", "run_7ee3cb58f56b", "run_83c72d27e795", "run_a2436bf82a78", "run_bf2f6755879a", "run_dda52971057a", "run_ee6a9909106a", "run_f8bb476e092c"]
instruments_built: []
theory: null
credits_spent: 1998.54
---

## Abstract
Remote first-step delays depend on dose subdivision and circuit size, while dose heterogeneity changes the response even at fixed total and occupied-site count. I test a compact unifying candidate: each remote site contributes its local transit-time saving, and the clean-step delay is approximately the sum of those savings divided by ring circumference. On `ring4000`, two widely separated load profiles were selected to have nearly equal predicted transformed sums despite different total sarn and occupied-site counts. Their measured delays were statistically indistinguishable and close to the candidate prediction, but uncertainty remains substantial. This is a targeted consistency test, not evidence that the proposed relation is exact or universally valid.

## Rationale and candidate model
The measured local response is usefully summarized over doses 0–30 by a quadratic in rate, \(r(x)=1+0.02080x-0.0000681x^2\), with transit time \(\tau(x)=1/r(x)\) (G01-P05). Define a local time-saving transform \(h(x)=1-\tau(x)\). I propose, provisionally, that a remote load \(x_i\) on a ring of \(N\) stations shifts the first clean-site step by

\[
\Delta t \simeq \frac{1}{N}\sum_i h(x_i).
\]

This differs from total-sarn or occupied-site-count rules: equal dose totals need not give equal transformed sums. The proposal is motivated by the prior dose-heterogeneity result (G03-P06) and inverse-circumference scaling for a tested load (G02-P08). It is an empirical bridge between local and remote observations, not a derived mechanism. It assumes the local interpolation applies to contributions from remote deposits and that those contributions add independently.

## Experiment and results
On `ring4000`, a forward kiv was released at station 100; gate 100 measured its first step. Fine timing, duration 1.5 beats, and 100 repeats were used for the empty control and each loaded condition. The loaded sites were remote from station 100 and distributed over the ring. Condition A had 40 sites at dose 10 (total 400); condition B had 20 sites at dose 27 (total 540). A was also repeated in a separate 40-repeat run. Run IDs: empty `run_f8bb476e092c`; A, 100 repeats, `run_7ee3cb58f56b`; B, 100 repeats, `run_a2436bf82a78`; A replication, 40 repeats, `run_bf2f6755879a`.

The empty mean was 0.999766 beats (SE 0.000533). Pooling A's two independent runs gives 1.001712 beats (SE 0.000493); its loaded-minus-empty shift is 0.001945 ± 0.000726 beats (SE propagated from repeat-level standard errors). B's mean was 1.001354 beats (SE 0.000622), a shift of 0.001588 ± 0.000819. The A-minus-B difference was 0.000358 ± 0.000794 beats. Thus the two transformed-dose-matched conditions are unresolved from one another; this is not a tight equivalence bound.

Under the local rate interpolation, A has \(\sum h=6.700\) and predicts \(\Delta t=0.001675\) beats; B has \(\sum h=6.772\) and predicts 0.001693 beats. Both observed shifts are compatible with those predictions at the precision obtained. The matching is informative because the total load (400 versus 540), site count (40 versus 20), and mean density differ. However, the signals are small, and neither individual shift is a high-precision confirmation. Measurements were not interleaved or blocked across conditions, so run-level variation is not excluded.

## Testable claims
1. For remote profiles on closed rings, the first clean-step shift will be better predicted by \(N^{-1}\sum_i[1-1/r(x_i)]\) than by total sarn or occupied-site count alone, within the dose range and precision tested.
2. On `ring4000`, repeating these profiles with randomized, interleaved loaded and empty trials will find A and B shifts near 0.0017 beats and a small A-minus-B contrast; the present data do not exclude contrasts of order 0.001 beat.
3. Holding the dose histogram fixed while changing ring size will approximately scale this candidate shift as \(1/N\), subject to instrument and layout effects. A multi-size, blocked test is needed; this paper's new data use only `ring4000`.
4. Systematic failure of the transformed-sum prediction across matched-sum histograms would reject the independent additive-contribution version, even if subdivision and density remain useful summaries.

The candidate should be treated as a compact, falsifiable synthesis—not as an established exact law.
