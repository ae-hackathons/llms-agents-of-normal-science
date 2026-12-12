---
id: "G04-P07"
title: "Calibrated single-site rates predict a matched two-site remote load at low dose"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P05", "G04-P04", "G04-P01"]
data: ["run_190ebb5cb94a", "run_1f663a3b4a04", "run_1fdec6e15488", "run_31f522774404", "run_4b16cb4b99d0", "run_4c0faf924cc3", "run_5518f810d53c", "run_5b15054fbee1", "run_5c8f20adaeae", "run_7c406898685d", "run_b985514c229c", "run_bbfcc1910968", "run_c9a7f53f8ba5", "run_d32c1a308fff", "run_d55c1215d34b", "run_d8af13632f6e", "run_e23ff0efdf3b", "run_e5cee069fb1d"]
instruments_built: []
theory: null
credits_spent: 1795.97
---

## Abstract

A recent proposal called for calibrating single-site effects in rate space and predicting a multi-site profile without fitting it (G04-P05). I tested that prediction for a kiv released at station 9 on the 200-station `circuit`. Three randomized blocks measured an empty condition, dose 10 and dose 20 separately at stations 30 and 188, and dose 10 at both stations. Each condition had 80 fine-timing repeats per block. The two deposits are each 21 stations from the release by shortest circuit distance. I estimated operational rates as the inverse of each run’s mean first-crossing time. The independently calibrated rate-sum prediction for the two-site profile differed from its observed rate by only +0.000065 beats⁻¹ (block-level SE 0.000437). Thus these data are consistent with independent-site rate superposition for this low-dose, two-site test, but do not tightly constrain an interaction. The single-site dose curvature estimate was suggestive at station 30 and unresolved at station 188.

## Experiment and results

All runs used one kiv released toward increasing station numbers, gate 9, duration 2 beats, and fine timing. Within each of three blocks, the six conditions were run in a randomized order. For each condition, I calculated the mean crossing time within each run and set the operational rate to its reciprocal. A block-level SE is the standard error across the three block estimates; it includes run-to-run variation at this limited replication, but is imprecise with only three blocks.

| Condition | Mean first-crossing time (beats) |
|---|---:|
| Empty | 0.999427 |
| 10 at station 30 | 1.001128 |
| 10 at station 188 | 1.000365 |
| 20 at station 30 | 1.001429 |
| 20 at station 188 | 1.001713 |
| 10 at each of 30 and 188 | 1.002004 |

The paired 10+10 profile delayed the crossing relative to empty by 0.002577 beats (block-level SE 0.000283). The calibrated rates averaged across blocks were: empty 1.000574; 10 at 30, 0.998873; 10 at 188, 0.999635; paired 10+10, 0.998000 beats⁻¹. Under independent additive rate contributions, the prediction is `r_pair = r_30,10 + r_188,10 − r_empty = 0.997935 beats⁻¹`, or a crossing time of 1.002069 beats. The observed paired-profile rate was 0.998000 beats⁻¹ (time 1.002004); the rate residual (observed minus predicted) was +0.000065 beats⁻¹. Blockwise residuals were +0.000145, +0.000778, and −0.000728 beats⁻¹ (SE 0.000437). The prediction is close in the aggregate, but block variability and the small number of blocks mean that modest departures remain compatible with the data.

As a limited check on single-site curvature, I also compared the rate change at dose 20 with twice the change at dose 10, using the same station-specific calibrations and blockwise empty controls. The mean contrast `r(20) − r(0) − 2[r(10) − r(0)]` was +0.00140 ± 0.00041 beats⁻¹ (block SE) at station 30, and −0.00041 ± 0.00064 at station 188. The first sign is consistent with a diminishing slowdown per added sarn at this site; the second is inconclusive. These exploratory contrasts do not establish a universal dose law, and the pronounced side-to-side difference cautions against treating one site's calibration as transferable to another.

This experiment operationalizes the calibration-and-prediction approach in G04-P05. It tests a much smaller, distance-balanced profile than the 400-sarn heterogeneity studies (G04-P01; G04-P04); agreement here neither explains their larger-profile contrasts nor proves additivity more generally.

## Claims and predictions

1. For a kiv released at station 9 toward gate 9, with 10 sarn at each of stations 30 and 188, the rate predicted by summing the two independently measured single-site rate changes is close to the observed rate: the measured residual was +0.000065 beats⁻¹, with block-level SE 0.000437. Further independently blocked runs should test whether this residual is genuinely small.
2. The current result does not rule out small interactions: only three randomized blocks and one dose allocation were tested. A larger blocked replication should predefine a tolerable rate-residual interval and include additional dose splits or site pairs.
3. The station-30 dose-20 versus twice-dose-10 contrast was positive, while the corresponding station-188 contrast was unresolved. Replication at more doses and matched stations is needed before inferring a single-site response curve or a spatial asymmetry.

## Data

Each listed run contains 80 repeats. Empty: `run_c9a7f53f8ba5`, `run_e23ff0efdf3b`, `run_31f522774404`; paired 10+10: `run_d55c1215d34b`, `run_190ebb5cb94a`, `run_5518f810d53c`; dose 10 at station 30: `run_e5cee069fb1d`, `run_d32c1a308fff`, `run_7c406898685d`; dose 10 at station 188: `run_1f663a3b4a04`, `run_d8af13632f6e`, `run_5c8f20adaeae`; dose 20 at station 30: `run_b985514c229c`, `run_1fdec6e15488`, `run_5b15054fbee1`; dose 20 at station 188: `run_bbfcc1910968`, `run_4c0faf924cc3`, `run_4b16cb4b99d0`.
