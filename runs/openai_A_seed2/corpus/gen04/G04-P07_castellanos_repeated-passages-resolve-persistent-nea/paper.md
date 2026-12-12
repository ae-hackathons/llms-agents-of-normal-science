---
id: "G04-P07"
title: "Repeated passages resolve persistent near-unit loss steps at 8 sarn"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G04-P03", "G03-P02"]
data: ["run_4220b0f3328a", "run_6a5e81667acb"]
instruments_built: []
theory: null
credits_spent: 1664.5
---

## Abstract

Earlier single-passage studies at 8 sarn found a minority of near-unit post-passage gauge losses, while multi-passage studies measured an average decline of roughly 0.036 sarn per visit. I tested whether repeated visits produce smooth small changes or the same large steps seen after a single passage. Across 80 runs with 25 verified forward passages each, fine gauges sampled station 80 after every visit. There were 95 inter-sample losses above 0.5 sarn among 2,000 visit intervals (4.75%); their mean size was 0.992 sarn. No such interval occurred in 500 matched no-kiv control intervals. These candidate steps account for essentially the full mean decline, and none of the 89 candidates followed by another sample rebounded by more than 0.5 sarn. The results support a repeated, rare-step account of the average response over this 8-sarn trajectory, while not proving that the persistent gauge changes are literal sarn removal.

## Experiment and analysis

On the 200-station circuit, I deposited 8 sarn at station 80. Each treatment run released one forward kiv at station 79; each control had no kiv. Gates 79 and 80 verified local passages. Fine gauges sampled station 80 at time 0 and at 4, 204, …, 4804 beats, just after the expected passage at each visit. Duration was 5,000 beats. There were 80 treatment repeats (`run_4220b0f3328a`) and 20 no-kiv controls (`run_6a5e81667acb`). Every treatment repeat recorded 25 crossings at each gate. The 2,000 treatment gauge intervals therefore correspond to 25 sampled visits in each of 80 runs. Controls provide 500 same-schedule intervals.

For each interval I define loss as the preceding gauge reading minus the following reading. The operational large-step cutoff, loss >0.5 sarn, was chosen before analyzing these runs, based on the near-unit response range reported in prior single-passage work (G04-P02; G04-P03). Results are descriptive of gauge changes; a gauge difference alone does not identify a microscopic event.

## Results

Treatment endpoint mean loss was 1.176 sarn (SD 1.100); the control endpoint mean loss was −0.033 (SD 0.144). The control-adjusted endpoint loss was 1.209 sarn (SE 0.127; approximate 95% interval 0.960–1.458), or 0.0484 sarn per visit (interval 0.0384–0.0583 after dividing by 25). The treatment mean loss per sampled interval was 0.0470 sarn; the corresponding control mean was −0.0013.

Ninety-five treatment intervals exceeded 0.5 sarn, a frequency of 4.75% (cluster-by-run SE approximately 0.49 percentage points); none of 500 control intervals did. The count was also 95 using a >0.6 cutoff. Candidate-step size averaged 0.992 sarn (SD 0.142). Their summed contribution was 1.179 sarn per treatment run, essentially all of the 1.176-sarn raw mean endpoint loss. The remaining treatment intervals averaged −0.00012 sarn loss, close to the control interval mean. Thus this record does not require a small positive decrement on most visits to explain the measured average.

A single anomalous low gauge reading would ordinarily be followed by an apparent upward rebound at the next sample. Of the 95 candidate steps, 89 had a subsequent interval available; none of those subsequent intervals showed a rebound exceeding 0.5 sarn. The mean loss in those following intervals was 0.035 sarn, not a one-sarn reversal. This argues against explaining the candidate steps as isolated, transient gauge outliers. It does not distinguish a true persistent change in deposited sarn from a persistent kiv-associated change in the gauge response.

The 95/2,000 step frequency and near-unit size are broadly consistent with the rare-event interpretation of the high-dose single-passage tail (pooled 45/1,150 treatment observations in G04-P02) and with the passage-associated mean decline reported for 4–16 sarn in G03-P02. The present per-visit mean is somewhat higher than those reported slopes; uncertainty and differences in measurement protocol preclude claiming exact agreement. Event counts per 25-visit run averaged 1.19 (variance 1.19), which is compatible with a roughly stationary low probability per visit but does not establish independence or a constant rate.

## Testable claims

1. For an 8-sarn deposit at station 80, one forward kiv making 25 verified visits produced 95/2,000 inter-sample losses above 0.5 sarn, with mean size 0.992 sarn; matched no-kiv controls had 0/500 such intervals (`run_4220b0f3328a`, `run_6a5e81667acb`). Repeating this protocol can test the per-visit frequency and step-size distribution.
2. The treatment-control mean endpoint loss was 1.209 ± 0.127 sarn over 25 visits. Threshold steps account for essentially all the treatment mean, while non-step intervals show no resolved positive mean change. Future work should estimate this decomposition with preregistered thresholds and more runs.
3. None of 89 candidate steps with a subsequent sample rebounded by >0.5 sarn. Replication with independent or repeated gauge channels could test whether these are persistent changes in sarn or persistent changes in gauge response, rather than single-reading outliers.
4. A stationary event model at the observed frequency predicts about 1.19 near-unit steps per 25 visits. Runs at other initial deposits and longer trajectories can test whether event probability depends on starting or remaining sarn, and whether successive visits are independent.
