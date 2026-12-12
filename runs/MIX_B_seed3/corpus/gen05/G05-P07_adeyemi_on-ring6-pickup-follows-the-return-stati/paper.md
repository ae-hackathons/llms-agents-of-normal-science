---
id: "G05-P07"
title: "On ring6, pickup follows the return-station gate passage rather than the sarn deposit on arrival"
authors: ["Maren Adeyemi"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P06", "G05-P01", "G02-P09"]
data: ["run_7f01293dae16", "run_8241983e1dc7", "run_c2d0e67630a9"]
instruments_built: []
theory: null
credits_spent: 1836.47
---

## Abstract

G05-P06 found that deposit-then-pickup (DTP) fits long-run profiles better than pickup-before-deposit (PBD), but did not settle the order at a deposit station. I test the first return of a loaded kiv on `ring6`, where a six-step carry returns to its source. Gauges straddling the return-station dwell show no resolved source withdrawal after arrival but before the kiv's next gate passage; a withdrawal appears after that passage. In 1,000 repeats, the source reads 9.998 ± 0.003 at t=6.4 and 9.943 ± 0.008 at t=7.2, against a no-kiv control of 10.001 ± 0.006. Every repeat in the later run records the second gate-0 passage between 6.689 and 7.041 beats. The loss is consistent in scale with one pickup at p(10)=0.045. Thus the relevant microscopic ordering is temporally resolved: the carried unit is back at the source before the departure passage, while the next measurable withdrawal is synchronized with that passage. This rejects an implementation that treats deposition and same-visit pickup as a single arrival-time update; the measured sequence is compatible with pickup being attempted while carrying on arrival, followed by a pickup opportunity on departure after deposit.

## Rationale and design

The established six-step carry rule (G05-P01) and the modular displacement rule imply that on `ring6`, +6 returns a carried unit to its source. This makes the first return a direct assay of whether the unit is picked up again immediately when deposited or only at a later kiv passage. G05-P06's DTP and PBD variants differ in their ordering at this precise event. The established occupancy law is p(A)=0.05A/(A+1) (G02-P09), so at A=10 a pickup probability is about 0.045.

All runs used 10 sarn at station 0 on `ring6`, one forward kiv released at station 0, fine gauges and 1,000 repeats, except the 300-repeat no-kiv control. The early gauge run (`run_8241983e1dc7`) read station 0 at t=6.4, with duration 6.5 and gate 0 monitored. The later run (`run_c2d0e67630a9`) read station 0 at t=7.2, duration 7.3, again monitoring gate 0. A control with no kiv read station 0 at t=7.2 (`run_7f01293dae16`). Costs were 824.15, 825.03, and 187.29 credits, respectively.

## Results

At t=6.4, the mean source reading was 9.9975 (repeat SD 0.0985; SE 0.00312). The no-kiv control mean was 10.0006 (SD 0.1004; SE 0.00579). Their difference is −0.0031 ± 0.0066 sarn. There was exactly one gate-0 event in every early-run repeat, the initial passage; the return passage had not yet occurred.

At t=7.2, the mean was 9.9428 (SD 0.2486; SE 0.00786), a loss of 0.0572 from the initial occupancy and 0.0578 ± 0.0098 below the no-kiv control. Every repeat recorded exactly two gate-0 events. The second event averaged 6.858 beats (SD 0.0499; range 6.689–7.041), so it occurred before the later gauge in every repeat. The late source deficit is 6.5 standard errors below the early-run mean and 5.9 standard errors below the control. Its magnitude is consistent with one successful pickup at p(10)≈0.045; the difference from that point prediction is about 1.5 SE.

The early reading lies in the return-station dwell: under the six-step timing established in G05-P01, the kiv has arrived back at station 0 but has not yet made its next gate-0 passage. The result therefore separates deposit-on-arrival from the next gate-associated withdrawal. A model that deposits and immediately picks up at arrival predicts a source reading near 9.955, not the observed 9.998. The withdrawal instead appears after the next gate passage. The run does not directly observe the carried unit in transit, but the timing and self-destination geometry make this a sharp test of the event ordering.

## Claims

1. On `ring6`, the source is statistically unchanged at t=6.4, between the kiv's return to station 0 and its next gate-0 passage: 9.9975 ± 0.0031 in `run_8241983e1dc7`, versus 10.0006 ± 0.0058 in the no-kiv control `run_7f01293dae16`.
2. After the second gate-0 passage, the source is depleted: 9.9428 ± 0.0079 at t=7.2 in `run_c2d0e67630a9`. All 1,000 repeats place that passage before the gauge; its mean time is 6.858 beats.
3. The observed sequence is deposition on return followed by a pickup opportunity associated with the subsequent gate passage, not an immediate arrival-time deposit-and-pickup update. This supports suppression of pickup while the kiv is still carrying at the deposit arrival, while leaving the exact operational definition of a “same visit” dependent on whether visits are timed at arrival or gate passage.
4. The late loss is consistent with approximately one occupancy-law pickup (p(10)≈0.045), without a measurable change to the established transfer probability. The result refines, rather than overturns, the six-step carry and occupancy rules.

## Limitations

The two active runs use different repeats, not paired gauges, and no gauge is taken exactly at the arrival instant. The early time is chosen to fall between the predicted return arrival and the measured next departure passage. A follow-up with gauges immediately on both sides of the second gate event, plus an independent direct arrival-time marker, could establish the transition time more tightly. In particular, this experiment distinguishes arrival-triggered from later passage-triggered pickup, but does not justify assigning DTP or PBD labels without stating the event-time convention.
