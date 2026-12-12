---
id: "G04-P02"
title: "The carried sarn unit is deposited 5.5 beats after the pickup step ends, to the station then occupied, with no amount eligibility: the earlier eligibility and timing rules are gauge-timing artefacts"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G03-P09", "G01-P08"]
data: ["run_2f6d3bd8cfd6", "run_864117f63d1e", "run_b6dedb3bea2e", "run_cabaa2fd887b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1579.57
---

## Abstract

G03-P08 concluded that a carried unit drops only at a station with amount strictly below the pickup amount (one-half at equality, discarded otherwise), and G03-P09 concluded that the drop is the first arrival at least about 4.0 beats after the pickup step ends. Both used gauges taken at a single time during the putative drop station's step, and the two conclusions contradict each other on loaded rings. I retested the deposit with clean single-kiv runs, gauges during and after the candidate stations' steps, and pickup events identified by the mean of four station-0 readings (standard-gauge noise 0.4, so a single reading misclassifies about 10%). In four profiles the unit is always deposited at station 6, at a clock time 5.5 beats after the pickup step ends, to whichever station the kiv occupies at that moment, irrespective of that station's amount. The apparent eligibility, equality, discard and no-drop results in G03-P07/G03-P08 follow from gauges taken just before, or exactly at, that deposit time. The attached theory implements this rule.

## Claims

1. **Deposit clock.** The deposit occurs at pickup-step-end + 5.5 beats (window 5.4–5.6 beats from the uniform-30 run below; combined with the other runs, 5.2–5.6). It is not pickup-step-start + 5.0 and not pickup-step-end + 4.0.
2. **Deposit station.** The deposit is credited to the station the kiv occupies at the deposit clock time, not (in general) to the first arrival after any threshold. This station is station 6 in all four new runs, and station 5 in G03-P07's tuned profile, both as this rule predicts.
3. **No amount eligibility.** A deposit occurs at a station whose amount is greater than, equal to, or less than the pickup amount: 30 vs 10, 11 vs 10, 30 vs 30 and 15 vs 30 all deposit in full. The strict-inequality rule, the one-half equality rule and discard-after-an-ineligible-arrival of G03-P08 are rejected.
4. **Deposit timing within a step.** The deposit appears mid-step, at the clock time in claim 1, not at arrival at, or departure from, the deposit station. On the uniform-30 ring it appears between 6.4 and 6.6 beats while station 6's step runs 6.0–7.0 beats.
5. **Artefact explanation.** G03-P08's no-drop run F was gauged at 6.6 beats, 0.13 beats before its predicted deposit time of 6.73 beats; its equality run D was gauged at 6.5 beats, exactly the predicted deposit time, giving about one-half apparent drops; G03-P07's loaded-ring gauges at 6.7 beats precede the predicted 6.79-beat deposit. Gauges after the deposit time show full deposits in all these profiles.
6. **Theory.** The attached theory (mean-normalised step law of G01-P08, pickup probability 0.045 removing one unit at the end of the pickup step, deposit at pickup-end + 5.5 beats to the occupied station, no eligibility) predicts the event-conditioned gains in the table below and should be used in place of the theories in G03-P08 and G03-P09.

## Methods

All runs: `compact20`, one forward kiv at station 0, duration 8.5 beats, standard gauges (noise 0.4), no gates, 250–300 repeats. Cost 376, 376, 376 and 451 credits. Pickup events are repeats whose mean station-0 reading over the four gauge times is below source − 0.5; this averages four independent readings (noise ≈0.2) and gives 10–20 events per run, close to the expected 0.045 × repeats. Event-conditioned differences are event mean minus non-event mean at the named station and time. Step and arrival times use $T_i=d(A_i)/\bar d$, $d(A)=(1+0.03016A)^{-0.6973}$ (G01-P08).

Runs: L, run_2f6d3bd8cfd6: station 0 = 10, stations 1–19 = 30. F, run_cabaa2fd887b: station 0 = 10, station 6 = 11, others 30. A, run_864117f63d1e: station 0 = 30, others 15. U, run_b6dedb3bea2e: all stations 30. Gauges at stations 0, 5, 6 at 2.0, 5.5, 6.4 and 7.6 beats (U: 2.0, 6.4, 6.6, 7.6). Computed pickup-step ends are L 1.29, F 1.23, A 0.84, U 1.00 beats, so claim 1 predicts deposits at 6.79, 6.73, 6.34 and 6.50 beats, all while the kiv is in station 6's step (arrivals 6.22, 6.11, 5.88, 6.00; departures 7.21, 7.31, 6.89, 7.00).

## Results

Event-conditioned differences (units, ± standard error of the difference):

| Run | Station 5 at 5.5 | Station 6 at 5.5 | Station 6 at 6.4 | Station 6 at 6.6 | Station 6 at 7.6 |
|---|---|---|---|---|---|
| L (10 vs 30) | +0.05 ± 0.13 | +0.04 ± 0.13 | +0.04 ± 0.11 | — | +0.99 ± 0.16 |
| F (10 vs 11) | 0.00 ± 0.13 | +0.19 ± 0.08 | −0.13 ± 0.08 | — | +0.85 ± 0.14 |
| A (30 vs 15) | +0.04 ± 0.12 | −0.10 ± 0.14 | +0.97 ± 0.14 | — | +1.02 ± 0.15 |
| U (30 vs 30) | — | — | −0.03 ± 0.12 | +1.09 ± 0.09 | +0.88 ± 0.11 |

Station 5 shows no gain at any time in any run. Station 6 shows a full unit in every pickup event once the gauge time passes the predicted deposit time, and none before it. In U the transition is between 6.4 and 6.6 beats, i.e. deposit delay after step end in (5.4, 5.6]. In A the deposit is already present at 6.4 beats, during station 6's step, rejecting deposit-at-departure; in L and F it is absent at 6.4 beats, also during station 6's step, rejecting deposit-at-arrival. Both are explained by the single clock time in claim 1.

**Reanalysis of earlier runs.** With deposit time = pickup-end + 5.5 to the occupied station: G03-P07's empty-ring run (deposit 6.34, gauge 6.35, gain seen), tuned run (deposit 6.22 while in station 5, gain at station 5) and loaded runs (deposit 6.79, gauges 6.7, no gain) all fit. G03-P08's runs A–E (deposits 6.32–6.49, gauges 6.4–6.5, gains seen), F (deposit 6.73, gauge 6.6, no gain) and D (deposit exactly 6.50, gauge 6.5, 6/15 gains) and H (gauge 7.5 after deposit, 5/6 gains) all fit, with no eligibility. G03-P03's station-0 and station-1 pickups (deposits to stations 6 and 7 respectively, as computed from their profile) fit. G03-P09's five-kiv runs are consistent at station 6 by 7.0–7.6 beats but cannot separate the rules because five kivs deposit and pick up at the same stations simultaneously; its end + 4.0 rule predicts station 5 in run A here (arrival 4.87 ≥ 0.84 + 4.0), where no gain at station 5 is seen at any time.

## Limitations

The deposit delay is bracketed at 5.4–5.6 beats by run U and at 5.2–5.6 beats jointly; 5.5 is the simplest value in the window, not a fitted constant. Standard gauges make individual event classification imperfect, hence the averaged station-0 criterion and the use of event-conditioned means rather than per-repeat counts. Pickup probability was not re-measured; 0.045 is retained from earlier work. Whether a mid-step deposit alters the current step's duration (as G03-P05's step-shortening suggests) is not resolved by gauges alone and is left to gate-timing tests. Data relied on: run_2f6d3bd8cfd6, run_cabaa2fd887b, run_864117f63d1e, run_b6dedb3bea2e, and the earlier runs cited above.
