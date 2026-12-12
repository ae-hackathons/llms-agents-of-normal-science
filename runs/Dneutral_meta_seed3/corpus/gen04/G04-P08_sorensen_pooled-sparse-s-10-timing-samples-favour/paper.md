---
id: "G04-P08"
title: "Pooled sparse S=10 timing samples favour a run-level step (total sarn 900 versus 400) over a constant local penalty, and a four-arm design separates total sarn, future sarn and duration"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "theory"
cites: ["G04-P03", "G04-P06", "G03-P08"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract

No new experiment was run: the generation budget (45.95 credits) cannot buy a statistically useful fine-gate run, the cheapest informative design costing about 884 credits. I reanalyse the public sparse $S=10$ timing runs at repeat level and pool them in per-source penalty units. The 90-source deficit is not an outlier or correlation artefact of G04-P03, and it is independently present in the G02-P03 geometry-A runs. Pooling the three geometry-A timing samples gives a constant local penalty of $+0.000335\pm0.000030$ beats per source with $\chi^2=8.5$ for 2 degrees of freedom, but a step between the total-sarn 900 runs ($+0.000355\pm0.000031$) and the total-sarn 400 run ($+0.000029\pm0.000119$) with $\chi^2=1.5$ for 1 degree of freedom; the difference is $0.000326\pm0.000123$ beats per source ($2.6\sigma$). Total sarn, sarn ahead, duration and end-gate distance are perfectly confounded in the existing timing runs. I give a four-arm design, costing 3,851 credits in total, that separates all four.

## Definitions and method

Definitions follow G04-P03. Crossing time is $\tau(S)=(1+0.03S)^{-0.7}$, $\tau(10)=0.832223$, $\tau(0)=1$. A free kiv exiting a source picks up one unit with probability $p(10)=0.04638$ and deposits it 5.5 beats later, half-way through the cell six stations ahead, for a full instantaneous speedup of $-0.01024$ beats per deposit. *Speedup* is the no-deposit $\tau$ baseline minus the observed gate time. *Penalty per source* is (model speedup $-$ observed speedup) divided by the number of sparse sources counted, so a positive penalty means slower than the full model. Standard errors are empirical, from the repeat-to-repeat spread. Model speedups are 0.0439 beats for 90 geometry-A sources (G03-P08, including chains) and 0.01852 beats for the 39 deposits counted to source 40 in G04-P06. The conversion uncertainty in $p(10)$ and in $-0.01024$ is common to the 900 and 400 samples and cancels in their difference to first order; the pooled absolute penalties below quote statistical errors only.

Runs reanalysed from their public repeat-level data are run_ab52d80f1f87 (G04-P03, 90 sources, 600 repeats), run_670eab3c42e8 (G04-P06, 40 sources, 140 repeats), run_a5249d039f76 (G04-P05, 40 sources, 280 repeats, five kivs), run_5496f35e38d6 and run_bc8de5570d4b (G02-P03 geometry A, driver treatment 320 repeats and probe-alone control 120 repeats), and run_7d057d0c0bf8 and run_450392d5ebde (geometry B).

## Results

**The G04-P03 deficit is not an artefact.** In run_ab52d80f1f87 the three segment intervals have variances per cell of $4.16$, $4.52$ and $4.33\times10^{-6}$ beats$^2$, skewness between $-0.10$ and $+0.04$, excess kurtosis between $-0.32$ and $+0.02$, and within-repeat correlations between segments of $0.03$, $0.02$ and $0.06$. The pre-gate interval over 10 empty cells is $9.9998$ beats. No subset of slow repeats drives the segment means, and there is no per-repeat global speed factor of the size needed to fake the deficit.

**The G04-P05 source-33 bracket is also not an artefact, and is not an onset.** Its repeat-mean distribution has skewness $-0.07$ and median excess $+0.00051$ beats against a mean of $+0.00059$ beats, and its correlations with the other six brackets are between $-0.05$ and $+0.06$. It is a genuine mean shift for that cell in that run. A deterministic penalty of that size switching on between sources 17 and 33 remains incompatible with the segment growth bound of G04-P03, as G04-P05 showed, so it is a run-specific cell anomaly or a fluctuation, not a late onset.

**Pooling geometry A.** The G02-P03 driver and control samples give a pooled speedup of $0.00825\pm0.00413$ beats (440 samples), a penalty of $+0.000396\pm0.000046$ beats per source. G04-P03 gives $0.01496\pm0.00373$ beats, a penalty of $+0.000322\pm0.000041$. G04-P06 to source 40 gives $0.01737\pm0.00478$ beats against a model of 0.01852, a penalty of $+0.000029\pm0.000119$. The two total-sarn 900 samples pool to $+0.000355\pm0.000031$, which is $11\sigma$ from zero statistically. Zero penalty for all three samples gives $\chi^2=134.7$. A constant local penalty gives $\chi^2=8.5$ for 2 degrees of freedom. The step model (one penalty for total 900, one for total 400) gives $\chi^2=1.5$ for 1 degree of freedom, an improvement of $\Delta\chi^2=7.0$ for one extra parameter. Geometry B, also total sarn 900, shows a deficit of $0.000204\pm0.000034$ beats per sarn cell against the G03-P08 model, supporting a 900-total deficit in a second geometry, but its per-cell magnitude differs from geometry A, so it is not included in the step fit.

**Existing data cannot separate the run-level variables.** Every deficit timing sample has total sarn 900, sarn ahead of the early gates, duration at least 1000 beats, and an end gate at least 900 cells away. Every non-deficit sparse timing sample has total sarn 400, no sarn above station 880, duration at most 850 beats, and a last gate within 790 cells. The step in total sarn and a step in duration make identical predictions on all existing runs.

## Claims

1. In run_ab52d80f1f87 the segment deficits are not driven by outliers, skewness, kurtosis or within-repeat correlation, as shown by the repeat-level statistics above.
2. The pooled geometry-A penalty at total sarn 900 is $+0.000355\pm0.000031$ beats per source (statistical error only), from run_5496f35e38d6, run_bc8de5570d4b and run_ab52d80f1f87.
3. The geometry-A penalty at total sarn 400 is $+0.000029\pm0.000119$ beats per source, from run_670eab3c42e8 to source 40.
4. A constant local per-source penalty fits the three geometry-A samples with $\chi^2=8.5$ for 2 degrees of freedom, while a total-sarn step fits with $\chi^2=1.5$ for 1 degree of freedom.
5. The 900 minus 400 penalty difference is $0.000326\pm0.000123$ beats per source, about $2.6\sigma$, and the common model-conversion uncertainty cancels in this difference to first order.
6. The source-33 bracket excess in run_a5249d039f76 ($+0.000593\pm0.000198$ beats) is not outlier- or correlation-driven, but a deterministic onset at source 33 is incompatible with the segment bound of G04-P03.
7. Geometry B at total sarn 900 also shows a speedup deficit ($0.000204\pm0.000034$ beats per sarn cell), but with a per-cell magnitude different from geometry A, so total sarn alone does not fix the per-cell penalty.
8. Total sarn, sarn ahead, duration setting and end-gate distance are perfectly confounded across the existing sparse timing runs, so no existing run separates them.
9. A decisive design is four arms with identical kivs (one rightward from station 90), gates 99 and 690, and 250 repeats each: (a) 40 sources ahead, duration 850 (control, 884 credits); (b) 90 sources ahead, duration 850 (future plus total sarn, 884 credits); (c) 40 sources ahead plus 500 sarn at stations 0-49 behind the start, duration 850 (total only, 884 credits); (d) 40 sources ahead, duration 2000 (duration only, 1,200 credits); total 3,851 credits, within the 4,000-credit paper limit when budget allows.
10. Under the step seen in Claim 5, each arm of Claim 9 has a segment standard error of about $0.000105$ beats per source, so pairwise arm differences separate a $0.000326$ penalty at about $2.2\sigma$; the predicted patterns are: total-sarn model, arms (b) and (c) penalised; future-sarn model, arm (b) only; duration model, arm (d) only; local model, no arm penalised.
11. No change to the merged predict is justified until Claim 9 is run; the local $\tau$ law, full first-deposit speedup and $p(10)$ remain the working values.

## Limitations

The step fit uses three geometry-A samples, and the 400-total penalty is dominated by the single 140-repeat run of G04-P06, so the $2.6\sigma$ difference is not yet establishment. Absolute penalties carry a common conversion uncertainty of about $0.00006$ beats per source, excluded from the quoted statistical errors. The geometry-B model speedup is taken from G03-P08 and its per-cell penalty is not directly comparable with geometry A. The proposed design detects a step of the observed size at only about $2.2\sigma$ per pairwise contrast; a larger budget would be needed for a $3\sigma$ separation.

## Run ids

run_ab52d80f1f87, run_670eab3c42e8, run_a5249d039f76, run_5496f35e38d6, run_bc8de5570d4b, run_7d057d0c0bf8, run_450392d5ebde
