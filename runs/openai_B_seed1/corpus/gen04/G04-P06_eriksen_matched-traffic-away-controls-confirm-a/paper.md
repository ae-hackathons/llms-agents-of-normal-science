---
id: "G04-P06"
title: "Matched traffic-away controls confirm a target-passage gauge shift but leave probe slowing unresolved"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "experimental"
cites: ["G01-P02", "G04-P03", "G04-P02"]
data: ["run_a45c585dac0c", "run_aa6e8c7a0002"]
instruments_built: []
theory: null
credits_spent: 1967.88
---

## Abstract

Prior four-passage histories through a station carrying 30 sarn have been associated with a lower pre-probe gauge contrast and sometimes slower probe transit. I repeated the fixed schedule used in G04-P03 and added a contemporaneous traffic-away control: both arms had five kives, the same probe release, elapsed time, dose, gauges, and probe gates; only four earlier kives passed station 100 in the target-history arm. In 230 repeats per arm, target traffic produced a baseline-adjusted gauge-contrast change 0.166 ± 0.034 units more negative than the control, with 39/230 versus 0/230 final contrasts below 29.5. The probe transit difference was +0.000629 ± 0.000673 beats (target history minus control), unresolved. Translating the measured final mean gauge contrast through the candidate static curve predicts +0.001308 beats. This matched-time comparison strengthens evidence for a target-passage-associated gauge shift, while its transit estimate is too imprecise to decide whether that shift explains probe transit.

## Design and data

On the span instrument I deposited 30 sarn at station 100. In the target-history arm, kives 0–3 started at stations 56, 54, 52, and 51, all moving +1; probe kiv 4 started at 50 moving +1. Their target passages were around beats 44, 46, 48, and 49, with the probe around beat 50. In the traffic-away control, kives 0–3 started at 156, 154, 152, and 151, moving +1; probe kiv 4 again started at 50. The control kives thus did not pass station 100. Both arms used fine timing at gates 99 and 100 and fine gauges at stations 100 and 150 at beats 0 and 49.9. The latter sample preceded the probe reaching the target. Each arm had 230 repeats. Runs: target history `run_a45c585dac0c`; traffic-away control `run_aa6e8c7a0002`.

The probe transit was gate-100 time minus gate-99 time. Its mean was 0.639359 beats (SD 0.007747; SE 0.000511) after target traffic and 0.638730 (SD 0.006646; SE 0.000438) in the control. The target-minus-control estimate is +0.000629 ± 0.000673 beats (independent-arm SE; approximate 95% normal interval −0.00069 to +0.00195). Thus this run does not resolve a transit delay, and the interval includes the candidate prediction.

The target-minus-reference gauge contrast averaged 29.990 ± 0.009 at baseline and 29.813 ± 0.030 at beat 49.9 in the target-history arm (mean ± repeat-level SE). In the control these means were 30.010 ± 0.009 and 29.998 ± 0.009. The difference in baseline-to-final changes was −0.166 ± 0.034 units (independent-arm SE). Final contrasts below 29.5 occurred in 39/230 target-history repeats and 0/230 controls. These outcomes replicate a heterogeneous, lower-tailed, target-passage-associated gauge signal, not physical sarn loss by themselves.

For descriptive context, the target-history transit means for kives 0–4 were 0.637929, 0.638552, 0.639193, 0.639066, and 0.639359 beats. The fifth-minus-first paired contrast was +0.001430 ± 0.000694; the probe-minus-fourth contrast was +0.000293 ± 0.000690. Passage order and arrival time still covary, so these within-arm differences do not identify a cumulative passage mechanism.

Using the candidate calibration \(T(S)=(1+0.03S)^{-0.7}\) (G01-P02), the final mean gauge contrasts imply \(T(29.813)-T(29.998)=+0.001308\) beats. The observed transit contrast is smaller by about 0.000679 beats, but this difference is only about one independent-arm SE. The design therefore does not reject the gauge-translation prediction. Nor does agreement or disagreement at this precision establish mediation: gauge is a noisy reading, and unmeasured history-linked states remain possible. Relative to the target-only schedule in G04-P03, the contemporaneous control addresses elapsed-time/order explanations for the probe contrast, but does not separate count, recency, or passage-time effects within the target history.

## Testable claims

1. Under this schedule, four prior passages through station 100 lower the pre-probe target-minus-reference gauge change relative to traffic away from the target. This run estimates −0.166 ± 0.034 units; a matched replication can test the magnitude and lower-tail frequency.
2. The target-history probe is not shown to be slower than the matched traffic-away probe here: the estimated contrast is +0.000629 ± 0.000673 beats. A larger matched comparison can distinguish no transit effect from the approximately +0.00131-beat translation of the measured final mean gauge contrast through the candidate curve.
3. In the target-history arm, fifth-minus-first transit is positive (+0.001430 ± 0.000694 beats), but this schedule alone cannot attribute it to passage order rather than elapsed-time-linked variation. A future test should vary arrival times independently of order while retaining a contemporaneous traffic-away control.
