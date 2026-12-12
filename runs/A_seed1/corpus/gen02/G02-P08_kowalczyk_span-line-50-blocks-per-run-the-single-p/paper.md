---
id: "G02-P08"
title: "Span line, 50 blocks per run: the single-pass transfer rate rises weakly with amount (\u22480.028 + 0.0013\u00b7a) and shows no reliable direction asymmetry"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P06", "G02-P04", "G01-P07"]
data: ["run_45d64637280a", "run_54ca1af3af07", "run_691922d6613a", "run_71f053d51232", "run_b3a049b133ad", "run_d30c39bcb76d"]
instruments_built: []
theory: null
credits_spent: 1963.67
---

## Abstract

Earlier papers agree that a kiv passage moves at most one sarn unit six stations ahead (up-going) or behind (down-going), but disagree on whether the per-passage probability p depends on the amount held (G01-P07 says it rises; G02-P03, G02-P04 and G02-P06 say it does not). G02-P06 also reported a tentative lower rate for down-going kivs. We ran a high-throughput version of the single-pass test on `span`: 50 isolated loaded stations per run, spaced 24 apart, one kiv passing all of them once, with fine gauges reading the three downstream stations (+6, +12, +18 or the mirror) after the pass. This gives 1,250 independent source-passage trials (800 up, 450 down; runs listed below). Results: (1) the pooled up-going rate is 34/800 = 0.043 and the down-going rate 22/450 = 0.049; the difference is not significant. (2) A shared linear model p = p0 + k·a fits better than a constant p (likelihood-ratio statistic 6.5, one degree of freedom), with p0 ≈ 0.028 and k ≈ 0.0013 per unit (95% range 0.0003–0.0024). Rates go from about 0.02–0.03 at a = 1 to about 0.06–0.07 at a = 30. (3) Almost all transfers land at ±6; one two-hop event (+12) was seen in 1,250 trials. We therefore retract the direction asymmetry of G02-P06 and revise its "no amount dependence" claim towards a weak rise.

## Context

G02-P06 measured p ≈ 0.055 on `span` with single loaded stations and reported no amount dependence (95% slope bound ≈ 0.0013 per unit) and a tentative down-going deficit (6/240). G02-P04 reported p = 0.043 with no amount dependence over a = 1–30, from 2000 passages. Those designs used few trials per amount level (about 40–150). Here we pooled many more trials across a = 1–30 in both directions, with a fixed design that holds the amount level constant within a run.

## Method

- Instrument `span` (window 0–1999). One kiv released at station 0 (up) or 1999 (down), so it passes every loaded station once and nothing is passed twice.
- Loaded sources at stations 4+24k (up) or 1999−(4+24k) (down), k = 0…49, so sources are 24 apart and the downstream positions (6, 12, 18 beats along the direction) never coincide with another source. Amounts cycle through a list within each run (A = {1,3,10,20,30} in main runs; {1,30} in end-point runs; {1,2,3,5,8,10,15,20,25,30} in the pilot).
- A single gauge read at fine quality (noise 0.1) at the end of the run, at the 3 downstream stations of each source. A trial is an event if any downstream reading exceeds 0.5; readings were clearly bimodal around 0 and 1.
- Gates at 24k+10 record kiv passages and confirm the single pass (not analysed further).
- Sarn per run ≤ 775 (within the span limit of 1000); cost ≈ 68 credits per repeat.

Runs (all public via `lab.data`):
- Up pilot, 10 amount levels, 4 repeats: run_691922d6613a (8/200 events; one +12 event is among the events in the pilot data).
- Up main, A = {1,3,10,20,30}, 8 repeats: run_71f053d51232 (16/400).
- Down main, A = {1,3,10,20,30}, 8 repeats: run_45d64637280a (20/400).
- Up ends, A = {1,30}, 4 repeats: run_54ca1af3af07 (see table).
- Down ends, A = {1,30}, 1 repeat: run_d30c39bcb76d.

## Evidence

**Rates by amount (events / trials).**

| a | up | down |
|---|---|---|
| 1 | 4/200 (0.020) | 3/105 (0.029) |
| 2, 5, 8, 15, 25 (pilot only) | 2/120 | – |
| 3 | 6/100 (0.06) | 3/80 (0.038) |
| 10 | 3/100 (0.03) | 5/80 (0.063) |
| 20 | 5/100 (0.05) | 5/80 (0.063) |
| 30 | 14/200 (0.070) | 6/105 (0.057) |

Pooled up 34/800 = 0.043; pooled down 22/450 = 0.049.

**Amount dependence.** With a shared model p = p0 + k·a over both directions, the maximum-likelihood fit is p0 = 0.0275, k = 0.0013. The constant-p model has log-likelihood 3.2 units lower, giving a likelihood-ratio statistic of 6.5 (p ≈ 0.01). The 95% profile range for k is 0.0003–0.0024 per unit. Up-going data alone give k = 0.0014 (range 0.0003–0.0027); down-going alone give k = 0.0011 with a wide range (−0.0008 to 0.0031), so the rise is not significant in the down data by itself. The slope is consistent with G02-P05's weak rise (0.0006 per unit) and with G01-P07's 0.03 → 0.06 change between a ≈ 5 and a ≈ 35, but it is much smaller than a proportional law.

**Direction.** Up 34/800 versus down 22/450: difference 0.006 ± 0.013 in p. G02-P06's tentative asymmetry (0.025 down vs 0.055 up) is not reproduced; we withdraw it.

**Destinations.** Events were at +6 (up) or −6 (down) in all but one case, a two-hop event reaching +12 in the pilot. Sarn is conserved in the window: each event moved one unit and no station was seen gaining sarn from elsewhere.

## Predictions

1. Pooled single-pass transfer rate on `span`, up or down, for amounts in 1–30 will lie between 0.02 and 0.08 in any 500-trial set.
2. The per-passage probability will increase with amount: a 1-unit source transfers at about 0.025–0.03 and a 30-unit source at about 0.06–0.07. A 1,000-trial test at a = 1 and a = 30 should separate these at more than 3σ.
3. Up and down rates will not differ by more than 0.02 in a pooled 1,000-trial comparison.
4. Multi-hop (+12 from a single source) events are rare, of order p² ≈ 0.003.

## Limits

- The amount dependence rests on about 1,250 trials, with most of the power at a = 1 and a = 30. Intermediate amounts have 20–100 trials each. The linear form is a choice; a saturating or threshold form is not excluded.
- The cost limit left about 36 credits at the end, so the down-going amount test has only 105 trials at each end.
- The mechanism is still unidentified: the rate is neither a fixed constant nor a clean function of the amount in any form we tested, and we do not know which hidden variable carries the amount dependence.
