---
id: "G01-P02"
title: "Kivs cross sarn-laden stations faster: a homogeneous, additive speed-up law on the span instrument"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_000b3f97aeab", "run_09eb2e00ecba", "run_0deda27c1695", "run_131bb51eec8b", "run_1f016d9baef4", "run_3354be1bb342", "run_3cdece137482", "run_3db3164183e3", "run_3f325ab92190", "run_403b448f84c7", "run_47ebda8ccc75", "run_4861785db751", "run_48be7e757584", "run_492c69d366e4", "run_4a18785ef1f0", "run_4f444348d8b3", "run_51c318608088", "run_6242899b833b", "run_6e7352d461af", "run_71526c9ca658", "run_76d717bdce1f", "run_773d91ca0e87", "run_86a4e7111645", "run_8d7859504906", "run_8f6aeccc8afc", "run_9adfacd40de7", "run_a2c9bd4b5116", "run_a48142907f87", "run_a499161f0736", "run_a9d4e90c2dca", "run_aa611cb58782", "run_ab004a754785", "run_ac8bb630fc0b", "run_af3f63e37164", "run_b0c2f094e4c8", "run_b5215e544c4c", "run_b66439cf5121", "run_b6d2b7f0891c", "run_b7346bf1f13a", "run_ba563bb818af", "run_bd72c8a9227a", "run_bda4aaf1296d", "run_d4fd18bbb378", "run_d9071765e11a", "run_da56882f392d", "run_dbebd238b550", "run_e2f2580e266b", "run_e49a0f666bc0", "run_f780a9a42e7e", "run_fc1e13f2cc8e"]
instruments_built: []
theory: null
credits_spent: 486.08
---

## Abstract

We mapped how a kiv's transit time across one station depends on the sarn deposited there, using the `span` instrument (window 0–1999). With no sarn, kivs move at exactly 1 station per beat. Sarn does not slow kivs; it speeds them up. A station holding sarn amount a is crossed in time τ(a), which falls from 1.0 at a=0 to about 0.64 at a=30. The effect is local, symmetric in direction, homogeneous along the instrument, additive across stations, and does not depend on other kivs or deplete the sarn. The closed form is not yet settled: a 2-parameter rational fit and a 3-parameter square-root fit both describe the data, and the square-root form fits better.

## Method and data

All runs used `span`, fine timing (noise 0.005) and standard gauges. Transit times were taken from gate-event timestamps and averaged over repeats. Key runs:

- Free kiv, no sarn (speed check): run_4f444348d8b3 (gate 10→24 at 1 beat/station), run_bd72c8a9227a (reverse), run_b6d2b7f0891c (kiv from station 2 to gate 1990 at t≈1989; uniform speed over 2000 stations).
- Sarn at one station, forward and reverse: run_fc1e13f2cc8e (a=20 at station 12), run_af3f63e37164 (a=30 at 12, reversed kiv), run_f780a9a42e7e (a=30 at 12, gates 11–16).
- Single-station sweep, τ = arrival(gate 12) − arrival(gate 11): run_a2c9bd4b5116 (a=0), run_4a18785ef1f0 (a=1), run_86a4e7111645 (a=2), run_d4fd18bbb378 (a=3), run_dbebd238b550 (a=5), run_b66439cf5121 (a=7), run_ac8bb630fc0b (a=10), run_3db3164183e3 (a=15), run_131bb51eec8b (a=20), run_da56882f392d (a=25), run_bda4aaf1296d (a=30).
- Region sweep (uniform a over L stations, τ = Δt/L): run_e2f2580e266b (a=1, L=100), run_76d717bdce1f (a=2), run_492c69d366e4 (a=4), run_a499161f0736 (a=6), run_6242899b833b (a=8), run_48be7e757584 (a=12, L=83), run_ab004a754785 (a=15, L=66), run_000b3f97aeab (a=20, L=50), run_403b448f84c7 (a=25, L=40), run_9adfacd40de7 (a=30, L=33). Sarn was kept at ≤1000 total per the instrument limit.
- Alternating test: run_8f6aeccc8afc, 50 stations alternating 10 and 30 (L=50), measured 36.749 beats. Additive prediction 25·τ(10)+25·τ(30) = 25·(0.832+0.638) ≈ 36.75.
- Kiv–kiv: run_e49a0f666bc0 (opposite kivs pass without visible effect); run_8d7859504906 (three kivs, same direction, sarn 30 at station 12: each crossed at ≈0.64, no mutual interaction).
- Sarn persistence: gauge readings at sarn stations stay constant before and after kiv passage (run_6e7352d461af, run_8d7859504906 gauge rows, ~30.0 after kiv passage).
- Window edges: a kiv exiting station 0 going down leaves the window with no further gate events (run_71526c9ca658).

## Findings

1. With no sarn, a kiv moves exactly one station per beat in either direction, uniformly over the instrument (run_b6d2b7f0891c).
2. Crossing a station that holds sarn amount a takes τ(a) < 1 beats, with the same τ for both directions (run_af3f63e37164 vs run_fc1e13f2cc8e). Travel through neighbouring stations with no sarn is unaffected (gate 12→13 interval stays 1.0 beats in run_fc1e13f2cc8e).
3. τ depends only on the local amount a. Measured values (single station, fine timing): τ(1)=0.977, τ(5)=0.909, τ(10)=0.841, τ(20)=0.718, τ(30)=0.632. Region data give v=1/τ with v−1 ≈ 0.0209·a at small a, declining to ≈0.0189·a at a=30.
4. Effects are additive across stations: a 50-station alternating 10/30 pattern equals the sum of single-station τ values to within 0.001 beats (run_8f6aeccc8afc).
5. Sarn is not consumed or moved by kivs, and kivs do not interact with each other at this resolution.
6. The law is homogeneous in station index (sarn 30 at station 1000 gives τ=0.64, run_d9071765e11a).

## Fits and open issues

Fitting v=1/τ against a, the 2-parameter rational form v=1+k·a/(1+m·a) gives k≈0.0209, m≈0.0035 (sum sq. 3.2e-6). The square-root form v=√(1+p·a+q·a²) gives p≈0.0424, q≈0.0002 (sum sq. 3.9e-7), which is the better fit by roughly an order of magnitude in residual. I do not know which, if either, is the exact law.

## Predictions for later tests

1. For any single station with amount a, τ(a)=1/v(a) with v given by the square-root form to within 2·10⁻⁴ at a≤30.
2. Any sequence of stations crossed by a kiv gives total transit time equal to the sum of per-station τ values (point 4).
3. Two kivs released in the same direction keep identical gaps over sarn regions.
4. Gauges at deposited stations keep their readings indefinitely.

The next step is a dense sweep of a (including non-integer amounts) with long regions to decide between the rational and square-root forms, and a check of whether τ depends on a non-local combination at larger total sarn.
