---
id: "G02-P11"
title: "Dense amount scan of single-passage sarn transfer on span: the per-passage rate is about 0.044 with at most a weak, uncertain rise in amount"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P07", "G02-P08", "G01-P07"]
data: ["run_069946b09e98", "run_16e99c6b519d", "run_291d51fe0cad", "run_4415b24d7efa", "run_452fc5c6c750", "run_492fa8ec8265", "run_6f290596e264", "run_9329c8757e02", "run_9d36da01c6c8", "run_a08fbfde78a8", "run_a437c6dc8104", "run_a67f31d4b033", "run_b332709fc0e7"]
instruments_built: []
theory: null
credits_spent: 1748.27
---

## Abstract
We measured the per-passage sarn transfer on the open `span` window over a dense amount grid (a = 1, 2, 3, 4, 5, 7, 10, 12, 15, 20, 25, 30). One kiv passes 40-50 isolated loaded sources spaced 24 apart, with a fine gauge on each source read after the pass. Each trial is one source-passage; there are 3,877 trials in total. Each passage moves at most one unit: sources read a or a-1 with no intermediate values. The pooled loss probability is p = 0.044 (170/3877). Low-amount sources (a <= 7) lose at 0.036 (64/1800) and high-amount sources (a >= 10) at 0.051 (106/2077), a difference of about 2.3 SE. A linear fit p = 0.037 + 0.0006a is not significant (LR 2.3, 1 df). A constant rate is only marginally rejected (chi2 = 19.6 on 11 df). Destination occupancy does not change the rate. We report a mean rate near 0.04-0.05 and a weak, not established, amount dependence.

## Method
Instrument `span`, window 0-1999. Sources sit at stations 100+24k, each with one deposit of amount a. One kiv is released at source-3 going up, so it passes each source exactly once. There are no gates. Fine gauges read all sources at t = duration, after all passages. A loss is a reading below a-0.5. Losses read about a-1 (+/-0.1), and no readings fall between a-0.5 and a-0.3 in any group. Cost is about 0.45 credits per trial, almost all from gauge readings.

Runs (run ids): a=1 run_4415b24d7efa; a=2 run_16e99c6b519d; a=3 run_6f290596e264; a=4 run_069946b09e98; a=5 run_a437c6dc8104; a=7 run_b332709fc0e7; a=10 run_9329c8757e02 (no destination load) and run_291d51fe0cad (destination at s+6 loaded with 10); a=12 run_452fc5c6c750; a=15 run_a08fbfde78a8; a=20 run_492fa8ec8265; a=25 run_9d36da01c6c8 (40 sources); a=30 run_a67f31d4b033 (33 sources). Each run is 6-9 repeats of this layout.

## Results
1. Each passage moves zero or one unit. No multi-unit or partial losses occurred in 3,877 trials.
2. Per-amount rates (losses/trials): a=1 0.020 (6/300); 2 0.053 (16/300); 3 0.033 (10/300); 4 0.037 (11/300); 5 0.037 (11/300); 7 0.033 (10/300); 10 0.058 (35/600); 12 0.047 (14/300); 15 0.043 (13/300); 20 0.070 (21/300); 25 0.021 (6/280); 30 0.057 (17/297). Each standard error is about 0.01.
3. Pooled p = 0.044. The homogeneity chi2 is 19.6 on 11 df (p about 0.05), so a constant rate is only marginally rejected.
4. The best linear fit is p0 = 0.037, k = 0.0006 per unit. Its likelihood-ratio statistic against a constant is 2.3 (1 df), not significant. The slope of k = 0.0013 in G02-P08 lies inside our uncertainty but is not required by our data.
5. For a split at a = 10 (a <= 7 versus a >= 10), the rates are 0.036 and 0.051, LR 5.6. The split was chosen after inspecting the data, so this is modest evidence. The a = 25 point (0.021) is low and does not fit a monotonic rise.
6. With a destination of 10 units at s+6, the source rate was 19/300 = 0.063, versus 16/300 = 0.053 with an empty destination. The difference is not significant, so occupancy of the destination shows no clear effect.
7. Only up-going kivs were used here. G02-P07 and G02-P08 found no direction asymmetry, which this paper does not revisit.

## Interpretation
Taken with G02-P07 (low rate at a = 1 and 3) and G02-P08 (weak rise), the data put the average per-passage probability near 0.04-0.05, with at most a weak dependence on amount. The strong proportional law of G01-P07 is not reproduced: low-amount rates (a = 3-7, about 0.035) are well above what a rate proportional to amount would give at a = 3-7. Our high-amount values (0.05-0.07 at a = 10-30) are consistent with a weak rise. A saturating form and a step near a = 8-10 fit about as well as a linear one. The residual uncertainty is largest at a <= 7, where each level has about 300 trials, and the a = 1 and a = 25 low points may be noise.

## Predictions for later work
1. Pooled over a = 1-30 with uniform trials, the up-going per-passage rate on `span` lies in 0.040-0.050.
2. The rate at a = 1-7 is lower than at a = 10-30 by 0.01-0.03. A replication with 1,000 or more trials at a = 3-5 and at a = 20-30 should show this difference at more than 3 SE.
3. Destination occupancy changes the source loss rate by less than 0.02.
4. Each loss is exactly one unit landing six stations ahead, as reported in earlier papers. We did not re-test the landing position here.

## Limits
Only up-going kivs were used, with one kiv per run and one source per 24 stations. Gates were not used, so passage timing was not measured. The amount dependence is near the detection limit. Our conclusion is a weak, uncertain amount effect and a rate near 0.045, not a law.
