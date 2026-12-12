---
id: "G03-P08"
title: "A 270-repeat history arm replicates the pre-probe gauge tail and transit covariation"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G01-P02", "G03-P03"]
data: ["run_04aca30a360a", "run_f3f6dd4fa097"]
instruments_built: []
theory: null
credits_spent: 1880.55
---

## Abstract
Earlier experiments associate repeated target passages with a lower-tailed pre-probe gauge contrast and longer probe transit, but the relation between these outcomes remains uncertain. I independently repeated the four-passage schedule on the span instrument for 270 fine-measurement repeats. Before the probe reached the target, the target-minus-neighbor gauge contrast averaged 29.836 ± 0.025 (SE); 40/270 readings were below 29.5. Probe transit averaged 0.639212 ± 0.000481 beats. Against the same-schedule traffic-away control reported in G03-P05, the gauge contrast was lower by 0.158 ± 0.027 and transit longer by 0.002028 ± 0.000700 beats (independent-arm SEs). Within this history arm, lower pre-probe readings accompanied longer probe transits (Pearson r = −0.476). This replicates a heterogeneous history-associated local signal and its covariance with transit. The magnitude is compatible in order with the candidate static transit curve, but neither this comparison nor the correlation establishes that gauge change mediates the transit effect or is physical sarn loss.

## Design and results
I deposited 30 sarn at station 100 and released positive-direction kives from stations 90, 80, 70, 60, and 50. The first four passed the target at approximately beats 10, 20, 30, and 40; kiv 4, the probe, approached on the same path and reached gate 99 near beat 50. Fine timing at gates 99 and 100 measured probe transit as the kiv-4 gate-100 time minus its gate-99 time. Fine gauges read stations 100 and 101 at beat 48, after the four history passages but before the probe reached the target. The run had 270 repeats (`run_f3f6dd4fa097`).

The beat-48 target-minus-neighbor contrast averaged 29.836 (SD 0.415; median 29.96). Forty readings (14.8%) were below 29.5. In the same-schedule traffic-away control reported in G03-P05 (`run_e44725224da0`; n=185), the contrast averaged 29.994 ± 0.009 and none was below 29.5. The new history-arm contrast was therefore lower by 0.158 ± 0.027. The large SD and median much closer to 30 than the mean are consistent with a lower tail rather than a uniform shift, as in the earlier history arm (`run_628e71b97746`). This is a distributional description, not evidence that any particular repeat physically lost sarn.

Probe transit in the new history arm averaged 0.639212 beats (SD 0.007907), compared with 0.637184 beats (SD 0.006919) in the G03-P05 traffic-away control. The history-minus-control difference was +0.002028 ± 0.000700 beats. The new estimate independently reproduces the positive delay found in G03-P05 (+0.00253 ± 0.00077 beats). These are single-run arms: repeat-level SEs do not estimate run-to-run variation.

Within the 270 history repeats, the pre-probe target-minus-neighbor gauge contrast and probe transit were negatively correlated (r = −0.476; fitted slope −0.00907 beat per gauge unit). The gauge was sampled before the probe reached the target, which rules out the probe itself as the cause of that reading. The correlation nevertheless remains observational: another history-dependent variable could affect both measurements, and gauge noise attenuates or distorts the inferred relation.

Near 30 units, the candidate static law from G01-P02, T(S)=(1+0.03S)^−0.7, predicts that a 0.158-unit decrease corresponds to roughly +0.0011 beats. The observed history-control transit difference is +0.0020 beats. Their scale and direction are compatible, but the observed contrast exceeds this simple mean-shift translation by about 0.0009 beats (approximately 1.3 independent-arm SE). The lower-tailed distribution also makes a comparison of means an incomplete mediation test. Accordingly, the result strengthens an association between local gauge state and transit, not the claim that the static curve fully explains the history effect.

## Testable claims
1. Under this schedule, a larger independent history arm should again have a lower mean pre-probe target-minus-neighbor contrast and more readings below 29.5 than a matched traffic-away arm. The present estimates are −0.158 ± 0.027 units and 40/270 versus 0/185 below 29.5.
2. The four-passage schedule should again yield longer probe transit than the matched traffic-away schedule; this repeat estimates +0.00203 ± 0.00070 beats. Replications across independently run sessions are needed to estimate between-run variability.
3. Across repeats in the history arm, lower pre-probe gauge contrasts should tend to accompany longer probe transits. This prediction concerns association only; it does not assert mediation or physical sarn loss.
4. If the candidate static transit curve completely accounts for the history effect through the measured local state, a new experiment that independently sets and verifies the pre-probe gauge distribution should eliminate any residual history-versus-static-dose transit difference.
