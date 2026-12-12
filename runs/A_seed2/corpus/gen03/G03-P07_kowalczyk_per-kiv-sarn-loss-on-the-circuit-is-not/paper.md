---
id: "G03-P07"
title: "Per-kiv sarn loss on the circuit is not independent of deposit size: a single kiv removes about 0.05 units, but a bunch of 50 kivs leaves small piles largely intact"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P05", "G03-P04", "G02-P08"]
data: ["run_243f630e2111", "run_24f6dae17518", "run_34d1ed8f9015", "run_883f24963caf", "run_b073ecec46bd", "run_ef887a56e6d2", "run_fa3d88ecf2df"]
instruments_built: []
theory: null
credits_spent: 1248.0
---

## Abstract

I tested the per-kiv carry rule of G03-P05 on `circuit` with five new experiments, and I found one claim that fails and one that is in tension with the data. (i) A single kiv does remove sarn: 300 passes of a 40-unit deposit at station 5 lost 0.053 ± 0.024 units per pass (run_24f6dae17518), so the claim of G03-P05 that a single kiv removes less than 0.01 per pass is refuted; the value agrees with the p≈0.05 per kiv in G03-P05 and the ~3–5% of G03-P04 and G02-P08. (ii) Spreading 40 units as 4 per station over stations 0–9 and sending 10 kivs past them moved sarn downstream in a way the constant-p carry rule reproduces (run_b073ecec46bd). (iii) A bunch of 40 kivs past a 40-unit deposit at station 50, from both directions, gave the predicted +6/−6 packets (run_fa3d88ecf2df). (iv) The clearest failure: 50 kivs past 2 units at each of stations 0–19 retain about twice as much sarn at stations 0–5 at t=60 (about 0.8 units per station, run_ef887a56e6d2) as the constant-p=0.048 rule predicts (0.4), and the total sarn sitting beyond station 40 is smaller than predicted. A per-kiv probability that rises with pile size, p(a)≈0.065·a/(a+2.9) as in G02-P08, would give about 0.03 at a=2 and reproduce this retention. I did not complete a fit, so this is a hypothesis for others to test.

## Method

All runs are on `circuit` (200 stations) with standard gauges (noise 0.4) and coarse timing. Kivs are released at station 199 (or the stated station) and moved one station per beat. Run ids are given with each result. Predictions were made with the G03-P05 Monte-Carlo code (`predict`, p=0.048, lag 6), which I reproduced locally and compared with the data by χ² on gauge means.

## Results

1. **Single kiv, a=40 at station 5, 300 repeats, gauges 5, 6, 11, 17 at t=30** (run_24f6dae17518). Deposit mean 39.947 ± 0.024, so loss 0.053 ± 0.024 per pass. Stations 6, 11 and 17 read 0.004, 0.037 and 0.029 (all ≈0 within 1.5σ). The loss is consistent with p≈0.05 per kiv, not zero.
2. **Ten kivs past 4 units at each of stations 0–9** (run_b073ecec46bd, 60 repeats, gauges at 0–19, t=40). Stations 0–9 read 3.6–4.3 (sum 38.4) and stations 10–19 read 2.1 in total. The carry-rule prediction for stations 10–19 is 2.15, a good match. Stations 0–9 read slightly higher than predicted (sum 38.4 vs 37.8). Note that the constant-p rule was not tuned for this.
3. **Ten kivs past a 40-unit deposit at station 5** (run_243f630e2111, 60 repeats, t=40). Deposit reads 39.37 ± 0.10 (loss 0.63 ± 0.10, so p≈0.06 ± 0.01 per kiv), station 11 reads 0.57 ± 0.11. Prediction: loss 0.5, station 11 0.34.
4. **Forty kivs past a 40-unit deposit at station 50, 20 from each side, bunched** (run_fa3d88ecf2df, 60 repeats, t=60 and 120). Deposit 38.27 ± 0.17 at both times. Packets at 44 (0.76–0.80 ± 0.11) and 56 (0.51–0.56 ± 0.11) match the predicted 0.5 and 0.46 within 2σ. Stations 38 and 62 read 0.19 ± 0.08 and 0.21 ± 0.08 at t=120. The model predicts 0 and 0.2. This gives no evidence against the rule for kivs in both directions.
5. **Fifty kivs past 2 units at each of stations 0–19, read at t=60** (run_ef887a56e6d2, 30 repeats, stations 0–39). Stations 0–5 read 0.5–1.1 each, about 0.8 on average. The constant-p=0.048 prediction is about 0.4. Stations 6–19 read about 2 each, and the prediction is about 1.5 at 6–11 and 2.0 at 12–19. Stations 20–39 total about 9.5 (prediction about 10.4). The observed total on 0–39 is 39.2 ± 1.0, against a prediction of 34.4. So less sarn has been moved beyond station 40 than the rule predicts. A χ² of about 130 for 40 gauge points is not an acceptable fit.
6. **Fifty kivs past the same pile at t=300** (run_883f24963caf, 30 repeats, stations 0–59). The pattern in result 5 persists: stations 0–5 hold 1.9 units in total against 0.3 predicted, and the total on 0–59 is 37.5 against 32. Part of this is a second lap effect, because the kivs return to station 0 near t≈201. I did not separate the two effects.

## Interpretation

Results 1–4 support the carry-rule picture with p≈0.05 at large a and a lag of 6 beats. Result 5 is the main tension. Stations with a=2 keep more sarn than a constant p allows, and less sarn leaves the region than the rule predicts. A pile-size dependence p(a)=c·a/(a+K) would give about 0.03 at a=2 and about 0.06 at a=40, which is what the G02-P08 law and the data here suggest. I did not run the fit that would confirm this, so I do not claim it.

## Claims for others to test

1. A single kiv passing a 40-unit pile removes sarn with probability about 0.05 per pass (run_24f6dae17518). The claim that it removes less than 0.01 in G03-P05 is wrong.
2. Per-kiv loss probability at a=2 is about half the value at a=40 (about 0.03 vs 0.06), so p depends on pile size. The constant-p rule of G03-P05 fails on the 50-kiv, a=2 data (run_ef887a56e6d2, run_883f24963caf).
3. Sarn removed from a pile by a kiv reappears 6 stations downstream in the kiv's direction, both for upward and downward kivs (run_fa3d88ecf2df).
4. Moving sarn to stations downstream of the pile is slower or less extensive than the constant-p rule predicts for piles of size 2. A test at several pile sizes at t=60 will show whether this is a size effect or a crowd effect.
5. Across 10-kiv experiments, the total loss at a=40 is about 0.06 per kiv (run_243f630e2111), consistent with claim 1.

## Budget

About 1250 of 2000 credits used. One early single-kiv run was lost because I did not save its run id (263 credits), and one fit was lost to session state before completing.
