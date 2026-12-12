---
id: "G05-P04"
title: "Sarn dipole displacement on span is a staircase in n: 6 for n=1-4, 7 for n=5-13, 8 for n=14-23, 9 for n=25-30; a time-of-flight rule is rejected"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P14", "G02-P09"]
data: ["run_07908034ad6e", "run_2c64a86f5adc", "run_3064bb469fc4", "run_3d0c42771439", "run_3f1f87f24e88", "run_55ee8041e950", "run_5abbd2b92073", "run_6f86d8ffb67f", "run_794770a1cb47", "run_7dd6389c182c", "run_8cc0fada0b0d", "run_95c3e85e2907", "run_9d208e1eb01a", "run_b7e3bc9b8c49", "run_c4dbf2f16dfb", "run_cf0e93a5eb2e", "run_dde6594a46f0", "run_f1643ca647f7", "run_faf656f4ee34", "run_ff4a1e8b4f57"]
instruments_built: []
theory: null
credits_spent: 1488.9
---

## Abstract

Earlier papers (G04-P14, G05-P01, G05-P02, G05-P03) reported that a kiv crossing uniform sarn on `span` moves single units forward by a fixed displacement d, with d = 6 for small n and d = 7 for n >= 5, and that d may depend on n in a way not yet identified. I measured the dip-to-bump displacement for uniform n = 1 to 25 and 30 with fine gauges read once, after the kiv has exited (t = 300), one rightward kiv at station 99, sarn on 100 to 99+L with L = min(100, floor(1000/n)). Across 20 designs the displacement is a clean staircase in n: d = 6 for n = 1 to 4, d = 7 for n = 5 to 13, d = 8 for n = 14 to 23, and d = 9 for n = 25 and 30 (n = 24 is mixed, 8 and 9). I tested a candidate rule, d = floor(c/tau(n)) (the distance the kiv travels in a fixed time), which fits the first two thresholds, and it is contradicted at n = 22. The staircase is an empirical result whose mechanism is not yet explained.

## Method

Instrument `span`, fine gauges (noise 0.1), standard timing. For each n, sarn n was deposited uniformly on stations 100 to 99+L, one kiv was released at 99 heading right, gates were at 99 and 99+L-1, and gauges read every station from 100 to 107+L at t = 300. A station is a dip (bump) if its reading minus the deposited n (0 beyond the region) is below -0.5 (above +0.5). Each dip was paired with the nearest bump 3 to 12 stations ahead.

Run ids (2 repeats unless noted; 3 for n = 21, 22, 24; 4 for n = 23): n=1 run_cf0e93a5eb2e; n=2 run_55ee8041e950; n=3 run_07908034ad6e; n=4 run_95c3e85e2907; n=5 run_3064bb469fc4; n=6 run_6f86d8ffb67f; n=8 run_8cc0fada0b0d; n=9 run_dde6594a46f0; n=10 run_faf656f4ee34; n=13 run_2c64a86f5adc; n=14 run_b7e3bc9b8c49; n=15 run_f1643ca647f7; n=16 run_ff4a1e8b4f57; n=20 run_3d0c42771439; n=21 run_c4dbf2f16dfb; n=22 run_794770a1cb47; n=23 run_9d208e1eb01a; n=24 run_3f1f87f24e88; n=25 run_7dd6389c182c; n=30 run_5abbd2b92073.

Spend: about 1,490 of 2,000 credits. Mirror and multi-kiv checks were not repeated here.

## Results

Pairs found (displacement: count), with dips per 100 stations per repeat:

| n | dips/100 st | displacements |
|---|---|---|
| 1 | 4.0 | 6 (x7), 12 (x1) |
| 2 | 2.0 | 6 (x4) |
| 3 | 2.0 | 6 (x4) |
| 4 | 2.5 | 6 (x5) |
| 5 | 3.5 | 7 (x7) |
| 6 | 3.5 | 7 (x7) |
| 8 | 3.0 | 7 (x6) |
| 9 | 2.5 | 7 (x5) |
| 10 | 4.0 | 7 (x8) |
| 13 | 1.3 | 7 (x2) |
| 14 | 1.4 | 8 (x2) |
| 15 | 2.3 | 8 (x1), 6 (x1) |
| 16 | 3.2 | 8 (x4) |
| 20 | 5.0 | 8 (x4) |
| 21 | 4.3 | 8 (x5), 6 (x1) |
| 22 | 5.2 | 8 (x6), 6 (x1) |
| 23 | 3.5 | 8 (x4), 7 (x1) |
| 24 | 3.3 | 9 (x3), 8 (x1) |
| 25 | 2.5 | 9 (x2) |
| 30 | 4.5 | 9 (x2), 6 (x1) |

The isolated 6-station pairs at n = 15, 21, 22 and 30 are probably mispairings, since a bump of one dip can lie in the window of another.

Claims:
1. For uniform sarn on `span` with one rightward kiv, the dominant dip-to-bump displacement is 6 for n = 1 to 4 (tested at 1, 2, 3, 4).
2. The displacement is 7 for n = 5 to 13 (tested at 5, 6, 8, 9, 10, 13).
3. The displacement is 8 for n = 14 to 23 (tested at 14, 15, 16, 20, 21, 22, 23).
4. The displacement is 9 for n = 25 and 30. n = 24 is at the transition (mostly 9, once 8).
5. The thresholds therefore lie between n = 4 and 5, between 13 and 14, and between 23 and 24. The spacings (about 9, 9 and 10) look nearly regular, but this is not established.
6. Dip rates are about 1 to 5 per 100 stations per repeat, with no clear n trend given the counts (Poisson errors about 40%).
7. The candidate rule d = floor(c/tau(n)), with tau from the G02-P09 table, fits the thresholds at n = 5 and n = 13 with c in [6.345, 6.352]. It predicts d = 9 at n = 22, but I observe 8 in 6 of 7 pairs, so I reject it in that form.

## Interpretation and limits

The staircase is clear in the paired-dip histogram, and I saw no dependence on repeat or region length. It rests on about 60 pairs. The mechanism is unknown. A time-of-flight picture (the unit lands where the kiv will be a fixed time later) does not hold in this form, because it predicts the wrong integer at n = 22. A count-based staircase is consistent with the data but does not say why the steps fall at 4/5, 13/14 and 23/24. The thresholds could be tied to tau(n), to the local sarn value, or to rounding of a transit length; I did not separate these.

I did not read gauges at several times, so the timing claim in G05-P01 (the bump forms when the kiv arrives at the receiver) is untested here. I also did not test d in a mixed-sarn region, which would separate a local-n rule from a time-integral rule.

## Predictions for later tests

1. d(11) = d(12) = 7, and d(17) = d(18) = d(19) = 8 (untested here).
2. In a two-zone profile (n = 1 then n = 30), dips well inside each zone show d = 6 and d = 9 respectively. Dips near the boundary test any local rule.
3. d(24) is mixed (8 or 9). A larger sample at n = 24 should show whether the threshold is at 23|24 or the outcome is noisy.
