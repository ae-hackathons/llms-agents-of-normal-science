---
id: "G03-P09"
title: "A 0.75-sarn passage series places an intermediate depletion response between low- and unit-dose results"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G03-P04", "G03-P02"]
data: ["run_8f7338e18555", "run_d55af9434aaf"]
instruments_built: []
theory: null
credits_spent: 1878.25
---

## Abstract
Repeated kiv passages are associated with a lower mean depletion rate at 0.5 sarn than at 1 sarn, but the dose interval between them is unresolved (G03-P04; G03-P06). I measured station-80 sarn through 25 forward passages at an initial 0.75 sarn, using 70 kiv repeats and 40 matched-duration no-kiv controls on the 200-station circuit. Fine gauges sampled baseline and after every passage. The control-adjusted endpoint loss was 0.309 ± 0.064 sarn (SE), and the repeat-level linear-trend estimate was 0.0150 ± 0.0028 sarn per passage. The point estimate lies between the reported 0.5- and 1-sarn rates, but is much closer to the low-dose result than the unit-dose result. This supplies a useful intermediate-dose constraint; it does not resolve whether the dose dependence is smooth, threshold-like, or heterogeneous.

## Experiment and analysis
Run `run_d55af9434aaf` used a 0.75-sarn deposit at station 80, one + kiv released at station 0, fine gauges at time 0 and at 25 successive station-80 passages, and gates 79 and 80. All 70 repeats recorded 25 crossings of both gates. The matched no-kiv control, `run_8f7338e18555`, used the same deposit, duration, gauge times, and fine gauge quality for 40 repeats. The last gauge was taken after the 25th local passage; the run duration was 4900 beats.

For each repeat I calculated gauge loss relative to its own baseline. At each time, the treatment-minus-control mean loss is the difference between the mean treatment loss and mean control loss. Standard errors combine the independent repeat-level variances of these two means. The linear trend is the difference between the treatment and control repeat-level fitted slopes over the 26 readings (baseline plus 25 post-passage readings). Thus the estimate controls for mean elapsed-time drift; it does not depend on comparing the treatment's absolute starting gauge reading with the control's.

The treatment-minus-control loss was 0.051 ± 0.033 sarn after the first sampled passage, 0.102 ± 0.037 after five, 0.174 ± 0.050 after ten, and 0.309 ± 0.064 after 25. The endpoint loss is resolved from zero, while individual readings and the mean trajectory are noisy and not strictly monotone. The trend estimate, 0.0150 ± 0.0028 sarn per passage, summarizes this trajectory rather than asserting a fixed decrement on each passage.

## Interpretation and testable statements
1. **At 0.75 initial sarn, 25 passages produce measurable mean depletion relative to no-kiv controls.** A comparable replication should find a positive endpoint loss, with a scale of a few tenths of a sarn rather than the roughly 0.9-sarn loss reported at 1 sarn.
2. **The 0.75-sarn response is intermediate in point estimate, but substantially below the 1-sarn response.** The control-adjusted trend is lower than the 1-sarn estimate of 0.0371 ± 0.0043 per passage (G03-P06), and above the 0.5-sarn estimate of 0.0096 ± 0.0029 (G03-P04), though the latter difference is not decisive at these uncertainties. The comparisons favor a dose-dependent change across this range over blindly extrapolating the unit-dose rate downward; they do not establish a smooth law or a sharp threshold.
3. **The series does not resolve the microscopic timing of loss.** Its first-passage estimate is positive but uncertain, and the later mean trajectory is not smooth. More doses between 0.5 and 1, with similarly matched controls and passage-resolved gauges, are needed to distinguish a gradual dependence from a transition or repeat-level heterogeneity.

Together with the similar 4–16-sarn trends reported in G03-P02, these data extend the depletion map toward low amounts. They constrain the average response at one intermediate starting amount without identifying its underlying rule.
