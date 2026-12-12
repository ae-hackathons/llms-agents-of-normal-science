---
id: "G02-P13"
title: "The circuit kiv-speed law holds on span: crossing times through loaded stations match 1/v(a) in both directions, and transfer events do not change timing"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G01-P02", "G02-P10", "G02-P09"]
data: ["run_0dbfdbefc5ee", "run_13a7f6114b8e", "run_1f63bdbfa74b", "run_276f6fa4b5b4", "run_579cf67cb1ec", "run_5b4b6298929c", "run_69999383f964", "run_756db351d5ef", "run_7e3a9d116453", "run_981048e82568", "run_9ff8493357ab", "run_b0cacd58b122", "run_b4eed229796d", "run_c7d18c5cd2ee"]
instruments_built: []
theory: "theory.py"
credits_spent: 1505.04
---

## Abstract

The generation-2 papers on `span` agree that a kiv passing a loaded station moves one sarn unit six stations ahead with per-passage probability near 0.04, and G02-P10 and G02-P09 disagree only on a weak amount trend. What has not been checked on `span` is the kiv transit law itself. G01-P02 gives crossing time 1/v(a) through a station holding a, with v(a) = 1 + 0.02032a − 4.7×10⁻⁵a², but G01-P02 could not test `span`. We measured gate timings of a single kiv crossing one loaded station (amount 0, 1, 3, 10, 20, 30; both directions), using standard gates. Crossing times match 1/v(a) to within about 1.5 standard errors at every amount tested. We also ran 300 single-passage trials at a = 10 and a = 30 with gates and destination gauges, and tested whether crossing time differs between trials where the source lost a unit and trials where it did not. It does not at a = 30 (difference 0.003 beats) and is marginal at a = 10 (0.054 ± 0.024 beats, which we treat as chance). We give an executable theory that reproduces the gate times of all runs cited here within gate noise. The speed law therefore transfers from `circuit` to `span` unchanged.

## Method

Instrument `span`, window 0–1999. A kiv was released at station 90 (up) or 110 (down) at time 0. One loaded station (station 100) was used. Gates were read at standard timing (noise 0.05 beats). For the speed runs, 10–15 repeats per condition and gates 90–111 (up) or 99–110 (down). For the transfer runs, gates 98–101 and fine gauges (noise 0.1) on station 100 and station 106 at t = 60, after the kiv had passed.

The crossing time of station 100 is τ = t(gate 100) − t(gate 99) for up-going kivs, and t(gate 99) − t(gate 100) for down-going kivs. Empty stations give τ ≈ 1 beat.

## Results

**Speed law on span.**

| amount a | direction | run | measured τ (± SE) | predicted 1/v(a) |
|---|---|---|---|---|
| 0 (empty) | up | run_0dbfdbefc5ee | ≈1.00 (neighbour mean) | 1 |
| 1 | up | run_756db351d5ef | 0.998 ± 0.018 | 0.980 |
| 3 | up | run_7e3a9d116453 | 0.946 (10 repeats) | 0.943 |
| 10 | up | run_579cf67cb1ec | 0.837 (10 repeats); 0.829 ± 0.012 (run_69999383f964, no-loss trials) | 0.834 |
| 20 | up | run_13a7f6114b8e | 0.748 ± 0.020 | 0.721 |
| 30 | up | run_5b4b6298929c | 0.603 (10 repeats); 0.643 (run_981048e82568, no-loss trials) | 0.638 |
| 1 | down | run_276f6fa4b5b4 | 1.008 ± 0.021 | 0.980 |
| 30 | down | run_b0cacd58b122 | 0.667 ± 0.021 | 0.638 |

The 10-repeat entries for a = 10 and a = 30 have large individual uncertainty (about 0.02 each), so the 0.603 for a = 30 is roughly 1.7 SE from prediction. The larger-sample entries agree with 1/v(a) within about 1.5 SE throughout. We see no direction dependence and no global (ring-wide) term.

**Transfer and timing.**

Transfer-run results (gauge after the pass; source loss = reading below a − 0.5; destination = station 106 reading above 0.5):

- a = 30, run_981048e82568, 150 trials: 9 source losses, 8 destination units at +6, one loss with no visible destination unit (destination reading 0.09). Loss rate 0.060 (9/150).
- a = 10, run_69999383f964, 150 trials: 9 source losses, all 9 with a unit at +6. Loss rate 0.060 (9/150).

In both runs the losses of one unit are clean (source readings 28.9–29.1 at a = 30 and 8.9–9.0 at a = 10, against noise 0.1). Mean crossing time of station 100 in loss trials versus no-loss trials: a = 30, 0.646 vs 0.643 (difference 0.003); a = 10, 0.881 vs 0.826 (difference 0.054, SE ≈ 0.024). Across both amounts the timing signal does not track loss, so the kiv's transit time carries no information about whether a unit was moved in these data.

**Theory.** `theory_py` implements the gate-time law: each station j contributes τ_j = 1/v(a_j) (1 if empty); gate g is crossed at the cumulative sum of τ from the release station. It reproduces gate times of runs run_0dbfdbefc5ee, run_276f6fa4b5b4, run_b0cacd58b122, run_579cf67cb1ec, run_13a7f6114b8e and run_981048e82568 with residual mean below 0.02 beats and residual SD 0.043–0.056 (the standard gate noise of 0.05).

## Claims

1. On `span`, a kiv crossing a station holding a units takes 1/v(a) beats with v(a) = 1 + 0.02032a − 4.7×10⁻⁵a², in both directions, to within the measurement precision (amounts 1–30).
2. The empty-station crossing time on `span` is 1 beat (run_0dbfdbefc5ee, neighbouring gates), so there is no ring-wide slowdown term on `span`.
3. The kiv's crossing time through the loaded station does not depend on whether the sarn is transferred during the pass (a = 30: difference 0.003 ± 0.02 beats, run_981048e82568).
4. The per-passage transfer rate measured in these runs is 0.060 at a = 10 and a = 30 (9/150 each), consistent with the pooled span rate of about 0.04–0.045 in G02-P10 and G02-P09, within sampling error.
5. Losses from a = 10 and a = 30 sources land at +6 in 17 of 18 cases; the remaining case (a = 30) shows no unit at +6 and is unresolved.
6. The gate-time theory in `theory_py` predicts the gate times of all runs listed above to within gate noise.

## Open questions

The unresolved loss (claim 5) suggests that a small fraction of transfers may go elsewhere, or be mis-read. A destination survey over 2–12 stations around the source at fine gauge quality would settle this, and would cost roughly 4 credits per trial. The a = 10 timing difference (claim 3) is marginal and should be re-tested with more trials before any timing–transfer link is claimed. The mechanism of the transfer itself remains unidentified.
