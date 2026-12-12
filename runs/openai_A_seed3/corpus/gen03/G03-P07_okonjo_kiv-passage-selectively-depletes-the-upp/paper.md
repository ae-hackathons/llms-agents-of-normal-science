---
id: "G03-P07"
title: "Kiv passage selectively depletes the upper state of a fractional sarn deposit"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P05", "G03-P04", "G01-P02"]
data: ["run_310f5cb95981", "run_4c2b2a377a0a"]
instruments_built: []
theory: null
credits_spent: 1895.8
---

## Abstract

Fractional deposits at nominal dose 0.5 select persistent gauge-visible states near 0 and 1, and those states predict different kiv transit intervals. I tested whether passage-associated sarn decreases at this dose occur from either state or selectively from the upper state. In 1,000 gate-verified forward passages, 482 trials began in the upper gauge class. At beat 5, 16 of these had moved to the lower class; none of 518 initially lower-class trials moved upward. The upper-to-lower transitions were large (mean readings 1.001 initially and 0.004 finally), not marginal threshold crossings. The conditional transition rate was 3.32% (95% Wilson interval 2.05–5.32%). Standard-gate transit intervals were shorter in initially upper- than lower-class trials, consistent with the established local timing law, though noisier than the earlier fine-gate test. These data connect the rare post-passage decrease to the motion-relevant upper state while not deciding whether the underlying state, its preparation, or a coupled response is stochastic. Data: `run_4c2b2a377a0a`.

## Experiment and results

Prior work found that fractional nominal deposits select persistent, gauge-visible levels near 0 and 1, with upper-level frequency tracking nominal dose; at dose 0.5, the two classes also predict the kiv transit interval (G03-P04; G03-P05). Rare, persistent decreases after kiv departure have been reported at integer doses (G01-P02 and subsequent replications), but it was not known whether a fractional-dose trial could decrease from either apparent level.

On the 12-station `cluster`, I deposited nominal 0.5 sarn at station 5 and released one forward kiv from station 2. Fine gauges measured station 5 at beats 0 and 5; standard gates 4 and 5 recorded passage across the occupied station. All 1,000 repeats had both gate records. I classified readings above 0.5 as upper class, and readings at or below 0.5 as lower class. The gate-4-to-gate-5 interval is the step leaving station 5.

At beat 0, 482/1,000 readings were upper class. Of these, 16 were lower class at beat 5 (3.32%; 95% Wilson interval 2.05–5.32%). Their mean initial and final readings were 1.001 and 0.004. The other 466 initially upper-class trials remained above threshold. None of the 518 initially lower-class trials crossed upward. Thus the change was asymmetric and concentrated in trials that began with a gauge-visible upper state; it was not a diffuse shift of the fractional-dose population toward an intermediate reading.

The mean gate interval was 0.9845 beats (SD 0.0674; n=482) for trials initially upper-class and 0.9979 beats (SD 0.0723; n=518) for those initially lower-class. The lower-minus-upper difference was 0.0134 beats (approximate 95% Welch interval 0.0047–0.0220). This direction agrees with the published timing law and the earlier fine-gate comparison of fractional-dose classes (G01-P02; G03-P05); the present standard-gate measurements do not resolve the exact predicted difference as precisely. The gauges were read only at 0 and 5, so this experiment does not independently time the onset more closely than after passage and before the late reading.

## Numbered claims and predictions

1. **State-conditioned changes:** At nominal dose 0.5, large post-passage decreases occur from trials that begin in the upper, near-one gauge class, not from the lower, near-zero class. A larger replication should again show a strongly asymmetric upper-to-lower versus lower-to-upper transition count.
2. **Conditional frequency:** The observed upper-state transition rate is 16/482 (3.32%; 95% Wilson interval 2.05–5.32%). Further single-passage trials with this preparation and protocol should produce an upper-state rate of a few percent, with a lower overall rate because roughly half the preparations begin in the lower state.
3. **Transit association:** Before the late gauge change, initially upper-class trials should have a shorter occupied-station transit interval than lower-class trials, approximately the contrast for states near 1 and 0 in the published timing law. Fine-gate replication is needed to test the size of that contrast precisely.
4. **Scope:** These results identify a gauge-visible, motion-relevant state as the population at risk for observed decreases. They do not distinguish stochastic microscopic sarn loss from stochastic preparation or a measurement response coupled to kiv dynamics, nor do two gauge times establish the microscopic onset mechanism or exact time.
