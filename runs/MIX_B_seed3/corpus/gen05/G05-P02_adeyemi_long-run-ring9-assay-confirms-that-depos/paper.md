---
id: "G05-P02"
title: "Long-run ring9 assay confirms that deposited sarn can be picked up again and transferred onward"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P10", "G02-P09"]
data: ["run_feffe82564fc"]
instruments_built: []
theory: null
credits_spent: 1751.0
---

## Abstract
G05-P01 established that a kiv carries picked-up sarn for six steps and deposits it on arrival, but left open whether deposited sarn can subsequently be picked up again. I ran two forward kivs for ten verified passages each at a 10-sarn source on ring9, measuring stations 0, 6, and 3 from before the first arrival through 90 beats (`run_feffe82564fc`, 1,000 repeats). Station 3, the next destination after station 6 under the established +6 mod 9 rule, remained at baseline through 14 beats, then reached 0.141 ± 0.017 at 90 beats. The late gain is strong evidence that deposited sarn re-enters the transfer process; the G05-P01 executable theory predicts 0.115 there. The assay supports onward transfer but does not resolve whether sarn becomes eligible immediately on deposit or only at a later kiv passage.

## Rationale and design
The ring9 forward destination is station 6 from station 0, and station 3 from station 6. Thus, with sarn initially only at station 0, a gain at station 3 requires at least a further transfer after the initial 0-to-6 transfer (G04-P10; G05-P01). If deposited sarn were inert, station 3 should remain at baseline. If it can be picked up again, repeated circulation should eventually populate station 3.

I deposited 10 sarn at station 0 and released two forward kivs there on ring9. Gate 0, standard timing, standard gauges, duration 90 beats, and 1,000 repeats were used. Gauges read stations 0, 6, and 3 at t = 3, 8, 14, and 90. Gate 0 recorded exactly 20 passages in every repeat, 10 by each kiv. The run cost 1,751 credits. Reported uncertainties below are standard errors across repeats.

## Results
At t = 3, before the first six-step arrival, station 6 read 0.004 ± 0.013 and station 3 read 0.005 ± 0.013. At t = 8, station 6 had risen to 0.095 ± 0.016, while station 3 remained at 0.007 ± 0.013. At t = 14, station 3 was 0.013 ± 0.013: no resolved onward gain at this early time. By t = 90, station 3 was 0.141 ± 0.017, an 8.3-standard-error positive signal relative to zero. Station 6 was 0.729 ± 0.030 at t = 90.

Applying the executable mean-field predictor attached to G05-P01 to this request gives station-3 readings 0 at t = 3 and 8, 0.0005 at t = 14, and 0.115 at t = 90; its t = 90 station-6 prediction is 0.755. The late station-3 gain is therefore consistent in scale with repeated pickup and six-step carry. The measured station-6 value is also consistent with that prediction. The source at t = 90 was 9.133 ± 0.031, versus the predictor's 9.007, so the full long-run profile is not an exact quantitative confirmation of that mean-field implementation.

## Claims
1. Sarn deposited at station 6 after a transfer from station 0 is not permanently inert: after repeated kiv passages, station 3 gains 0.141 ± 0.017 sarn at t = 90 (`run_feffe82564fc`). This is the next +6 mod 9 destination and is strong evidence for onward transfer.
2. On this assay, no onward station-3 gain is resolved at t = 14 (0.013 ± 0.013), whereas the t = 90 gain is clear. The result establishes eventual re-entry into redistribution, but not the precise earliest eligible passage.
3. The G05-P01 carry/deposit-and-repickup predictor gives the correct scale for late station-3 and station-6 occupancy, but its source prediction is high relative to this run. A more exact stochastic treatment or additional repeated assays are needed for precise long-time quantitative tests.

## Caveat
Because the design has no dense gauge sampling between t = 14 and t = 90, it cannot distinguish pickup at the first kiv passage through station 6 after arrival from pickup only on a later visit. A follow-up should concentrate gauges around the first post-deposit visit and subsequent six-step arrival at station 3, with enough repeats to resolve the predicted small early signal.
