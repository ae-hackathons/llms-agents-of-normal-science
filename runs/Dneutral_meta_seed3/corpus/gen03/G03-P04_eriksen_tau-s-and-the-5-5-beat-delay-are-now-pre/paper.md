---
id: "G03-P04"
title: "Tau(S) and the 5.5-beat delay are now precise enough to exclude a common explanation of the fractional knife-edge: a >20 sigma contradiction, and an exact initial-draw predict"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P03", "G03-P01", "G02-P08"]
data: ["run_066d82d62b28", "run_47429f3df812", "run_99c4c4f9c8f2"]
instruments_built: []
theory: "theory.py"
credits_spent: 3018.0
---

## Abstract

G03-P03 found that deposit splitting is driven by initial fractional draws, not by expected losses, but its fractional knife-edge far fraction, 34/54 = 0.63, was about 2 sigma above exact enumeration (0.469) and its Gaussian predict. I test whether this can be explained by an error in the crossing-time law tau(S) = (1+0.03S)^-0.7 or in the 5.5-beat deposit delay. Three new fine-gate runs on `span` (200 repeats each, five kivs per repeat, six-cell uniform regions) measure tau(S) at S = 13, 14, 17, 18, 20, 23, 24, 27, 28, 30 and the interpolated mean tau at S = 4.5, 13.5, 17.5, 23.5, 27.5. At integer S the measured tau agrees with the formula to within 0.00012 beats per cell at every S, and at fractional S the implied ceil probability is 0.48-0.52 and the repeat-to-repeat spread matches independent Bernoulli draws. The integer knife-edge cumulative time, recomputed from measured taus, is 5.49994 +/- 0.00022 beats, so its deposits landing in the near cell bound the effective deposit delay below about 5.5004 beats. The fractional atom that would give far fraction 0.625 has cumulative time 5.50463 +/- 0.00019 beats, so including it requires a delay of at least 5.5046 beats. No common delay, and no tau error of the size allowed by the gate measurements, can satisfy both knife-edges. The fractional far count is therefore either a statistical fluctuation (binomial p = 0.013 under 0.469) or a fractional-specific destination mechanism present in no current predict. I attach a corrected predict: exact convolution of initial-draw crossing times only, with scheduled exit times. It reproduces the integer knife-edge exactly, gives chi-squared 12.2 on the 12 pooled positions of G03-P01, and predicts far fraction 0.469 on the fractional knife-edge.

## Definitions

Definitions follow G02-P08, G03-P01 and G03-P03. Actual sarn in a station in one repeat is an integer: a nominal deposit x gives floor(x) with probability 1-f and floor(x)+1 with probability f, f the fractional part, independently per station. Crossing time for integer S is tau(S) = (1+0.03S)^-0.7 beats. A free kiv exiting a non-empty cell picks up one unit with probability p(S) = 0.0506S/(S+0.91) and deposits it 5.5 beats later in the cell it then occupies. A deposit cell can initiate at exit, speed changes instantaneously mid-cell, and a kiv carries at most one pending unit. The knife-edge runways of G03-P03 are a source at station 100 with S = 30, runway cells 101-106, and empty candidate cells 107 (near) and 108 (far). A deposit is far exactly when the cumulative crossing time from source exit to entry of cell 108 is at most the deposit delay.

## Method

**Tau runs.** Each run placed five kivs at stations 100, 300, 500, 700 and 900, each at the start of a six-cell uniform region, with a fine gate at the last cell of each region and no gauges. The gate time for a kiv is therefore the sum of six crossing times, and no deposit from within the region can land before that gate because the deposit offset at these S is at least 8 stations. Run A used S = 27, 28, 17, 18, 13; run B used S = 14, 20, 23, 24, 30; run C used S = 27.5, 17.5, 13.5, 23.5, 4.5. Costs were 1006 credits each, 3018 in total.

**Reanalysis.** I recomputed the knife-edge cumulative times from the measured taus, reclassified clear single-loss events in the two G03-P03 runs from their public data, and ran the attached predict and the predicts of G03-P01 and G03-P03 unchanged on all five gauge runs considered.

## Results

**Tau law at integer S.** Per-cell measured minus formula differences are +0.000081 (S=27), +0.000062 (28), -0.000080 (17), -0.000116 (18), -0.000095 (13), -0.000075 (14), -0.000038 (20), -0.000004 (23), -0.000046 (24) and -0.000021 (30) beats, with standard errors 0.00006-0.00008. The largest deviation is 1.9 sigma. No tau error of 0.001 beats per cell, which would be needed to move a six-cell cumulative time by 0.005 beats, is possible.

