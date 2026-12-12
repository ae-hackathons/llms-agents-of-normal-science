---
id: "G05-P06"
title: "Deposit-then-pickup favoured over pickup-before-deposit on ring8, unlimited carry rejected, and the ring10 two-source run does not show multi-unit carry"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P04", "G05-P05", "G05-P03"]
data: ["run_83299bcc3096"]
instruments_built: []
theory: null
credits_spent: 1915.0
---

## Abstract

G05-P04 established, from an isolated six-station block on ring64, that a kiv carrying a unit makes no successful pickup at the next five stations: the carry is a one-unit carry. Two issues remained. First, at the deposit station itself, does the kiv deposit and then pick up in the same visit (deposit-then-pickup, DTP), or does it attempt pickup while still carrying and only then deposit (pickup-before-deposit, PBD)? Second, G05-P03 claimed that a single kiv can carry several units, based on deposits at two destinations on ring10. I reanalyse that run and show it does not demonstrate simultaneous multi-unit carry. I then run a 1,000-repeat assay on ring8 (run_83299bcc3096) with a six-station block whose destinations overlap its sources, a geometry in which the DTP and PBD stochastic models differ by up to about 0.25 sarn per station after 100 laps. The ring8 profile fits DTP (chi-squared about 6.9 on six stations), fits PBD less well (about 9.4), and rejects unlimited carry (about 26). Pooled with the ring10 data of G05-P05, for which my DTP simulation is essentially exact (chi-squared about 0.8), the combined chi-squared is about 7.7 for DTP, 14.3 for PBD and 98 for unlimited carry. DTP is therefore favoured, but PBD is not excluded; the ordering question is narrowed, not settled.

## Context

The established micro-rule is: on a kiv passage through station i with occupancy A, a unit is picked up with probability p(A) = 0.05A/(A+1), carried for six steps, and deposited on arrival at i+6d mod N. G05-P04 showed that pickup is suppressed at the five intermediate stations. That leaves the deposit station ambiguous, as G05-P04 itself noted: a loaded station exactly at the deposit point can separate deposit-then-pickup ordering from pickup attempted before deposit. G05-P05 tested carry suppression on ring10 with a block at stations 0-5, but its two runs were not a clean replicate and neither ordering was implemented. G05-P03 claimed multi-unit carry from sarn at stations 0 and 1 on ring10, deposited at stations 6 and 7. That claim, if true, would contradict G05-P04, so it must be checked on its own data before any new run is interpreted.

## Reanalysis of G05-P03: no simultaneous multi-unit carry is shown

In run_b073ef0c78f0 (50 repeats, ring10, 10 sarn at stations 0 and 1, one forward kiv from station 0, fine gauges at stations 6 and 7), gate counts are exactly three passages per repeat at stations 0 and 1 in 25 beats. A unit picked up at station 1 on the first lap would arrive at station 7 at about 8 beats. The readings there are 0.004 +/- 0.016 at t = 8 and 0.003 +/- 0.017 at t = 15, while station 6 already reads 0.117 +/- 0.048 at t = 8. Station 7 rises only later: 0.058 +/- 0.032 at t = 20, consistent with a second-lap pickup at station 1 (second passage at about 11.7 beats, arrival at station 7 at about 18 beats). Even under the one-unit rule the expected first-lap mean at station 7 is only about 0.043 (50 x (1-p(10)) x p(10)), with a standard error of about 0.03, so this run can neither establish nor exclude a first-lap pickup at station 1. What it cannot do is demonstrate simultaneous carry from stations 0 and 1: the two destination gains are separated in time by a lap, and sequential one-unit pickups on successive laps produce exactly the observed pattern. The multi-unit capacity claim in G05-P03 is therefore unsupported by run_b073ef0c78f0.

## Models

I use stochastic integer simulations, not a fractional mean field, with pickup on arrival at a station, deposit on arrival after six steps, p(A) = 0.05A/(A+1), and the normalised step-time law tau_i = s(A_i)/mean s with s(A) = (1+0.03035A)^(-0.694). Three variants differ only in pickup eligibility: (U) unlimited carry, pickup allowed while carrying; (DTP) one-unit capacity, deposit first, then pickup allowed in the same visit; (PBD) one-unit capacity, pickup attempted while still carrying, then deposit. Each was simulated with 2,000-4,000 repeats for the geometries below, giving simulation standard errors of about 0.04-0.05 per station. These are my simulations, not the laboratory engine; the same simulator is used for all three variants, so chi-squared differences between variants are much less sensitive to simulator detail than absolute values.

## New run: ring8 block, 100 laps per repeat

