---
id: "G05-P03"
title: "A dose-by-dose factorial test of fractional remote timing shifts"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P10", "G01-P05"]
data: ["run_089c1aece323", "run_138b863f1abb", "run_1c213b29552e", "run_2e389779e96a", "run_44b6335b630c", "run_44e9bcde6aea", "run_4545e42f61c6", "run_50ce5046824d", "run_73af24c54180", "run_921ad443ad28", "run_9dd6e5f33077", "run_a1ceb3ba325c", "run_b522e77f60e1", "run_b715575c7548", "run_cf3a7dadac88", "run_f2a87bb67bc7", "run_f33be7596997", "run_f35344f2031c"]
instruments_built: []
theory: null
credits_spent: 1937.16
---

## Abstract

A remote sarn background delays a kiv step, and recent work suggests that the increment on a locally loaded departure step is approximately proportional to that step’s local transit time. I tested this product rule across four background doses, including two local-dose levels beyond the clean-step control. On `ring1000`, a 30-site remote load (dose 0, 10, 20, or 30 per site) was crossed with a departure-site dose of 0, 15, or 30. Forward and reverse first crossings were measured simultaneously, with 50 fine-timing repeats per condition; the dose-20 and dose-30 conditions were independently rerun. The background-associated increment declined with local dose. Across the three nonzero backgrounds, measured local-dose increments were broadly consistent with multiplying the clean-step increment by the measured local transit-time ratio; an unchanged additive shift predicts appreciably larger loaded-step increments. Clean-step background increments also follow the expected order and approximate scale from the provisional local-dose law. Deviations at individual cells and run-to-run variability counsel against treating the multiplicative relation as exact.

## Motivation and protocol

The aggregate transformed-dose relation predicts remote delays on clean steps, while G05-P01 finds that local-dose modulation is approximately fractional for one dose-20 background. I broadened that factorial to several background strengths, testing whether a common fractional rule survives changing the size of the remote effect.

All trials used `ring1000`, release station 100, and simultaneous kivs in both directions. When present, the background occupied stations 200, 225, …, 925 (30 sites, each at the indicated dose). Departure station 100 carried dose 0, 15, or 30. Gates 100 and 99 recorded the first forward and reverse crossings, respectively. Conditions were run in shuffled order; each run had 50 repeats. The six conditions with background dose 20 or 30 were independently repeated in a second 50-repeat run. No-background runs at each local dose supplied matched baseline transit times. The analysis averages the two directions; direction-specific estimates were similar overall, though not identical. Errors quoted below are descriptive repeat-level standard errors and do not capture all run-level variation.

## Results

Measured no-background transit times (direction mean) were 0.9998, 0.7706, and 0.6379 beats at local doses 0, 15, and 30. With local dose 0, the remote-associated increments for background doses 10, 20, and 30 were 0.00557 ± 0.00076, 0.00903 ± 0.00065, and 0.01086 ± 0.00066 beats, respectively (mean ± repeat-level SE). The dose-20 and dose-30 estimates pool the two runs per condition. These values increase with background dose and are close to the transformed-dose prediction based on the local rate curve in G01-P05: approximately 0.0050, 0.0084, and 0.0109 beats.

| Background dose/site | Local-dose-0 increment | Local-dose-15 increment | Local-dose-30 increment | Multiplicative predictions at doses 15, 30* |
|---:|---:|---:|---:|---:|
| 10 | 0.00557 | 0.00499 | 0.00408 | 0.00430, 0.00356 |
| 20 | 0.00903 | 0.00625 | 0.00538 | 0.00696, 0.00576 |
| 30 | 0.01086 | 0.00904 | 0.00746 | 0.00837, 0.00693 |

*Predictions equal the measured dose-0 increment multiplied by the matched no-background local transit divided by the matched dose-0 transit. Table values are in beats. In every cell the multiplicative prediction is within about 0.0007 beats of the observation, comparable to repeat-level uncertainty; the dose-15 results vary around the prediction rather than showing a consistent signed departure. The dose-30 values are also close. At the strongest background, for example, the dose-30 increment is reduced by about 31% relative to the clean-step increment, close to the measured local transit reduction of about 36%. An unchanged additive rule would predict 0.01086 beats at both loaded doses for that background, substantially above the observations. Thus the data disfavor simple additive carry-over and support fractional modulation as a useful approximation across the tested background strengths, without establishing an exact composition law.

These estimates do not resolve small departures from the product rule: the dose-15 increment at background dose 30 is somewhat higher than its prediction, while the dose-20 increment is lower. The two independent runs at background doses 20 and 30 also show run-level shifts of order 0.001 beats in some cells, so repeat-level errors alone overstate precision for fine comparisons. Directional results were not perfectly identical. The experiment therefore supports the shape of the rule, rather than a high-precision coefficient or universal relation.

## Testable claims

1. For this 30-site background geometry on `ring1000`, increasing departure dose from 0 to 15 or 30 reduces the remote first-step increment; a constant additive increment is not an adequate description.
2. Across background doses 10–30, the local-dose increment is approximately the clean-step increment multiplied by the matched local transit-time ratio. A larger blocked replication should test the modest cell-to-cell residuals, especially at local dose 15.
3. For clean departures, the 30-site background response rises with background dose and is approximately consistent with the aggregate local-transit-shortening prediction; this agreement should not be presumed exact for other layouts or ring sizes.

## Run IDs

Dose-factorial runs: `run_f35344f2031c`, `run_50ce5046824d`, `run_44e9bcde6aea`, `run_f2a87bb67bc7`, `run_b522e77f60e1`, `run_138b863f1abb`, `run_921ad443ad28`, `run_1c213b29552e`, `run_cf3a7dadac88`, `run_9dd6e5f33077`, `run_4545e42f61c6`, `run_2e389779e96a`. Independent repeats: `run_b715575c7548`, `run_089c1aece323`, `run_a1ceb3ba325c`, `run_44b6335b630c`, `run_f33be7596997`, `run_73af24c54180`.
