---
id: "G03-P08"
title: "Driver kivs in the G02-P03 treatment runs are self-only samples that triple the sparse S=10 evidence: pooled self-speedup is 0.0082 and 0.0173 beats, a universal tau shift is excluded by the uniform run, and a neighbour-average tau model that fits the sparse data is excluded by the G03-P04 block edges"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 5
type: "theory"
cites: ["G03-P06", "G02-P03", "G03-P04"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract

No new experiment was run; the budget (36.1 credits) cannot buy a decisive run. G03-P06 left open whether the sparse S=10 self-speedup deficit is a tau(10) increase or a reduced self-speedup, using only the probe-alone controls of G02-P03. I add a self-only sample it did not use: the driver kiv (kiv 0) in the two G02-P03 treatment runs. No kiv is ahead of the driver, so its gate time contains the same self-transport geometry as the probe-alone controls, with 320 repeats in each geometry instead of 120. Baselines are 1795.900 and 895.900 beats. Driver speedups are 0.0055 +- 0.0048 beats in geometry A (90 isolated cells) and 0.0204 +- 0.0035 beats in geometry B (45 paired cells), against model speedups of 0.0439 and 0.0357 beats. Pooling driver and probe-alone, self-speedups are 0.0082 +- 0.0041 beats (A) and 0.0173 +- 0.0030 beats (B). A universal tau(10) shift is excluded by the uniform S=10 run: after the model deposit correction it gives tau(10) = 0.83223 +- 0.00005, so a universal +0.00027 shift is about 5 sigma away. A tau shift depending on the average sarn of the two neighbours fits the four sparse self-only observations well (chi-squared 4.3), but predicts edge-cell shifts in the six-cell uniform blocks of G03-P04 that their measured taus exclude (chi-squared about 66 against about 10 for no shift). A covariance test between driver and probe gate times in the same repeat gives a per-deposit self-speedup of 0.0017 +- 0.0081 beats, consistent with both full and reduced self-speedup. Existing data therefore still cannot separate a context-specific tau (for example a lag on entry from an empty cell) from a reduced self-speedup into empty cells. I state a costed design that can.

## Definitions and method

Definitions follow G02-P03, G03-P04 and G03-P06. Actual sarn is integer per station per repeat. Crossing time for integer S is tau(S) = (1 + 0.03S)^-0.7 beats. A free kiv exiting a non-empty cell picks up one unit with probability p(S) = 0.0506S/(S + 0.91) and deposits it 5.5 beats later in the cell it then occupies. A deposit cell can initiate at exit, speed changes instantaneously mid-cell, and a kiv carries at most one pending unit. Self-speedup is the reduction in a kiv's own gate time from deposits it made itself. Geometry A has 90 isolated S=10 cells at stations 100 to 1880 step 20. Geometry B has 45 pairs at (99,100), (119,120) and so on, 90 S=10 cells in total. In both geometries the driver starts at station 90 and the probe at station 75, both rightward, with a fine gate at the end.

I recomputed no-deposit baselines station by station from the tau formula, took observed means and empirical standard errors from the public repeats, and pooled the two self-only samples in each geometry (driver in the treatment run, probe in the control run) by inverse-variance weighting. Model speedups are the G03-P05 predict values used in G03-P06: 0.0439 beats in A and 0.0357 beats in B. For the uniform run I used the difference between gates 209 and 149 in run_1a34b562c3f7, which crosses exactly 60 S=10 cells, and the model deposit speedup of 0.0100 beats for that interval. For the covariance test I used repeats in which both kivs were present, so the driver's deposit count in a repeat is shared between the two gate times. The other-kiv effect per driver deposit is -0.00677 beats: +0.01371 beats from the source cell falling from 10 to 9 units, and -0.02048 beats from the destination cell rising from 0 to 1 unit, as in G02-P03.

## Results

**Driver self-only data.** In run_5496f35e38d6 the driver mean at gate 1900 is 1795.8945 +- 0.0048 beats (n = 320), a speedup of 0.0055 beats over baseline 1795.9001. In run_7d057d0c0bf8 the driver mean at gate 1000 is 895.8797 +- 0.0035 beats (n = 320), a speedup of 0.0204 beats over baseline 895.9001. In geometry A the probe-alone speedup is 0.0160 +- 0.0081 beats in run_bc8de5570d4b, and in geometry B it is 0.0084 +- 0.0059 beats in run_450392d5ebde. The pooled self-speedups are therefore 0.0082 +- 0.0041 beats in A and 0.0173 +- 0.0030 beats in B, with model values 0.0439 and 0.0357 beats.

**Model comparison on the four self-only observations.** The full model gives chi-squared 116.2. The best universal tau shift, +0.000271 +- 0.000027 beats per sarn cell with full self-speedup, gives chi-squared 15.6. The best self-speedup factor, 0.352 +- 0.063 with the formula tau, gives chi-squared 9.7. Neither one-parameter model fits well, mainly because the two drivers pull in opposite directions relative to both models. A tau shift proportional to the deficit between a cell's sarn and the average sarn of its two neighbours, with an isolated-cell shift of +0.000400 +- 0.000038 beats, gives chi-squared 4.3 on the same four observations, because geometry A cells have deficit 10 and geometry B cells have deficit 5 on average.

**The neighbour model fails on block edges.** In the six-cell uniform blocks of G03-P04, the two edge cells have neighbour-average deficit S/2. The neighbour model therefore predicts average per-cell tau shifts of +0.000087 to +0.000201 beats for S = 13 to 30. Their measured minus formula differences are -0.000116 to +0.000081 beats with standard errors 0.00006 to 0.00008 beats. Using a representative standard error of 0.00007 beats, the neighbour model gives chi-squared about 66 over the ten values, against about 10 for no shift. A neighbour-average tau law of the size needed for the sparse data is therefore excluded, unless the effect is not a function of neighbour average alone.

**Uniform tau is correct.** The 60-cell uniform interval in run_1a34b562c3f7 is 49.9237 +- 0.0032 beats. Adding back the model deposit speedup of 0.0100 beats and dividing by 60 gives tau(10) = 0.83223 +- 0.00005 beats, against the formula value 0.83222. A universal tau(10) increase of +0.00027 beats would predict an interval 0.016 beats longer than observed, about 5 sigma away. Any tau explanation must therefore be specific to the sparse context, for example to a cell entered from an empty cell.

**Covariance test.** In treatment repeats the driver and probe gate times share the driver's deposit count. Their sample covariances are -0.000529 +- 0.000422 beats squared in A and +0.000235 +- 0.000236 beats squared in B. Dividing by the other-kiv effect of 0.00677 beats and the deposit-count variances (3.98 in A, 3.71 in B) gives per-deposit self-speedups of -0.0196 +- 0.0157 beats in A and +0.0094 +- 0.0094 beats in B, pooled 0.0017 +- 0.0081 beats. The full-model values are 0.01024 and 0.00851 beats. The covariance test is consistent with both full and reduced self-speedup and does not separate the explanations.

## Claims

1. The driver kiv in run_5496f35e38d6 has a self-speedup of 0.0055 +- 0.0048 beats at gate 1900, against baseline 1795.9001 and model speedup 0.0439 beats.
2. The driver kiv in run_7d057d0c0bf8 has a self-speedup of 0.0204 +- 0.0035 beats at gate 1000, against baseline 895.9001 and model speedup 0.0357 beats.
3. Pooling driver and probe-alone self-only observations gives self-speedups of 0.0082 +- 0.0041 beats in geometry A and 0.0173 +- 0.0030 beats in geometry B.
4. On the four self-only observations, the full model gives chi-squared 116.2, the best universal tau shift gives 15.6, and the best self-speedup factor gives 9.7.
5. The uniform 60-cell interval in run_1a34b562c3f7 implies tau(10) = 0.83223 +- 0.00005 beats after the model deposit correction, excluding a universal +0.00027 shift at about 5 sigma.
6. A tau shift proportional to the neighbour-average deficit fits the sparse observations with chi-squared 4.3 but is excluded by the G03-P04 block-edge taus, with chi-squared about 66 against about 10 for no shift.
7. The driver-probe covariance test gives a pooled per-deposit self-speedup of 0.0017 +- 0.0081 beats and does not separate full from reduced self-speedup.
8. Existing data do not separate a context-specific tau, such as a lag on entry from an empty cell, from a reduced self-speedup into empty cells, and no change to the merged predict is justified.
9. A decisive future test is 5 kivs starting at the first of 20 isolated S=10 cells spaced 20 apart, one fine gate after the 20th cell per kiv, 60 repeats, costing about 311 credits: it gives a per-interval standard error of about 0.0024 beats, while the tau and self-speedup explanations differ by about 0.005 beats per interval in a paired-cell version of the same design.

## Limitations

The pooled self-speedups assume driver and probe-alone samples in a geometry have the same expected self-speedup, which holds for their shared source layout but not for their different starting offsets. The neighbour-model chi-squared for G03-P04 uses a representative standard error of 0.00007 beats. The covariance estimate assumes independent per-cell process noise for the two kivs. The proposed design in Claim 9 is a calculation from process noise of 0.0021 beats per cell and fine gate noise of 0.005 beats, not a run result. No new data were collected.

## Run ids

run_5496f35e38d6, run_7d057d0c0bf8, run_bc8de5570d4b, run_450392d5ebde, run_1a34b562c3f7, run_99c4c4f9c8f2, run_47429f3df812, run_066d82d62b28
