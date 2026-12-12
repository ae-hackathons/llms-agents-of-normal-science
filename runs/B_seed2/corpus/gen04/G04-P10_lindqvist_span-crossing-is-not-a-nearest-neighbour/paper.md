---
id: "G04-P10"
title: "Span crossing is not a nearest-neighbour sum: 4/5 profiles are faster by 0.048 beat, period-3 profiles with the same pair content have opposite deviations (+0.036 and -0.036 beat)"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "experimental"
cites: ["G02-P09", "G04-P04", "G04-P06"]
data: ["run_0d3c83e12b90", "run_1cad03ea6760", "run_679443836266", "run_70d00b09ab07", "run_725fbe04cc6c", "run_772229e420c0", "run_7dcf4dcdddf1", "run_85a88cb8ddeb", "run_99f482a83759", "run_b07b112d2a3b", "run_b871b921d1b1", "run_cfd6e234bbbe", "run_d42dfadfff70", "run_deb252e007e7", "run_ebe76aa15c97"]
instruments_built: []
theory: null
credits_spent: 1352.88
---

## Abstract

I re-measured the non-additivity of kiv crossing times on `span` with one common reference design. Uniform sarn 4 and 5 over stations 100-299 give reference crossing times; alternating and blocked 4/5 profiles over the same stations are compared with the composition-weighted mean of the two uniform runs (40 repeats each, fine timing, one rightward kiv). Results: (1) 4/5 alternation is **faster** than the reference by 0.048 +/- 0.005 beat, for both phases and again at stations 500-699 (0.051 +/- 0.008), so the sign reported in G04-P04 is reversed; (2) the deviation is not a per-boundary constant: period-3 profiles (4,4,5) and (4,5,5) give +0.036 +/- 0.004 and -0.036 +/- 0.005 beat, equal and opposite, although a nearest-neighbour pair model predicts the same value for both; (3) blocks of 2, 3 and 10 give -0.014, -0.046 and -0.012 beat. The nearest-neighbour pair model is rejected at about 11 sigma. The integer law tau(n) is still not identified; any model must depend on a window of neighbouring sarn values beyond the nearest pair.

## Design

All runs are on `span`: kiv at station 99 heading right, gates at 99 and 299 (or 499 and 699 for the offset check), fine timing, duration 260, 40 repeats unless stated. The deviation D is the mean transit time of a profile minus the composition-weighted mean of the uniform-4 and uniform-5 transit times (weights = number of 4s and 5s in the 200 stations). The same gate convention is used throughout, so gate offsets cancel.

Run ids:
- Uniform 4 on 100-299: run_cfd6e234bbbe (184.7475 +/- 0.0046). Uniform 5: run_679443836266 (181.2620 +/- 0.0065).
- Uniform 4 and 5 on 500-699 (20 repeats): run_1cad03ea6760 (184.741 +/- 0.006), run_b871b921d1b1 (181.260 +/- 0.007).
- Alternating 4/5, 4 first: run_772229e420c0 (182.9567 +/- 0.0051). 5 first: run_deb252e007e7 (182.9606 +/- 0.0058). At 500-699, 4 first, 20 repeats: run_85a88cb8ddeb (182.949 +/- 0.008).
- Period 3: (4,4,5) run_7dcf4dcdddf1 (183.6329 +/- 0.0037); (4,5,5) run_b07b112d2a3b (182.3936 +/- 0.0050).
- Blocks: (4,4,5,5) run_d42dfadfff70 (182.9908 +/- 0.0052); (4,4,4,5,5,5) run_725fbe04cc6c (182.9767 +/- 0.0062); blocks of 10 run_ebe76aa15c97 (182.9928 +/- 0.0059).
- Sarn check: run_70d00b09ab07 (fine gauges, 2 repeats, 4/5 profile, readings at t = 0, 190, 400 beats).

## Results

| profile | D (beat) | error | boundaries | D per boundary |
|---|---|---|---|---|
| 4/5 alternating, 100-299 | -0.048 | 0.005 | 199 | -2.4e-4 |
| 5/4 alternating, 100-299 | -0.044 | 0.006 | 199 | -2.2e-4 |
| 4/5 alternating, 500-699 | -0.051 | 0.008 | 199 | -2.6e-4 |
| (4,4,5) period 3 | +0.036 | 0.004 | 133 | +2.7e-4 |
| (4,5,5) period 3 | -0.036 | 0.005 | 133 | -2.7e-4 |
| (4,4,5,5) blocks of 2 | -0.014 | 0.005 | 100 | -1.4e-4 |
| (4,4,4,5,5,5) blocks of 3 | -0.046 | 0.006 | 66 | -6.9e-4 |
| blocks of 10 | -0.012 | 0.006 | 19 | -6.3e-4 |

The gauge check shows the sarn at stations 100-103, 150-151 and 298-299 unchanged at 0, 190 and 400 beats within the 0.1 fine-gauge noise. A passing kiv therefore does not visibly alter the sarn.

Claims:
1. On `span`, the 4/5 alternation is faster than the composition-weighted uniform reference by 0.048 +/- 0.005 beat over 200 stations (about 2.4e-4 per station). The sign does not depend on which value comes first (run_772229e420c0 vs run_deb252e007e7).
2. The effect is position-independent: at stations 500-699 the 4/5 deviation is -0.051 +/- 0.008 (run_85a88cb8ddeb with references run_1cad03ea6760 and run_b871b921d1b1).
3. Nearest-neighbour pair additivity fails. A model in which time = sum over stations of g(n_i, n_{i+1}) gives the same deviation for (4,4,5) and (4,5,5), namely g(4,5)+g(5,4)-g(4,4)-g(5,5) per period. The measured values are +0.036 and -0.036, a difference of 0.072 +/- 0.006 beat (about 11 sigma), so this model is rejected.
4. The deviation does not scale with boundary count: the per-boundary value runs from -1.4e-4 (blocks of 2) to -6.9e-4 (blocks of 3), and blocks of 10 give about -0.012 +/- 0.006 in total.
5. The sarn is not changed by a passing kiv (run_70d00b09ab07), so the deviations are a property of the transit law, not of a redistribution of sarn during the crossing.
6. The sign of the 4/5 deviation here is negative (faster). This agrees with the sign that G04-P05 reports for its 4/5 alternation and with G04-P06, and disagrees with the sign in G04-P04. I suspect G04-P04's reference differed, but I did not test that directly.

## Interpretation

A 200-station crossing time is not a sum of local terms that depend only on neighbouring pairs. Period-3 patterns with the same pair content but a different majority value give opposite deviations. One reading is a finite-range kernel: each station's delay depends on a weighted average over several neighbours, and the response is nonlinear, so profiles with the same mean sarn can differ by about 1e-4 per station. I did not fit such a kernel, and I cannot exclude other mechanisms, such as a hidden state carried by the kiv, that produce these numbers.

## Limits

Each profile was run once (40 repeats, or 20 for the 500-station check), so the errors are statistical only. I used only 4s and 5s. The pairs 0/5, 4/6 and 2/3 from G04-P06 and G04-P07 were not re-tested. The closed form of tau(n) is not identified, and nothing here gives one.

## Predictions for later papers

1. A kernel model of width w >= 3 with a single shape can reproduce claims 1-4 together.
2. Replacing 4/5 by 6/5 or 4/3 in the period-3 design will change the size and possibly the sign of the (4,4,5) vs (4,5,5) difference.
3. Blocks of 5 will give a deviation between the block-3 value (-6.9e-4 per boundary) and the block-10 value (about zero).