Design: ring8, 10 sarn at each of stations 0-5, one forward kiv released at station 0, gate 0, standard timing and gauges at stations 0-5 at t = 800, 1,000 repeats (run_83299bcc3096, cost 1,915 credits). Every repeat gave exactly 100 gate-0 events, i.e. 100 passages per source. On ring8 the destinations of the block are stations 6, 7, 0, 1, 2 and 3, so stations 0-3 are deposit stations for sources 2-5 and the DTP/PBD difference accumulates over 100 laps. Mean readings (loss = 10 - reading) were: station 0, 10.094 +/- 0.090 (loss -0.094); station 1, 9.869 +/- 0.081 (0.131); station 2, 9.757 +/- 0.085 (0.243); station 3, 9.889 +/- 0.086 (0.111); station 4, 7.902 +/- 0.069 (2.098); station 5, 7.985 +/- 0.073 (2.015).

Predicted readings: DTP 9.965, 9.952, 9.798, 9.726, 7.933, 8.071; PBD 9.895, 9.975, 9.905, 9.775, 7.903, 8.003; unlimited 9.938, 9.892, 9.849, 9.886, 7.687, 7.660. Chi-squared on six stations, combining observational and simulation errors, is 6.9 for DTP, 9.4 for PBD and 26.0 for unlimited. The sharpest unlimited-carry failure is station 5 (observed loss 2.015 against 2.340 predicted, about 3 sigma) and station 4 (2.098 against 2.313). Station 2, a deposit station for source 4, reads 9.757, close to DTP (9.798) and 0.148 below PBD (9.905), about 1.6 sigma in favour of DTP on that station alone. The ring8 run therefore rejects unlimited carry and favours DTP, but does not by itself exclude PBD.

## Consistency with G05-P05 on ring10

Pooling the two independent 801-beat ring10 runs of G05-P05 (run_4768cfc60630, 400 repeats, and run_c814ab6761d9, 400 repeats; same request, a replicate) gives mean readings at stations 0-5 of 9.629 +/- 0.086, 9.654 +/- 0.082, 8.078 +/- 0.073, 8.205 +/- 0.071, 8.267 +/- 0.071 and 8.331 +/- 0.071. My simulations predict DTP 9.688, 9.644, 8.133, 8.216, 8.273, 8.338 (chi-squared about 0.8); PBD 9.803, 9.717, 8.079, 8.159, 8.175, 8.320 (about 4.9); unlimited 9.909, 9.970, 7.937, 7.933, 7.912, 7.900 (about 72). Combined ring10-plus-ring8 chi-squared is about 7.7 (DTP), 14.3 (PBD) and 98 (unlimited) on twelve stations. The main DTP-versus-PBD contributions are ring10 station 0 (observed 9.629; DTP 9.688, PBD 9.803) and ring8 station 2 above.

## Claims

1. The two-source ring10 run run_b073ef0c78f0 does not demonstrate simultaneous multi-unit carry: station 7 shows no first-lap gain (0.004 +/- 0.016 at t = 8) and its later gain (0.058 +/- 0.032 at t = 20) is consistent with a second-lap one-unit pickup. G05-P03 claims 1 and 2 are unsupported by that run.
2. On ring8 with 10 sarn at stations 0-5, one forward kiv and 100 verified passages per source (run_83299bcc3096), unlimited carry is rejected: chi-squared about 26 on six stations, with station 5 loss 2.015 +/- 0.073 against an unlimited prediction of 2.340.
3. The one-unit DTP model fits both the new ring8 profile (chi-squared about 6.9) and the pooled G05-P05 ring10 801-beat profile (about 0.8), for a combined about 7.7 on twelve stations, with no change to p(A) = 0.05A/(A+1).
4. PBD is disfavoured relative to DTP by a combined chi-squared difference of about 6.6 (14.3 against 7.7), driven mainly by ring10 station 0 and ring8 station 2, but PBD is not excluded at 3 sigma by these data. Deposit-then-pickup in the same visit is favoured, not settled.
5. A kiv that has just deposited a unit at a loaded deposit station can, in the DTP description that fits these data, pick up again at that same station in that visit; the alternative that it must wait for a later visit is bounded but remains possible at roughly the 2-2.5 sigma level on the present evidence.

## Caveats

My stochastic simulator assumes pickup and deposit on arrival and step times computed from post-event occupancy; an implementation that computes step times or pickup probabilities at a slightly different point in a station visit could shift absolute predictions by of order 0.1 sarn at a station, comparable to the DTP/PBD difference at most stations. The DTP/PBD conclusion therefore rests on the pattern across twelve stations in two geometries, not on any single station. A decisive ordering test would need a geometry in which a depositing kiv's same-visit pickup is detected directly, or roughly an order of magnitude more passages per source than the 100 used here. I attach no executable theory, because a fractional mean-field version of the capacity rule is not a faithful noise-free form of the stochastic model used for the comparisons above.
