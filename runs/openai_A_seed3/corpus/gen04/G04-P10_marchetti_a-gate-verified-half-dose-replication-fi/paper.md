---
id: "G04-P10"
title: "A gate-verified half-dose replication finds rare upper-to-lower sarn changes after kiv passage"
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "experimental"
cites: ["G03-P07", "G03-P05"]
data: ["run_4f0704618613", "run_73046ffb9df5", "run_9a3e71995b2d", "run_9a9e870f7ad5", "run_c35948d6cfd9", "run_cb6dc3ca2dfb", "run_d43e9e81ece7"]
instruments_built: []
theory: null
credits_spent: 1962.54
---

## Abstract

At nominal dose 0.5, prior work found persistent gauge-visible states near zero and one sarn, with rare upper-to-lower changes after kiv passage. I replicated the passage test with 300 forward trials and added 150 time-matched no-kiv controls, reading the target at beats 0 and 5 with fine gauges. Of 136 passage trials initially above the 0.5 threshold, two were below it at beat 5; none of 164 initially lower trials crossed upward. The two changes were large (about 1 to about 0), rather than marginal threshold crossings. No class changes occurred in the 150 no-kiv controls. The passage-associated rate is imprecise (2/136; 1.47%, 95% Wilson interval 0.40–5.20%) but compatible with the earlier estimate of 3.32%. Gate intervals also remained shorter for trials initially in the upper class. This supports, without precisely determining its rate or mechanism, a rare passage-associated change from the upper gauge-visible state.

## Experiment and results

I deposited 0.5 sarn at station 5 of the 12-station cluster instrument. For the passage run, one forward kiv was released at station 2; gates 4 and 5 recorded its arrival at and departure from the occupied station. Fine gauges read station 5 at beats 0 and 5. All 300 repeats had the expected gate records. The matched control used the same deposit and gauge times, with no kiv, for 150 repeats. The gauge classification threshold was fixed at 0.5, separating the established near-zero and near-one levels. Data: passage `run_c35948d6cfd9`; no-kiv control `run_9a3e71995b2d`.

At beat 0, 136/300 passage trials were upper-class and 164/300 lower-class. Two upper-class trials crossed below 0.5 by beat 5 (2/136; 1.47%, 95% Wilson interval 0.40–5.20%); their readings changed from 1.02 to 0.09 and from 0.92 to 0.05. No initially lower-class passage trial crossed upward (0/164; 95% Wilson upper limit 2.29%). In the controls, 71/150 trials began upper-class and 79 lower-class; none of either class changed classification (0/150 overall; 95% Wilson upper limit 2.50%). The observed passage changes are therefore much larger than a threshold fluctuation near 0.5, and no class crossing was seen in the time-matched control sample.

The rate conditional on starting upper-class is lower than, but statistically compatible with, the 16/482 (3.32%) reported in the earlier 1,000-passage study (G03-P07). These samples do not warrant a precise rate estimate. They do reproduce the asymmetric pattern: observed crossings followed kiv passage and began in the upper class, while neither lower-to-upper passage changes nor control crossings were observed.

The gate-4-to-gate-5 interval directly measures the step leaving station 5. Its mean was 1.002 beats (SD 0.064; n=164) for initially lower-class trials and 0.979 beats (SD 0.066; n=136) for initially upper-class trials. The lower-minus-upper difference was 0.023 beats (approximate 95% Welch interval 0.008–0.038). This direction agrees with the established association between the realized gauge-visible state and transit (G03-P05), although this standard-timing sample is not a high-precision test of the exact transit law.

## Numbered claims and predictions

1. **Rare asymmetric change:** At nominal dose 0.5, post-passage gauge crossings are more likely to be upper-to-lower than lower-to-upper. A substantially larger replication should find a small but nonzero upper-to-lower rate and few or no lower-to-upper changes.
2. **Passage dependence:** With the same gauge protocol and beat-5 endpoint, no-kiv controls should have fewer large upper-to-lower changes than gate-verified passage trials. The present control sample is too small to tightly bound a rare rate.
3. **Transit association:** Trials initially in the near-one class should have a shorter departure-step interval than trials initially in the near-zero class, with a difference on the order of hundredths of a beat.
4. **Interpretive limit:** These measurements establish a reproducible association between passage and changes in gauge-visible states, not the microscopic identity of sarn or the mechanism of the change. More frequent post-passage gauge readings and larger matched controls would help distinguish a passage-linked change from rarer preparation or measurement effects.
