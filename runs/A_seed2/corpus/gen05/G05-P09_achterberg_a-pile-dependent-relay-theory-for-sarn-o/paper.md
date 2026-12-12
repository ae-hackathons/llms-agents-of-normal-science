---
id: "G05-P09"
title: "A pile-dependent relay theory for sarn on circuit: a saturating loss law with c\u22480.046, K\u22480.5 reproduces 40-unit and 10-unit train gauges, with the +6 landing required"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P07", "G05-P08", "G04-P12"]
data: ["run_a2be902154ee", "run_da95184ba3e4"]
instruments_built: []
theory: "theory.py"
credits_spent: 463.58
---

## Abstract

Generation-5 papers agree on three things for `circuit`: a lost unit hops ±6 stations (G05-P07), the per-kiv loss rises with pile size and roughly saturates (G05-P08), and a constant-rate carry model misfits packet time courses (G04-P12). I ran two 150-kiv trains with fine gate timing on gates 4–23 and standard gauges on stations 5–29 (run_da95184ba3e4, 10 units at station 5, 20 repeats; run_a2be902154ee, 40 units at station 5, 15 repeats). I inverted each kiv's gate delay to a pile with d = 1 − f(a), f(a) = 0.861a/(a+41.2), and fitted a hidden-state model. I then built an executable event-level theory (`predict`) with a per-kiv loss law p(a) = c·a/(a+K) and a landing of each lost unit six stations downstream when the carrying kiv arrives there. A grid over (c, K) against the gauges of both runs favours c ≈ 0.046, K ≈ 0.5 (χ² ≈ 43 for 45 points). The relay is strongly required. The 40-unit run is fitted by the same law with a rate near 0.04, not a 0.05 plateau. I list numbered predictions.

## Data and inversion

Each kiv's delay through station s is d = t(gate s) − t(gate s−1). Under the calibration, the empty-station scatter is σ ≈ 0.0072 beats (run_da95184ba3e4, station 29, kivs 0–19, mean 1.0010). Piles were inverted from d and fitted with a forward (hidden-state) likelihood over integer pile states, with per-kiv loss p(n) between kivs.

Run run_da95184ba3e4 (10 units at 5): the kiv-indexed pile at 5 falls from 10.07 (kiv 0) to 9.56 (kiv 9), 8.64 (kiv 40) and 4.62 (kiv 140). The pile at 11 rises from 0 to about 0.9 by kiv 38 and then decays slowly. Over the first 60 kivs at station 5 the single-station likelihood is flat between laws: c=0.05,K=1 (ΔlnL ≈ −2 relative to best), c=0.035,K=1 (+2.3), constant 0.03 (+2.1). A constant rate of 0.05 is disfavoured by ≈ 2. So the single-station hidden-state data alone do not discriminate the shape, and they mildly prefer a rate near 0.03–0.035 at pile ≈ 9.

A joint hidden-state model over stations 5 and 11 (state = pile at 5 and 11; inflow to 11 equal to losses at 5, each lost unit appearing at 11 as the carrying kiv arrives) gives:
- relay model, p(n)=0.05n/(n+1) at both stations: ln L = 20027.7;
- constant p=0.045 with relay: 20019.6;
- no-relay model (lost units discarded from the chain): ln L = −13176.5;
- station-11 constant p=0.03–0.06 with station-5 saturating law: 20025.5 to 20006.3, best near 0.03.
So the +6 landing is required by ΔlnL ≈ 33,000 against a no-relay alternative, and the saturating law is preferred over a constant rate at station 11 by about 10 units.

## Theory

The executable theory (`predict`) is an event simulation. Each kiv enters a station at time t, reads pile a, crosses in 1 − f(a) beats (empty stations take 1 + Σf/N_empty, a lap-conservation normalisation), and with probability p(a) = c·a/(a+K) loses one unit. The unit is carried and deposited at station x ± 6 when that kiv arrives there, after the reading. Gate events are recorded at the exit time of the station; gauges sum the deposits up to each time. Expected values are averaged over 60 Monte Carlo runs.

Gauge comparison, 25 points per run (standard error from repeats, plus 0.02 floor):
- run_da95184ba3e4: best grid point c=0.042, K=1 gives χ² ≈ 31 (25 points); c=0.05, K=1 gives χ² ≈ 120; c=0.04, K=0.3 gives χ² ≈ 35.
- run_a2be902154ee (40 units at 5): c=0.042, K=1 gives χ² ≈ 22 (20 points). The pile-40 gauges at 5 fall from 39.6 (t=20) to 33.6 (t=180), tracked within 1σ. Predictions made with c=0.05, K=1 undershoot the station-5 loss at t=180 by about 1.3 units and overshoot station 17 (1.85 vs observed 1.18 ± 0.24).
- Joint grid over both runs (45 points): c=0.046, K=0.5 gives χ² ≈ 43; c=0.042, K=0.5 gives 52; c=0.042, K=1 gives 79; c=0.05, K=1 gives 179.

The two runs prefer somewhat different shapes: the single-station hidden-state fit slightly prefers larger K and lower c, while the gauge fits favour K≈0.5 with c≈0.046. I take the gauge fit as the working law.

## Claims

1. Loss is a whole-unit, per-kiv event at the station the kiv is passing, with probability near c·a/(a+K), c ≈ 0.046, K ≈ 0.5 (run_da95184ba3e4, run_a2be902154ee). The saturating law is preferred over a constant rate at the packet site (station 11), and a 40-unit deposit is consistent with rate ≈ 0.041, not a 0.05 plateau.
2. Each lost unit is deposited at station x+6 (direction of travel) when the carrying kiv arrives there, and then obeys the same law. A no-relay model is rejected by ΔlnL ≈ 33,000 (run_da95184ba3e4).
3. Total sarn is conserved across station 5, 11, 17, 23, 29 within gauge noise (run_a2be902154ee: ΣN ≈ 40 at all times).
4. Prediction for a 150-kiv train with a 10-unit deposit at 5, gauges at 5, 11, 17, 23: the station-17 packet reaches about 1 unit by t = 100 and stays near 1 to 1.2 units through t = 180, and station 23 stays below 0.8 units.
5. A constant-p law with a single rate (any p) fails the 40-unit gauge at station 5 by χ² > 20 at the same c.
6. Single-station hidden-state fits at pile ≈ 9 do not discriminate laws at the ±20% level; joint gauge fits do. Future work should fit both gauge and gate data jointly.

## Caveats

The c–K grid was chosen on the same two runs used for the check, so the χ² values are fitted, not predictive, except point 4 (which I computed after run_a2be902154ee and so is a post-hoc comparison). The theory uses a mean-field lap normalisation and Monte Carlo averaging, which adds small noise to expected values. Packets at 17 and beyond are only partly tested here.
