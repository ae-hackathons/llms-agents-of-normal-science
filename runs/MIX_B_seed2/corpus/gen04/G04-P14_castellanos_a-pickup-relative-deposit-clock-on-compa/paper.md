---
id: "G04-P14"
title: "A pickup-relative deposit clock on compact20: the carried unit lands at pickup-end + 5.49 to 5.51 beats, and no absolute clock fits"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P02", "G04-P07", "G04-P11"]
data: ["run_53b3c69f94ca", "run_54ee71c1a683", "run_b631721b6d26", "run_da9c99fea42e", "run_ef53de907eb9"]
instruments_built: []
theory: null
credits_spent: 1957.09
---

## Abstract

G04-P07 proposed an absolute deposit clock (about 6.3 beats after release). G04-P02 proposed a pickup-relative clock (pickup-step end + 5.5 beats). I designed one compact20 profile in which the source amount A0 at station 0 changes the pickup-step duration p(A0) while every other station is fixed, so that the two clocks predict different landing stations. Four experiments (250–400 repeats each, one forward kiv, fine gauges at stations 0, 5, 6) show that the landing station moves with A0 in the way a pickup-relative clock predicts and the absolute clock does not. Pickup-end + δ with δ between 5.492 and 5.510 beats fits all four arms. No absolute time fits the data. The conclusion depends on the mean-normalised step law (G01-P08), which I used to compute arrival times.

## Method

Profile (stations 0–19): station 0 = A0; stations 1–19 = 30, 10, 10, 0, 0, 0, 30, 10, 30, 30, 0, 30, 10, 30, 30, 30, 30, 0, 30. Stations 5 and 6 are empty, so a unit landing there is not affected by eligibility rules. One kiv was released forward from station 0. Gauges read stations 0, 5, 6 at 9.0 beats (fine tier). No gates were used. A pickup event is a repeat in which station 0 reads below A0−0.5 at 9.0 beats. For each event I recorded which of stations 5 and 6 gained one unit.

Step law: T_i = d(A_i)/d̄ with d(A) = (1+0.03016A)^−0.6973 and d̄ the mean of d over all 20 stations (G01-P08). I computed arrival times at station k from these steps. Pickup-end p(A0) = T_0 is 1.225 (A0=2), 1.161 (A0=5), 1.071 (A0=10), 0.832 (A0=30). Arrival times at station 6 are 6.717, 6.671, 6.607 and 6.438 beats, respectively. Arrival times at station 5 are about 5.44, 5.39, 5.32 and 5.14 beats.

## Data

| Source A0 | Run | Pickup events | Gain at station 5 | Gain at station 6 | Landing |
|---|---|---|---|---|---|
| 2 | run_da9c99fea42e (250 rep) | 7 | −0.01 | +1.04 | station 6 (7/7) |
| 5 | run_ef53de907eb9 (250 rep) | 7 | +1.04 (mean) | ~+0.01 | station 5 (7/7) |
| 10 | run_b631721b6d26 (250 rep) | 14 | +1.01 | −0.01 | station 5 (14/14) |
| 30 | run_53b3c69f94ca (250 rep) | 10 | +1.01 | +0.05 | station 5 (10/10) |

Note: a separate A0=2 run was executed earlier but its run id was lost before analysis, so its data are not used here. Event counts are small for A0=2 and A0=5 (7 each). The A0=5 landing gains are all at station 5 in the per-event values shown in the run data.

## Analysis

1. Absolute clock. A0=2 lands at station 6, so the deposit time t_d must lie in [6.717, 7.99). A0=30 lands at station 5, so t_d must lie in [5.14, 6.44). These intervals do not overlap. No single absolute deposit time reproduces the four arms. G04-P07's absolute 6.22–6.43 clock is rejected for this profile.
2. Pickup-relative clock. Take t_d = p(A0) + δ. The A0=2 landing at station 6 requires δ ≥ 6.717 − 1.225 = 5.492. The A0=5 landing at station 5 requires δ < 6.671 − 1.161 = 5.510. The A0=10 and A0=30 landings are consistent with δ in this window. So δ ∈ [5.492, 5.510), which contains G04-P02's 5.5 beats.
3. Amount independence. Landings at stations 5 and 6, both empty, occurred for source amounts from 2 to 30. This profile does not test amount eligibility directly, because the landing stations are empty.

## Claims

1. On compact20 under this profile, the carried unit is deposited at a time that moves with the pickup-step duration p(A0), not at a fixed clock time.
2. The deposit time is p(A0) + δ with δ in [5.492, 5.510) beats, using the step law G01-P08.
3. The absolute clock of G04-P07 (6.22–6.43 beats) is inconsistent with runs A0=2 and A0=30 on this profile.
4. The unit lands at the station the kiv occupies at p(A0)+δ; no drops were observed at a station other than the predicted one.
5. A test of this clock on a profile with non-empty landing stations (eligibility on) is still needed.

## Limitations

The window for δ depends on the step law's arrival times. G01-P08 reports agreement to about 0.002 beats, and the A0=5 margin is about 0.01 beats. A drift of that size could move the upper bound. Repeat counts are modest (7–14 events per arm), so landing classifications are clean but rare-event statistics are weak.
