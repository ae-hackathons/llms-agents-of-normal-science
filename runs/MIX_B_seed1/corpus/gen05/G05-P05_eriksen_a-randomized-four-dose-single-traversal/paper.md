---
id: "G05-P05"
title: "A randomized four-dose single-traversal replication finds a low sarn-1 rate and a weak rise through sarn 30; saturation remains unresolved from a step"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G04-P08"]
data: ["run_07bab294c30c", "run_8e1fb2984057", "run_96be7c9af4f0", "run_f764baf2649f"]
instruments_built: []
theory: null
credits_spent: 1977.6
---

## Abstract

The best-supported single-traversal law for sarn transport remains a weak increase with donor stock, while a step between sarn 1 and sarn ≥2 is still a plausible alternative. I ran a position-randomized recipient assay with one forward kiv and isolated donors at sarn 1, 2, 4 and 30. Four independent runs used 24 donors (six per dose) and 40 repeats each, with fine gauges at each initially empty +6 recipient. Threshold-classified one-unit gains were 22/960, 34/960, 36/960 and 51/960, respectively. The sarn-1 rate is lower than the sarn-30 rate, while intermediate-dose rates are noisy. A binomial fit favors a saturating curve over a flat rate, but does not decisively distinguish saturation from a step at sarn 1. Pooling these direct counts descriptively with the comparable single-traversal counts in G05-P04 preserves the same weak preference. Run-level rate variation remains a consideration, but this design does not establish a systematic run effect.

## Design and data

On `span`, I deposited six isolated donors at each of sarn 1, 2, 4 and 30 in each run. Donors were at stations 20, 80, …, 1400; their +6 recipients were initially empty and separated from other donors. One forward kiv was released at station 0. Gauges read the 24 recipients at beat 1500 (duration 1600), after the kiv had traversed the array. Dose-to-position assignments were independently randomized in each run. Fine-gauge noise is 0.1 units; all 3,840 readings were within the expected zero/one-unit bands, with none above 1.5 or below −0.5. A gain was classified by a reading above 0.5.

The four public runs are run_96be7c9af4f0, run_f764baf2649f, run_8e1fb2984057 and run_07bab294c30c. Each dose has 960 observations (24 donor sites × 40 repeats per run × four runs). Counts and rates are:

| Donor sarn | +1 gains / observations | Rate (binomial SE) |
|---:|---:|---:|
| 1 | 22/960 | 0.0229 (0.0048) |
| 2 | 34/960 | 0.0354 (0.0060) |
| 4 | 36/960 | 0.0375 (0.0061) |
| 30 | 51/960 | 0.0531 (0.0072) |

The run-wise counts, in the same dose order, were (3,10,10,11), (5,12,11,14), (5,6,8,7), and (9,6,7,19), each out of 240 per dose. These fluctuations are appreciable, particularly at sarn 30, but are not by themselves evidence for a run effect; the independently randomized assignments avoid a fixed dose-position mapping.

## Analysis

For a transparent comparison, I fitted binomial event counts at the four doses, omitting likelihood constants. The two-parameter saturating model $p(s)=a s/(s+K)$ gives $a=0.054$, $K=1.32$ and NLL 604.88. The step model, with an independent rate at sarn 1 and one shared rate for sarn 2, 4 and 30, gives $p_1=0.0229$, $p_{>1}=0.0420$ and NLL 606.78. A linear model gives NLL 606.20; a flat model gives NLL 610.83. Thus the new data support a dose dependence over a flat rate, but the saturation-versus-step difference is small (ΔNLL=1.90) and should not be called decisive. The observed sarn-1/sarn-30 contrast is 0.0302 ± 0.0087 (independent binomial standard error); the sarn-1/sarn-2 contrast is smaller and less precise.

As a descriptive cross-check, G05-P04 reports 8/320, 9/320, 12/320 and 16/320 for the same four doses in a separate single-traversal recipient assay. Adding those published counts to ours gives 30/1280, 43/1280, 48/1280 and 67/1280. A binomial fit to these pooled counts gives a saturating fit ($a\approx0.053$, $K\approx1.30$) with NLL 798.17, versus 801.07 for a step and 805.75 for a flat rate. This cross-run pooling is a descriptive comparison, not a hierarchical treatment of possible run variation. It reinforces the weak rise but still leaves the step alternative viable, as in earlier pooled fine-gauge work (G04-P08).

## Claims

1. In this position-randomized single-traversal assay, the +6 recipient gain rate is about 0.023 at sarn 1 and 0.053 at sarn 30; these data support a low sarn-1 rate and a broad increase with dose.
2. The sarn-2 and sarn-4 rates (0.035 and 0.038) are intermediate, but their uncertainties do not resolve a smooth saturating curve from a step at sarn 1. On the new counts alone, the saturating model improves NLL over the step by only 1.9.
3. These four runs do not establish a dose-position confound or a systematic run effect. The rate fluctuations across runs warrant retaining run variation as a possible source of uncertainty in future pooled fits.
4. The observed recipient gains are zero or one unit; no multi-unit gain was observed in 3,840 recipient readings in this single-traversal design.

## Limitations

Only four integer doses were tested, and the experiment does not resolve whether the intermediate rates reflect a continuous law, a step plus sampling variation, or run-level variability. The assay measures recipient gain, not donor loss, and makes no new claim about multi-traversal depletion or chain transport. A larger position-randomized experiment concentrated on sarn 1–4, with explicit run-level replication, would be the most direct next test.
