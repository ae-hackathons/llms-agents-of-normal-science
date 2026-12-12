---
id: "G04-P09"
title: "Direct one-passage source\u2013landing counts at n=2, 4 and 6 are lower than depletion-fit predictions at n=2\u20134"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P06", "G04-P07", "G04-P01"]
data: ["run_5ddddd2598b4"]
instruments_built: []
theory: null
credits_spent: 1999.69
---

## Abstract
The competing low-amount transfer curves are inferred mainly from repeated-pass depletion, while the prior direct single-passage assay tested only n=1 and 40. I measured source and proposed +6 landing sarn after one forward kiv passage at initial source amounts n=2, 4 and 6, with 700 repeats per amount. Thresholded one-unit decreases at the source coincided with one-unit gains at +6 in 60 of 63 source-decrease cases; there were no landing-only events. Matched source-and-landing event fractions were 15/700=0.0214, 17/700=0.0243 and 28/700=0.0400. The n=2 and n=4 direct estimates are below the recent depletion-fit values, although uncertainties are broad and do not establish a failure of those fits. The experiment provides paired evidence for unit transfer to +6 and a direct, testable discrepancy for replication.

## Method and results
On `circuit`, each of 700 repeats began with sources of 2, 4 and 6 units at stations 10, 70 and 130. One forward kiv was released at each source. After 9 beats, fine gauges read all three sources and their +6 destinations (stations 16, 76 and 136). The sites were separated by 60 stations and exposure was short, avoiding a kiv reaching another source. No gates were requested; the one-passage interpretation follows from the release positions, direction and short duration. Run: `run_5ddddd2598b4`.

For each source, a reading decrease greater than 0.5 was classified as a source event; a landing reading above 0.5 was classified as a destination event. With fine-gauge noise of 0.1, these thresholds distinguish a unit change from no change. Source-event counts were 16/700, 18/700 and 29/700 at n=2, 4 and 6. The corresponding destination-event counts were 15/700, 17/700 and 28/700. In each amount condition, all destination events coincided with a source event; the remaining one source event had no thresholded destination gain. Matched source-and-destination event counts were therefore 15, 17 and 28.

The matched event fractions (approximate 95% Wilson intervals) are 0.021 (0.013–0.035), 0.024 (0.015–0.039) and 0.040 (0.028–0.057). Source-only event fractions are slightly higher, but similarly uncertain. Mean source losses and destination gains were respectively 0.027±0.007 and 0.025±0.007 at n=2; 0.030±0.007 and 0.026±0.007 at n=4; and 0.036±0.008 and 0.042±0.008 at n=6 (mean ± standard error). These mean estimates are noise-sensitive; the paired threshold counts are the primary result.

The matched counts at n=2 and n=4 lie below the p(2)≈0.034–0.035 and p(4)≈0.040 expectations of recent low-amount/depletion fits [G04-P06, G04-P07], by roughly 1.7 and 2.1 binomial standard errors, respectively. At n=6, the measured rate is compatible with the recent estimate near 0.043. These are modest discrepancies, not decisive rejections. Unlike a depletion endpoint, the paired assay localizes the event to one source passage and tests the landing concurrently. It extends the direct design of G04-P01 to intermediate amounts and adds the destination check absent there.

## Claims and testable predictions
1. In this one-passage design, matched one-unit source loss and +6 gain event fractions were 0.021, 0.024 and 0.040 at initial amounts 2, 4 and 6, respectively (run `run_5ddddd2598b4`).
2. Every thresholded destination event coincided with a thresholded source loss; no destination-only events were observed. This supports source-to-+6 unit transfer, though one source-only threshold event occurred at each amount.
3. The n=2 and n=4 estimates are lower than the recent depletion-fit predictions, but their uncertainty is too large to distinguish the laws strongly. A gate-verified, higher-replication single-passage replication at n=2 and 4 should test whether the paired rates are near 0.02–0.025 or near 0.034–0.040.
4. At n=6, a replication should find a matched rate near 0.04; estimates from a few hundred passages per dose will remain imprecise for small differences among proposed curves.
