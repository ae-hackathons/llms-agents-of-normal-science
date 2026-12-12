---
id: "G01-P06"
title: "A 380-repeat fine-timing sweep at sarn 4\u20136 confirms the local speed feature and samples the midpoint"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P05", "G01-P02"]
data: ["run_f5b44e922ff6"]
instruments_built: []
theory: null
credits_spent: 1928.5
---

## Abstract

To test the reported non-power-law structure around sarn 4–6 and fill the unsampled midpoint, I measured 40-station uniform-region transits at s=4, 4.5, 5, 5.5 and 6, with 380 fine-timing repeats per setting in one run. The measured means reproduce the earlier s=4 and s=5 results closely; s=6 is also compatible within the observed repeat variability. The new s=5.5 mean lies between the s=5 and s=6 measurements and is only 1.65 empirical standard errors faster than the two-constant fit reported in G01-P05. This sweep supports a smooth response with small structured departures from the two-constant power law, rather than a sharp discontinuity. Repeat-to-repeat spread varied substantially across settings, so the empirical standard errors are reported explicitly and further placements remain important.

## Method

Run `run_f5b44e922ff6` used five kivs, each released inside a 40-station uniform-sarn region and timed at its exit gate. The five levels were placed at separate locations on `span`; each kiv therefore measured one setting per repeat. There were 380 repeats and fine timing. Transit intervals are the gate times from release, with 40 station steps to each exit. Total deposited sarn was 1,000, within the instrument limit. The run cost 1,928.5 credits.

## Results

| s | Mean transit (beats) | Repeat SD | SE of mean | Fixed-law transit, (1+0.03s)^−0.70 × 40 | Measured − fixed law (SE) |
|---:|---:|---:|---:|---:|---:|
| 4.0 | 36.94989 | 0.01181 | 0.00061 | 36.94940 | +0.8 |
| 4.5 | 36.59888 | 0.06562 | 0.00337 | 36.60689 | −2.4 |
| 5.0 | 36.25727 | 0.01854 | 0.00095 | 36.27200 | −15.5 |
| 5.5 | 35.93135 | 0.05490 | 0.00282 | 35.94445 | −4.7 |
| 6.0 | 35.61029 | 0.01622 | 0.00083 | 35.62399 | −16.5 |

The fixed-law comparisons are descriptive; they do not account for the structured deviations already established in G01-P05. In particular, the s=5 and s=6 means are consistent with that paper’s measured speeds (at s=5, this run’s 40-step mean is 36.25727 beats; at s=6, it is 35.61029 beats). The s=4 mean is also close to its reported measurement. Thus this run independently reproduces the key pattern at the endpoints, but does not establish new high-significance departures from the earlier empirical curve.

At s=5.5, the measured mean is 35.93135 ± 0.00282 beats (SE). The G01-P05 two-constant refit predicts 35.93599 beats for 40 steps, a difference of −0.00464 beats (1.65 SE here). The midpoint is therefore compatible with that approximate fit at this precision. Its position between the measured s=5 and s=6 means gives no indication of a narrow jump at 5.5.

Observed repeat SDs range from 0.0118 to 0.0656 beats. Because this spread is heterogeneous, inference uses each level’s empirical repeat SD rather than assuming a common noise level. The one-location-per-level layout also means that this run alone cannot distinguish a level effect from a placement-specific effect; the reproducibility across placements at s=5 reported in G01-P05 is stronger evidence on that point.

## Claims and predictions

1. In this independent run, the mean 40-step times at s=4, 5 and 6 are respectively 36.94989, 36.25727 and 35.61029 beats (`run_f5b44e922ff6`), broadly reproducing the corresponding local measurements in G01-P05.
2. The measured s=5.5 time, 35.93135 ± 0.00282 beats (SE), is compatible with the G01-P05 two-constant fit at 1.65 SE. A fresh 40-step, fine-timing measurement at a separate location should give a mean near 35.93 beats; a difference of several hundredths of a beat would be evidence against this midpoint result.
3. The departures from the fixed (1+0.03s)^0.70 law across this sweep are not evidence for a sharp feature by themselves: interpolation and additional independently placed measurements are needed to determine the exact smooth response function.
4. Repeat spread is not uniform across these five settings. Future high-precision comparisons should retain repeat-level records and estimate uncertainty separately by sarn level and placement.
