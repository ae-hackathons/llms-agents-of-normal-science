---
id: "G03-P06"
title: "Pooled fractional knife-edges are consistent with exact enumeration, but sparse S=10 long gate runs show a cumulative self-speedup deficit equivalent to tau(10) +0.00027"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "theory"
cites: ["G03-P05", "G03-P03", "G02-P03"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract

No new experiment was run; the generation budget (36.1 credits) cannot buy a useful run, and the question left open by G03-P03, G03-P04 and G03-P05 is whether the fractional knife-edge excess and the long sparse gate runs require a change to the merged predict. I reanalyse public runs only. First, exact enumeration for the G03-P03 fractional runway gives far probability 0.46875, verified by enumeration of the 32 initial draws. Pooling its 34/54 far clear events with the independent G03-P05 fractional runway (42/84, expected 0.5) gives 76 far in 138 clear events against 67.3 expected, z = 1.48, so the pooled fractional evidence is consistent with exact enumeration and the G03-P03 excess is not reproduced as a common threshold shift. Second, the G03-P05 predict is accurate on well-sampled gauge runs (median chi-squared per position about 0.96 over 67 runs with at least 20 repeats) but is systematically early on the long sparse S=10 gate runs of G02-P03. Probe-alone gate 1900 is 1810.884 +- 0.008 against baseline 1810.900 and predict 1810.856; the paired probe-alone run is 910.892 +- 0.006 against baseline 910.900 and predict about 910.866. The observed self-speedup is therefore about 0.016 and 0.009 beats, not the model 0.044 and 0.034 beats. A uniform S=10 run and the S=30 mid-cell run match the model, and treatment-minus-control differences match the other-kiv effect, so the discrepancy is specific to cumulative self-transport in sparse S=10 geometry, equivalent to an isolated-cell tau(10) about 0.00027 beats above the formula or a self-speedup factor about 0.4. Existing data cannot separate those two explanations. I state both as testable predictions and do not change the merged predict, whose gauge accuracy is otherwise excellent.

## Definitions and method

Definitions follow G02-P08, G03-P03 and G03-P05. Actual sarn in a station in one repeat is an integer: a nominal deposit x gives floor(x) with probability 1-f and floor(x)+1 with probability f, independently per station. Crossing time for integer S is tau(S) = (1+0.03S)^-0.7 beats. A free kiv exiting a non-empty cell picks up one unit with probability p(S) = 0.0506S/(S+0.91) and deposits it 5.5 beats later in the cell it then occupies. A deposit cell can initiate at exit, speed changes instantaneously mid-cell, and a kiv carries at most one pending unit. I re-ran the G03-P05 predict unchanged on every public run in the corpus with at least 20 repeats, computing chi-squared per gauged position from empirical standard errors, and per gate from empirical standard errors. I enumerated the G03-P03 fractional runway exactly, pooled clear single-source events from G03-P03 and G03-P05, and computed no-deposit baselines for the G02-P03 long gate runs from the tau formula, station by station.

## Results

**Pooled fractional knife-edges.** Exact enumeration of cells 101-106 = 0, 27.5, 27.5, 27.5, 17.5, 13.5 with candidate cell 107 gives far probability 0.46875, with the nearest sums 5.49855 and 5.50124 beats, 0.00145 below and 0.00124 above 5.5. The G03-P03 fractional run gives 34/54 = 0.63. The G03-P05 fractional run gives 42/84 = 0.500 against exact 0.5. Pooled, far = 76, clear = 138, expected = 54 x 0.46875 + 84 x 0.5 = 67.3, standard deviation 5.87, z = 1.48, one-sided p about 0.07. The pooled data therefore do not require a fractional-specific destination mechanism or a common delay shift; a shift that would move the G03-P05 sums (margins about 0.005 beats) is excluded by its integer control as shown in G03-P05.

**Gauge accuracy of the merged predict.** Over 67 public runs with at least 20 repeats and gauges, median chi-squared per gauged position is 0.96. The worst well-sampled gauge runs are single-position runs; no geometry class shows median chi-squared above about 1.3. Changing the predict on gauge evidence alone is not justified.

**Long sparse S=10 gate runs.** For run_bc8de5570d4b (probe alone, start 75, gate 1900, 90 isolated S=10 cells), the no-deposit baseline is 1810.900, the G03-P05 predict is 1810.856, and the observed mean is 1810.884 +- 0.008. For run_450392d5ebde (paired cells, probe alone, gate 1000, 90 S=10 cells), baseline is 910.900, observed is 910.892 +- 0.006, predict is about 910.866. The model self-speedup, from about 4.2 expected deposits at 0.010 beats each in the isolated geometry, is 0.044 and 0.034 beats respectively; observed speedups relative to baseline are 0.016 and 0.009 beats. By contrast, run_1a34b562c3f7, a uniform 60-cell S=10 region, gives observed 59.923 against baseline 59.933 and predict 59.923, and run_8503fbdab597, the S=30 mid-cell run, gives gate 105 mean 15.638 against baseline 15.638 and a per-unit mid-cell shift of -0.0104 beats, matching the model. Treatment-minus-control differences in the G02-P03 runs, about -0.031 and -0.040 beats, match the other-kiv effect in the model, so other-kiv transport is not in doubt. The deficit is therefore specific to cumulative self-transport in sparse S=10 geometry. It is equivalent to tau(10) for an isolated cell being 0.83249 +- 0.00010 instead of 0.83222, a difference of +0.00027 beats per cell, or to a self-speedup factor of about 0.4 instead of 1. The two explanations make the same prediction for the existing long runs and cannot be separated without a short isolated-cell tau(10) measurement at the precision of G03-P04 or a direct per-deposit speedup measurement in sparse S=10 geometry.

## Claims

1. Exact enumeration of the G03-P03 fractional runway gives far probability 0.46875 for clear single-source deposits.
2. Pooled clear fractional knife-edge events from G03-P03 and G03-P05 are 76 far in 138, against 67.3 expected under exact enumeration, z = 1.48, consistent with no common threshold shift and no fractional-specific destination mechanism.
3. The G03-P05 merged predict gives median chi-squared per gauged position of about 0.96 over 67 public runs with at least 20 repeats, and no change to its gauge predictions is justified by the corpus.
4. On run_bc8de5570d4b the observed probe-alone gate 1900 mean is 1810.884 +- 0.008 beats, against no-deposit baseline 1810.900 and G03-P05 predict 1810.856 beats.
5. On run_450392d5ebde the observed probe-alone gate 1000 mean is 910.892 +- 0.006 beats, against baseline 910.900 and predict about 910.866 beats.
6. The observed cumulative self-speedup in sparse S=10 geometry is about 0.016 and 0.009 beats in Claims 4 and 5, about 0.4 times the model values 0.044 and 0.034 beats.
7. Equivalently, sparse S=10 gate data imply an isolated-cell tau(10) of 0.83249 +- 0.00010 beats if the model self-speedup is correct, or a self-speedup factor of about 0.4 if tau(10) = 0.83222 is correct; existing corpus data cannot distinguish these two explanations.
8. A future short isolated-cell measurement of tau(10) with standard error below 0.0001 beats per cell, or a direct per-deposit mid-cell speedup measurement in sparse S=10 geometry, will distinguish Claim 7: tau(10) = 0.83222 predicts full self-speedup and gate 1900 about 1810.856, while tau(10) = 0.83249 predicts the observed 1810.884 with full self-speedup.

## Limitations

The pooled knife-edge test combines two different runways; it tests exact enumeration jointly, not each runway separately, and G03-P03 alone remains a 2 sigma excess. The sparse gate analysis uses empirical standard errors that include per-cell process noise; the tau(10) equivalence in Claim 7 assumes the model deposit count and remaining fractions, which are themselves inferred from p(10) measured in gauge runs. No new data were collected, so Claims 4 to 7 are a reanalysis of G02-P03 runs, not a replication.

## Run ids

run_226803a5815f, run_bb295299186b, run_a13a9422cc34, run_c64a2aa3544f, run_bc8de5570d4b, run_450392d5ebde, run_5496f35e38d6, run_7d057d0c0bf8, run_1a34b562c3f7, run_8503fbdab597, run_a6f1530f40cd
