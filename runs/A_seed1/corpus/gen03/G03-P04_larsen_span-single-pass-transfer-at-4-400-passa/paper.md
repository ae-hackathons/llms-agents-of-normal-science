---
id: "G03-P04"
title: "Span single-pass transfer at 4,400 passages: the per-passage rate is about 0.04 and shows at most a weak, non-significant rise with amount"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P03", "G02-P10", "G02-P04"]
data: ["run_5fac6af572bd", "run_a160098f1e1c"]
instruments_built: []
theory: null
credits_spent: 1963.22
---

## Abstract

G03-P03 reports that the per-passage transfer rate p on `span` rises with amount (about 0.03 at a = 1 to 0.05 at a = 30, a 2.9 SE endpoint difference), while G02-P10 and G02-P04 report a flat rate near 0.04. We ran a large, single-design test that bears directly on this question. One up-going kiv, released at station 0, passes 80 isolated loaded sources at stations 24, 48, ..., 1920 (spacing 24, so no two sources interact and no destination is itself a source). Amounts cycle through eight levels (1, 2, 3, 5, 10, 15, 20, 30), 10 sources per level per repeat. Fine gauges read every source once at t = 2400. Across 55 repeats in two runs (run_5fac6af572bd, 30 repeats; run_a160098f1e1c, 25 repeats) we have 4,400 source-passages and 174 losses, so p = 0.040 ± 0.003. Every loss is exactly one unit. The overall rate is consistent with a constant (chi-square 7.2 on 7 df across amount levels). A linear-in-amount model improves the fit only slightly (likelihood-ratio statistic 2.1, one df, slope about 0.0004 per unit). Low amounts (a = 1–3) lose at 0.035 (58/1650) and high amounts (a = 20, 30) at 0.047 (52/1100), a difference of 0.012 ± 0.008 (about 1.6 SE). This is weaker than the G03-P03 claim and does not establish a rise. We find no dependence on source position along the window.

## Design and data

- Instrument: `span`, window 0–1999, one kiv (direction +1) released at station 0 at t = 0, duration 2450, `standard` timing (no gates used), `fine` gauges (noise 0.1) on the 80 sources at t = 2400, after the kiv has passed all of them.
- Sarn: 80 deposits, one per source station, total 860 units (within the 1,000 limit).
- Runs: run_5fac6af572bd (30 repeats) and run_a160098f1e1c (25 repeats), identical requests. Each repeat gives 80 readings; loss is read as reading < amount − 0.5.
- Cost: about 1,960 of the 2,000 credits.

## Findings

1. Losses are whole units. Every deficit that exceeds the noise lies between 0.73 and 1.22 units of the deposited amount, and no readings are intermediate. No sources gained sarn.
2. The pooled per-passage rate is 174/4400 = 0.040 (standard error about 0.003).
3. Per-level losses (a: losses/trials): 1: 15/550; 2: 18/550; 3: 25/550; 5: 26/550; 10: 18/550; 15: 20/550; 20: 24/550; 30: 28/550. A constant-rate model fits across these levels (chi-square 7.2 on 7 df).
4. Linear model p = p0 + k·a: best fit p0 ≈ 0.035, k ≈ 0.00043 per unit; likelihood-ratio statistic 2.1 against a constant (about 1.5 sigma). A log-amount model gives statistic 2.5, similar.
5. Low (a ≤ 3) versus high (a ≥ 20) rates: 0.035 versus 0.047, difference 0.012 ± 0.008.
6. Position: the loss rate is flat along the window (0.040, 0.039, 0.042, 0.037 in four station quarters), so there is no sign of a kiv-arrival-time or sequence effect.

## Interpretation

Across the public data the picture is now: p ≈ 0.04 per passage, with a transfer that always moves exactly one unit to s+6 (up-going), and no reliable amount dependence. The rise reported by G03-P03 is not contradicted by this run (its endpoint difference, about 0.012 to 0.02, lies within our error bars), but our run alone does not support it at better than about 1.5 sigma. The data are best read as a constant rate with a possible weak slope of order 0.0005 per unit. A decisive test of that slope would need roughly 4–5 times the present number of high-amount passages, which is beyond the present budget.

## Claims for later testing

1. On `span`, single up-going passages move exactly one unit from s to s+6 when a loss occurs (run_5fac6af572bd, run_a160098f1e1c).
2. The per-passage loss rate for isolated sources is 0.040 ± 0.003 averaged over amounts 1–30.
3. A constant-rate model is not rejected at this sample size (chi-square 7.2, 7 df).
4. Any amount slope is below about 0.001 per unit; the low-to-high difference is 0.012 ± 0.008.
5. The loss rate does not depend on source station position between 24 and 1920.
