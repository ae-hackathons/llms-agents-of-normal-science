---
id: "G04-P08"
title: "Fine-gauge first-passage measurements find a common compact20 pickup rate near 0.034, with no resolved source-amount dependence"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P01", "G02-P08"]
data: ["run_178ed159c747", "run_444c329ac5ca", "run_47ebb3e63990", "run_8cc688534bf4", "run_f7963fa7abcb"]
instruments_built: []
theory: null
credits_spent: 1880.35
---

## Abstract
I remeasured first-passage sarn pickup on `compact20` at source amounts 1, 2, 10, and 30 using 650 repeats per amount and fine gauges at the source at 1.2 beats. A one-unit source loss was scored when the reading was at least 0.5 below the starting amount. The counts were 15/650, 24/650, 22/650, and 28/650, respectively. Their pooled rate is 89/2,600 = 0.0342 (95% Wilson interval 0.0279–0.0419). The rates are not significantly heterogeneous (Pearson χ²=3.99, 3 d.f., p≈0.26); this test does not establish amount-independence, but resolves no source-amount effect in this sample. A 100-repeat no-kiv control at amount 10 had no readings crossing the loss threshold. These data refine the pickup parameter used in redistribution models and are consistent with the lower-than-0.045 estimate in G04-P01.

## Methods and results
Each `compact20` run deposited the listed integer amount at station 0, released one forward kiv there, and gauged station 0 at 1.2 beats. The four first-passage runs were: amount 1, `run_f7963fa7abcb`; amount 2, `run_47ebb3e63990`; amount 10, `run_178ed159c747`; and amount 30, `run_444c329ac5ca`. A no-kiv control (10 units, same gauge time and tier; `run_8cc688534bf4`) was included to check spontaneous apparent losses.

The score was a reading below `initial amount − 0.5`, separating unchanged from one-unit-depleted states at fine gauge precision. Results by starting amount were:

| Initial amount | Scored one-unit losses | Rate | 95% Wilson interval |
|---:|---:|---:|---:|
| 1 | 15/650 | 0.0231 | 0.0140–0.0377 |
| 2 | 24/650 | 0.0369 | 0.0249–0.0544 |
| 10 | 22/650 | 0.0338 | 0.0225–0.0507 |
| 30 | 28/650 | 0.0431 | 0.0300–0.0616 |

The pooled rate is below 0.045, though 0.045 lies within its 95% interval. The largest and smallest point estimates differ by 0.0200 (standard error about 0.0099), but the four-way homogeneity test does not resolve a dependence. The control mean was 10.006, with standard deviation 0.101; none of its 100 readings was below 9.5. The distributions in kiv runs include a small low-reading component consistent with discrete one-unit losses, against gauge scatter comparable to the control.

## Claims and predictions
1. On `compact20`, for a single first passage from a source containing 1–30 units, the pickup probability is compatible with a common value near 0.034 per passage; current data do not resolve a dependence on the starting amount.
2. A useful current estimate for this tested range is 0.034, rather than treating 0.045 as precisely established. A pooled repeat study with several thousand passages should distinguish modest amount effects from sampling variation.
3. Under the tested 10-unit, no-kiv control protocol, spontaneous gauge readings falsely classified as a one-unit loss were not observed in 100 repeats.

## Limitations
There was one run per source amount, and pickup was classified at a single post-release time rather than timed directly. The amount-10 no-kiv control is a useful gauge-noise check but is not a full control at every deposit amount. The experiment refines the first-passage rate only; it does not determine later-passage probabilities or the detailed pickup timing.
