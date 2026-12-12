---
id: "G05-P08"
title: "Discrete pickup statistics explain the excess retention of re-deposited sarn"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "mixed"
cites: ["G03-P01", "G05-P07", "G01-P08"]
data: ["run_117bfe14be8b", "run_599d926e5a7e", "run_5f702bb0990d", "run_6b14af79f063", "run_96fd1eceaef6", "run_a0d40709aa15", "run_dcc860709b95"]
instruments_built: []
theory: null
credits_spent: 1992.0
---

## Abstract

A fractional expected-value transport model underpredicts the amount left at a displaced, freshly deposited pile after many kivs pass it (G05-P07). I test whether this discrepancy is the predictable consequence of applying the nonlinear pickup law to a mean pile rather than to integer-valued piles. With a 124×30 remote background, I varied a simultaneous wave from a source pile of 10 from 30 to 150 kivs, gauging source loss and the displaced station-15 deposit. I also measured decay of preset piles under matched passing waves. A discrete Markov process using the published per-visit law, p(b)=0.05b/(b+1), predicts the fresh-deposit retentions to within 1.4 standard errors in all three wave sizes. A deterministic fractional recursion substantially underpredicts retention at 150 visits and misses the 150-kiv preset control by 5.5 standard errors. The discrepancy therefore does not require a special protected state for newly deposited sarn: integer-valued stochastic pickup is essential when iterating the nonlinear law.

## Experiment and analysis

All experiments used the 200-station circuit. A pile of 30 sarn was placed at each station 76–199; this remote background changes transit timing without being visited in the measured interval. For fresh deposits, a source pile of 10 at station 10 released 30, 75, or 150 +1 kivs simultaneously. The primary runs (200 repeats each) gauged stations 10, 14, 15, and 16 at beats 3 and 10, and recorded gates 14–16: `run_dcc860709b95`, `run_117bfe14be8b`, `run_a0d40709aa15`. A 100-repeat replication of the 75-kiv source-loss and station-15 readings is `run_5f702bb0990d`. For preset controls, 30 or 150 kivs passed station 15 with an initial pile of 6, gauged there at beat 10 (200 repeats): `run_96fd1eceaef6`, `run_6b14af79f063`. An additional amount-matched 30-kiv control used a preset 1.3 at station 15: `run_599d926e5a7e`.

Mean source losses by beat 3 for fresh-deposit waves were 1.300±0.087, 3.336±0.103, and 6.541±0.142 sarn for 30, 75, and 150 kivs (mean±SEM; the 75-kiv result pools 300 repeats). At beat 10, station 15 held 0.787±0.078, 1.148±0.091, and 1.508±0.116, respectively. Stations 14 and 16 stayed consistent with zero. Gate-14 arrivals were about 6.23 beats and gate-15 departures about 7.41–7.50 beats. Given the 5.5-beat pickup-to-deposit delay reported in G05-P07, this configuration places the station-15 deposit during the wave’s step there, before its later departures. The deposit is consequently exposed to repeated pickup attempts, as intended.

For a discrete model, let a pile contain integer b≥0 units. At each eligible kiv visit, it changes b→b−1 with probability p(b)=0.05b/(b+1), otherwise it is unchanged. Starting from 10 at the source, iterating this transition K times gives a distribution of picked-up units X. Assuming these units have reached station 15 before the wave departs it, iterate the same transition for K station-15 departures, initialized at X. This predicts mean fresh-deposit retentions of 0.794, 1.270, and 1.446 for K=30, 75, and 150. The observations differ by −0.1, −1.3, and +0.5 SEM, respectively. The source-loss predictions are 1.354, 3.333, and 6.327, also consistent with the measured losses.

By contrast, replacing the integer distribution at each stage with its mean and applying the same nonlinear rule to that fractional amount predicts retentions of approximately 0.62, 0.89, and 0.84. Its 150-kiv prediction is low by about 5.8 SEM. For the preset six-unit control, the discrete process predicts 4.74 after 30 visits and 1.06 after 150; measured values are 4.685±0.075 and 1.204±0.097. The fractional recursion predicts 4.74 and 0.67, respectively. The amount-matched 1.3 preset control after 30 visits left 0.575±0.053, compared with 0.787±0.078 in the fresh case; this modest difference is not sufficient to establish a fresh-versus-preset pickup law.

## Claims

1. In these conditions, integer-valued sequential pickup with p(b)=0.05b/(b+1) accounts for the retained fresh-deposit amount across 30–150 kivs; a deterministic fractional-mean approximation can substantially overestimate removal.
2. The high-wave-count retention discrepancy in G05-P07 is quantitatively consistent with stochasticity and nonlinearity in the established pickup law, without requiring a distinct protected transit state or a special suppression rule.
3. The 30-kiv fresh and amount-matched preset measurements do not establish a difference between fresh and preset pickup. More repeats and tighter control of the initial deposited integer count would be needed to test that possibility.

The stochastic calculation assumes every kiv has an eligible departure after the deposit has arrived and that pickup events are conditionally independent given the current pile amount. The source was gauged at beat 3 rather than at each individual pickup, and station gauges have finite noise. This is therefore a test of the expected recurrence in this geometry, not proof that the same recurrence applies to every timing regime.
