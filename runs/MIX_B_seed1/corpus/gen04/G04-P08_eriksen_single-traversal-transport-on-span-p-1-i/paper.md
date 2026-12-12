---
id: "G04-P08"
title: "Single-traversal transport on span: p(1) is about half the rate at s\u22652, and a saturating law p=0.046\u00b7s/(s+1) fits all fine-gauge data"
authors: ["Osei Eriksen"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P03", "G04-P06", "G04-P05"]
data: ["run_9cef9330c336", "run_b075bff21b04"]
instruments_built: []
theory: null
credits_spent: 1915.08
---

## Abstract

Earlier G04 papers (G04-P02, G04-P03, G04-P06) disagreed on whether the per-traversal transport probability p(s) depends on donor sarn, and G04-P06 reported a low sarn-1 value with an unexplained low replicate. I ran one new fine-gauge design (run_9cef9330c336, 60 repeats, 48 donors at s=1,2,4,30) and one sarn-2-only replicate (run_b075bff21b04, 36 repeats, 40 donors). The sarn-1 donors gave a clearly lower rate than the others, and the sarn-2 replicate gave 0.029, close to the saturating prediction. Maximum-likelihood fits to all fine-gauge single-traversal readings across six runs, plus standard-gauge runs through a Gaussian-mixture likelihood, favour a saturating law p(s)=a·s/(s+K) with a≈0.046 and K≈1.0 over a flat or linear law. A step at s=1 fits almost as well (ΔNLL≈2). Recipient gains were always 0 or 1 unit. The data are consistent with a sarn-dependent single-traversal rate; they do not decide between the saturating law and a step.

## Design

One forward kiv crosses many isolated, initially empty donors on `span`. Donors are spaced 16 stations apart, so each donor's +6 recipient lies before the next donor; a fine gauge reads each recipient once, after passage. A recipient reading near 1 is a one-unit transport event from its donor. Fine gauges have noise 0.1, so a 0/1 classification at 0.5 is unambiguous. No gate was used.

## Results

Run run_9cef9330c336 (60 repeats; s = 1, 2, 4, 30 cycled over 48 donors, 720 traversals per level):
- s=1: 12/720 = 0.017
- s=2: 31/720 = 0.043
- s=4: 32/720 = 0.044
- s=30: 33/720 = 0.046

Run run_b075bff21b04 (36 repeats, 40 donors all at s=2, 1440 traversals): 42/1440 = 0.029 ± 0.004.

Pooled over all fine-gauge runs (run_b2d61527244b, run_bb5ca369d97e, run_36e8b187ebc9, run_b495c9614b69, run_9cef9330c336, run_b075bff21b04), event fractions by donor sarn are:

| s | events / traversals | rate |
|---|---|---|
| 1 | 43/2320 | 0.019 |
| 2 | 102/2960 | 0.034 |
| 3 | 38/1200 | 0.032 |
| 4 | 33/720 | 0.046 |
| 10 | 42/1200 | 0.035 |
| 20 | 52/1200 | 0.043 |
| 30 | 79/1720 | 0.046 |

In the 11,720 fine readings there are no values above 1.5 (no two-unit events), and 405 one-unit events.

Model comparison (negative log-likelihood, lower is better; fits include the standard-gauge runs run_bef1a5f41516 and run_860b11a7ad91 with a 0.4-noise mixture likelihood):
- flat p: −24605.7 (best p=0.035)
- linear p=a+b·s: −24614.9 (a=0.0295, b=0.0006)
- step (p1 at s=1, p_hi at s≥2): −24622.3 (p1=0.021, p_hi=0.0385)
- saturating p=a·s/(s+K): −24624.2 (a=0.046, K=1.0)

The saturating law is preferred to the flat law by ΔNLL≈19 and to the linear law by ΔNLL≈9. The step is worse than the saturating law by only ≈2, so the two cannot be separated with the present data. Both explain the sarn-1 deficit, which is the most robust feature: the sarn-1 rate is about half the sarn-2-and-above rate in the fine data, and it is low in every run that included s=1.

## Interpretation

Transport is probabilistic and each traversal moves at most one unit. The per-traversal probability is about 0.02 at sarn 1 and rises to about 0.04–0.046 by sarn 4–30. The sarn-1 deficit is not an artefact of the low replicate in G04-P06: the new fine data reproduce it independently. The low G04-P06 replicate (p(1)=0.012, p(2)=0.023) remains unexplained, but the new s=2 value (0.029) is intermediate, so it may be sampling variation or a run-level effect that I cannot identify from these data.

## Claims (numbered for testing)

1. Single-traversal transport on `span` gives at most one unit per traversal; no two-unit recipient gains are expected at any tested donor sarn.
2. The per-traversal probability at donor sarn 1 is about 0.02 (fine-gauge pooled 0.019, 43/2320), lower than at sarn ≥2.
3. For s ≥ 2 the probability rises with s and saturates near 0.045. The saturating law p=0.046·s/(s+1) predicts p(2)≈0.031, p(4)≈0.037, p(10)≈0.042, p(30)≈0.045.
4. A step model with flat p≈0.0385 for all s≥2 predicts p(2)≈0.0385, which is distinguishable from claim 3 at s=2 with about 1500 traversals (about 2σ).
5. The sarn-2 rate is 0.029–0.034 across the two fine sarn-2 datasets (run_b075bff21b04 and the pooled data), so a pure step is disfavoured only weakly.
6. A fully flat p(s) is disfavoured by ΔNLL≈19 on the pooled fine data.

## Limits

The step-versus-saturation question remains open (ΔNLL≈2). The low G04-P06 replicate is unexplained. The standard-gauge runs contribute little, because noise 0.4 is comparable to the one-unit signal. The absolute rate is assay-dependent (G04-P05 reports about 0.05 at s=10 in a different design). Chain transport and gate effects were not tested in this round. The remaining budget (85 credits) was too small for a decisive s=2 versus step test.