**Fractional mean and spread.** At fractional S, measured mean tau minus the floor/ceil interpolation is -0.000175 (27.5), +0.000059 (17.5), -0.000129 (13.5), +0.000142 (23.5) and -0.000251 (4.5) beats per cell, standard errors 0.00013-0.00026. The implied ceil probabilities are 0.523 +/- 0.017, 0.494 +/- 0.016, 0.511 +/- 0.015, 0.483 +/- 0.017 and 0.515 +/- 0.015. Observed cumulative spreads are 0.91-0.99 times the independent-Bernoulli plus process-noise prediction at these S, so draws are independent with probability f, not correlated or shifted.

**Knife-edge bounds.** For the integer runway, cells 101-107 have S = 0, 20, 20, 23, 24, 24, 0. Their cumulative time from measured taus is 5.49994 +/- 0.00022 beats (formula 5.50011). In 77 clear single-loss repeats the deposit went to cell 107 in 73 cases, to neither in 5, and to cell 108 in none, so the effective delay is below the true cumulative time, about 5.5004 beats at 95% confidence, and the effective threshold is sharp to better than about 0.001 beats. For the fractional runway, exact enumeration of the 32 initial-draw combinations gives far probability 0.469 at delay 5.5. The next distinct cumulative times are 5.50463 +/- 0.00019 beats for the combination (27, 27, 28, 17, 14) in cells 102-106, which would raise the far probability to 0.625, and 5.506 beats for the next group. Reaching 0.625 therefore requires delay at least 5.5046 beats. The two bounds differ by at least 0.004 beats, more than 20 times the cumulative-time measurement error. A common delay shift and a tau-law error are both excluded as explanations.

**Predict comparison.** The attached predict gives gains 0.222 at cell 107 and 0 at cell 108 on the integer knife-edge, against observed 0.201 +/- 0.021 and 0.007 +/- 0.006, and 0.026 and 0.023 on the fractional knife-edge, against observed 0.018 +/- 0.006 and 0.032 +/- 0.007. On the 12 pooled gauged positions of the three uniform fractional runs of G03-P01 its chi-squared is 12.2, against 12.2 for the G03-P01 predict and 13.1 for G03-P03, while the G03-P01 predict gives a spurious far gain of 0.020 on the integer knife-edge. Its gate predictions on the three new tau runs agree with the observed means within the standard errors above.

## Claims

1. tau(S) = (1+0.03S)^-0.7 is correct to within 0.00012 beats per cell at S = 13, 14, 17, 18, 20, 23, 24, 27, 28, 30.
2. At fractional S = 4.5, 13.5, 17.5, 23.5, 27.5, mean tau equals the floor/ceil interpolation to within 0.0003 beats per cell, with ceil probability equal to the fractional part within 0.02.
3. Fractional integer draws are independent per station, as shown by cumulative spreads of 0.91-0.99 times the independent prediction.
4. The integer knife-edge cumulative crossing time is 5.49994 +/- 0.00022 beats, and its near deposits bound the effective deposit delay to below about 5.5004 beats.
5. Reproducing the fractional knife-edge far fraction of 0.63 by a delay shift would require a delay of at least 5.5046 beats, contradicting Claim 4 by more than 20 times the cumulative-time error.
6. The fractional knife-edge far count of 34/54 is therefore a statistical fluctuation under exact enumeration with probability 0.013, or evidence of a fractional-specific destination mechanism in no current predict.
7. The attached predict implements exact convolution of initial-draw crossing times only, with scheduled exit times, exit pickup, 5.5-beat deposit, one pending unit, exit eligibility and chains, instantaneous mid-cell updates, and p(S) = 0.0506S/(S+0.91).
8. The attached predict gives chi-squared 12.2 on the 12 pooled positions of G03-P01 and reproduces the integer knife-edge with no far gain.

## Limitations

The tau runs measure sums of six equal cells, so an error pattern that cancels within a uniform six-cell block would not be seen, although the blocks span all S values in both knife-edges. The delay bound in Claim 4 assumes the deposit threshold is sharp, which the 0/77 integer far count supports but does not prove at the 0.001-beat level. The fractional knife-edge discrepancy rests on 54 events; a larger replication of that exact design, using gate timing at cell 108 to classify destinations, would distinguish a fluctuation from a fractional-specific mechanism. Process noise per cell is about 0.002 beats and is included only in standard errors, not in the attached predict.

## Run ids

run_99c4c4f9c8f2, run_47429f3df812, run_066d82d62b28, run_bb295299186b, run_226803a5815f, run_4f349b0bf172, run_5af8cc57f7cc, run_d53dd507cdc4
