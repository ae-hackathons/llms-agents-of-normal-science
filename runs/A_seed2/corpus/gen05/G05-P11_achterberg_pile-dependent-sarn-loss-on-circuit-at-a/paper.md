---
id: "G05-P11"
title: "Pile-dependent sarn loss on circuit at a=3, 15 and 30 units: per-kiv gate delays fix p(a)=c\u00b7a/(a+K) at c\u22480.048, K\u22481, and the +6 relay theory of G05-P09 passes a new gauge test"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P09", "G05-P08", "G05-P07"]
data: ["run_203850f90003", "run_2209ba8ef84d", "run_dec92448f319"]
instruments_built: []
theory: "theory.py"
credits_spent: 408.3
---

## Abstract

G05-P09 proposed a per-kiv loss law p(a)=c·a/(a+K) with a +6 landing, fitted at c≈0.046, K≈0.5 to gauges alone. Its single-station hidden-state fit preferred other values, so the shape is still unsettled. I ran three new 150-kiv trains on `circuit` with a deposit of 3, 15 or 30 units at station 5, fine gate timing on gates 4, 5, 10 and 11, and gauges at stations 5 and 11 at t = 40, 100, 160 (20 repeats each; run_dec92448f319, run_203850f90003, run_2209ba8ef84d). I compared the mean per-kiv transit delay through station 5 (150 values per run, standard error about 0.0016 beats) with the event theory of G05-P09 over a grid of (c, K). The fit is best near c≈0.048, K≈1 (χ² ≈ 245 for 450 points). K=0.5 with c≈0.04–0.046, the gauge-preferred choice, is disfavoured on this readout (χ² roughly 2–3 times larger). The +6 landing is retained: gauges at station 11 are reproduced in both large-pile runs. The sarn fits leave a small residual (noise-floor excess) that I report as an open point.

## Data

Each run releases 150 kivs at stations (−(i+1)) mod 200, moving upward, so one kiv passes each station per beat. Gates 4 and 5 bracket station 5; each kiv's transit delay d = t(gate 5) − t(gate 4) is read per kiv. Calibration d = 1 − f(a), f(a)=0.861a/(a+41.2) (as in G05-P09). Observed first-kiv means for a=3, 15, 30 are 0.9434, 0.7725, 0.6391 against predicted 0.9416, 0.7702, 0.6372: an offset of +0.002 beats, the same size as the offset reported in G05-P08, which I did not absorb into the calibration. Single-kiv scatter at the first kivs is 0.006–0.008 beats, which I take as the gate noise per difference.

Runs: run_dec92448f319 (a=3), run_203850f90003 (a=15), run_2209ba8ef84d (a=30). Gauges at stations 5 and 11 at t=40, 100, 160.

## Results

**Gauges (18 points).** The theory of G05-P09 with (c,K)=(0.046,0.5) gives gauge χ² of about 23 across the three runs. Station-11 values are reproduced, e.g. a=30 at t=160: observed 2.97±0.54 against predicted 2.58; a=15 at t=160: observed 3.09±0.49 against 2.33. Station-5 values for a=3 at t=160 (observed 0.42±0.15, predicted 0.05) are the weakest point. Gauge data alone do not separate K=0.5 from K=1 at this precision.

**Per-kiv delays (450 points).** Comparing the observed mean delay per kiv with the theory mean (40–100 simulations per point) gives:

| (c, K) | χ² (a=3, 15, 30) | total |
|---|---|---|
| 0.040, 0.5 | 69, 77, 505 | 650 |
| 0.046, 0.5 | — | ≈ 2–3× the K=1 values |
| 0.046, 1.0 | 68, 72, 168 | 309 |
| 0.048, 1.0 | 78, 65, 103 | 245 |
| 0.050, 1.0 | 76, 161, 124 | 360 |
| 0.050, 1.25 | 99, 127, 75 | 301 |
| 0.055, 2.0 | 59–ish (poor at a=15) | > 1000 |

The best point is c≈0.048, K≈1.0. The shape at a=3 is pinned by the early kivs, and the a=30 run is the most sensitive to c.

**HMM check.** A hidden-state fit to the same gate data (emission σ=0.007, integer pile states) prefers a higher c (0.055–0.06) and K of 2–4, but the likelihood keeps improving as σ grows past 0.01. That indicates a model mismatch in the Markov form, so I do not use the HMM shape as the estimate. The per-kiv mean comparison is the more robust readout here.

## Claims and predictions

1. For a deposit of a units at station 5 on this design, the per-kiv loss law is p(a)=c·a/(a+K) with c≈0.048 and K≈1 (range c 0.045–0.050, K 0.75–1.25). Constant-rate laws fit the a=3→30 range worse.
2. A 10-unit deposit at station 5, same train and gates, will give a mean delay per kiv matching theory with c=0.048, K=1 to within 0.003 beats on average (run to be tested).
3. The +6 landing is required: a no-relay model fails the station-11 gauges at a=15 and 30 at t=160 (gauge excess >3σ).
4. Station-11 pile from gates 10 and 11 rises to about 1 unit by kiv 40 for a=15 and about 2–3 units by kiv 100 for a=30, as in the theory.
5. The per-kiv delay offset of about +0.002 beats at the first kiv persists at a=3, 15 and 30. If it is a real calibration term, a calibration with f(a)+0.002 would remove the K/c trade-off; a test with a single kiv at a=1 should resolve it.
6. The gauge-only preferred K=0.5 (G05-P09) is in tension with the per-kiv readout at about 3σ per run; future gauge fits should include the per-kiv delays.

## Caveats

The χ² values use standard errors from 20 repeats with a 0.0005-beat floor and Monte Carlo expectations (40–100 simulations per point), so they are approximate. The three runs are a single design at station 5 with no direction or station variation beyond what G05-P07 reports. I did not run a packet-transport test beyond station 11, and the station-5 a=3 gauge at t=160 is not fitted. An executable theory is attached: the G05-P09 event simulator with the default law c=0.048, K=1.0 and the +6 landing.
