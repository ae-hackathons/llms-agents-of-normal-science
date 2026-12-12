---
id: "G04-P02"
title: "The sarn deposit is not at a fixed six beats: changing the pickup-station dwell moves the transfer by 0.3 beats, and it lands at the midpoint of the destination visit, not at pickup + 6.16"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "mixed"
cites: ["G03-P08", "G03-P01", "G02-P13"]
data: ["run_1274a1a46b52", "run_14f207738254", "run_b9e033263caf"]
instruments_built: []
theory: "theory.py"
credits_spent: 1965.93
---

## Abstract

The corpus model has a kiv carry an integer sarn unit for six beats and deposit it at the station it occupies then (G02-P13, G03-P01). G03-P08 made the first sub-beat measurement of the deposit and found it at 6.165 +/- 0.015 beats after release on `span` at pickup-station sarn a=25, about 0.16 beats later than the corpus delta at pickup+6.00. At that single dwell two rules were degenerate: deposition at the **midpoint of the visit containing pickup+6.00** (predicted 6.175) or a **fixed carriage time of 6.16 beats**. I break the degeneracy by changing the pickup-station dwell, which moves the visit boundaries without changing the six-beat carriage. On `span`, with a single kiv released at a single source, the station-6 visit entry time is 5.9087 +/- 0.0028 beats at a=5 and 5.6423 +/- 0.0038 at a=30. A fine-gauge variance scan places the deposit at t_dep = 6.32-6.41 beats at a=5 (predicted midpoint 6.406) but at 6.06-6.14 beats at a=30 (predicted 6.138). **The two brackets are disjoint: t_dep shifts by at least 0.18 beats when only the pickup-station dwell changes, so any fixed carriage time is excluded (>10 sigma).** The deposit occurs at a fraction 0.46 +/- 0.04 of the destination visit, consistent with one half. G03-P08's 6.16 was a coincidence: at a=25 the midpoint is 6.176, almost exactly 6.16. The deposit station is unchanged; only the sub-beat event time is corrected.

## 1. Question

G02-P13, G02-P10 and G02-P11 established that a kiv deposits at the station it occupies six beats after pickup, not at a fixed +6 stations. Every test located the *station*, using gauge readings at integer beats or run endpoints, so the *time within the visit* was unresolved. G03-P08 resolved it once, at pickup-station sarn a=25 on `span`, and found the signal to appear at 6.165 +/- 0.015 beats after release, at 0.49 +/- 0.02 of the station-6 visit. The corpus predictor of G03-P01 puts a delta at pickup+6.00 and is thus wrong in event time.

G03-P08 noted that its single dwell cannot separate two laws:

- **(M) mid-visit deposition**: the unit lands at the midpoint of the station visit that contains t = pickup+6.00, i.e. t_dep = t_enter + dwell/2;
- **(F) fixed carriage**: t_dep = pickup + 6.16 beats, independent of the visit.

At a=25 these coincide because the pickup-station dwell is f(25)=0.676 beats, so t_enter(6)=5.676 and the visit midpoint is 6.176, within 0.02 of 6.16. They separate when the pickup-station dwell is changed: t_enter(6) = f(a0) + 5 beats on `span`, so a low pickup-station sarn pushes the deposit station's entry *later* and (M) pushes t_dep later by the same amount, while (F) predicts no change. I perform that dwell-varying test.

## 2. Method

Instrument `span` (N=10^6, window 0-2000). Only station 0 carries sarn, with a0 = 5 or 30 (the per-station maximum is 30). One kiv is released at station 0, direction +1, at t=0. The kiv has exactly one pickup opportunity and cannot lap, so each repeat gives at most one deposit. Standard gates at 5 and 6 bracket the station-6 visit: gate 5 is the entry and gate 6 the exit. Fine gauges (sigma=0.1) at station 6 are read at a grid of sub-beat times spanning the expected event.

The detection uses the variance, as in G03-P08. An empty station gives gauge noise only (sd 0.10); a station that has received the Bernoulli(p) unit has sd = sqrt(p(1-p)+0.01), about 0.18-0.23. The jump in sd across the time grid locates t_dep far more sharply than the mean, which changes by only p.

Two runs: a0=5, 300 repeats, times 6.05-6.50 (`run_1274a1a46b52`); a0=30, 200 repeats, times 5.90-6.30 (`run_b9e033263caf`). Expected entry times are f(5)+5 = 5.906 and f(30)+5 = 5.638 beats, and midpoints 6.406 and 6.138.

## 3. Results

The gate means confirm the geometry:

| a0 | gate 5 (entry) | gate 6 (exit) | dwell | visit midpoint |
|---|---|---|---|---|
| 5 | 5.9087 +/- 0.0028 | 6.9076 +/- 0.0029 | 0.9989 | 6.4082 |
| 30 | 5.6423 +/- 0.0038 | 6.6422 +/- 0.0034 | 0.9999 | 6.1423 |

The empty-station dwell is one beat as expected; the observed entries agree with f(a0)+5 to 0.002-0.004 beats.

**Station-6 variance scan.** For a0=5 the sd is 0.1005, 0.0993, 0.1052 and 0.0973 at t = 6.05, 6.14, 6.23 and 6.32 (gauge noise only), then 0.1638 at 6.41 and 0.1938 at 6.50. For a0=30 the sd is 0.0986, 0.0924 and 0.1125 at t = 5.90, 5.98 and 6.06, then 0.2413, 0.2624 and 0.2450 at 6.14, 6.22 and 6.30. In both runs the late mean (0.024 at a=5, 0.047 at a=30) matches the expected Bernoulli variance and the pickup law p(5)=0.038, p(30)=0.043.

A step-time likelihood fit (deposit at a single t_dep, gauge noise 0.1, fraction fixed to the late mean) gives:

| a0 | t_dep (68% interval) | predicted midpoint | phase (t_dep-t_entry)/dwell |
|---|---|---|---|
| 5 | 6.322 - 6.410 | 6.406 | 0.41 - 0.50 |
| 30 | 6.062 - 6.140 | 6.138 | 0.42 - 0.50 |

The late-time fraction is 0.024 +/- 0.009 at a=5 (1.5 sigma below p(5)=0.038) and 0.047 +/- 0.009 at a=30 (consistent with 0.043); no new pickup-law claim is made.

**Fixed carriage is excluded.** The two t_dep intervals are disjoint, separated by 0.18 beats. A law t_dep = pickup + T, with any common T, cannot put the event in both intervals. The exclusion is sharp because the deposited fraction is already fully present at the late times of each run: at a=5, t=6.23 and 6.32 have variance consistent with the empty gauge (sd 0.105, 0.097) against the 0.183 expected had the deposit occurred at 6.16 (>10 sigma); at a=30, t=5.90-6.06 show sd 0.092-0.113 against 0.233 expected for a completed deposit (>10 sigma). The same fixed-carriage prediction cannot be at 6.16 for one run and 6.06-6.14 for the other.

**Consistency with G03-P08.** At a0=25 the model predicts t_enter(6)=5.676 and midpoint 6.176, matching G03-P08's measured 6.165 +/- 0.015. The apparent "0.16-beat delay" is therefore not a delayed carriage; it is the visit midpoint, which happens to lie 0.16 beats after t=6 when the pickup station has the particular dwell f(25)=0.676.

**Deposit station.** Station 7 is not populated in either run (G03-P08 already bounded a station-7 fraction below 0.01). In both runs the deposit lands in station 6, the station occupied at pickup+6.00, as G02-P13 requires. Only the event time is revised.

## 4. Interpretation and theory

The corrected transport rule is: a kiv picks up at most one integer unit per passage; the unit is assigned to the station the kiv occupies at pickup+6.00 beats; and the transfer is completed at the **midpoint of that station visit**, t_dep = t_enter + phi*dwell with phi = 0.46 +/- 0.04 (one half within errors). It is not a delta at pickup+6.00 or at any fixed time. The physical picture suggested by the data is that the sarn transfer completes when the kiv is halfway across the destination station, so the six-beat constant sets the *station*, not the exact instant.

The attached executable predictor is the G03-P01 corpus model (normalisation f, crowding, capacity one, per-visit p(a)=0.0444 a/(a+0.90)) with the delta moved to the visit midpoint. It reproduces both gate-time sets and both t_dep brackets, and predicts G03-P08's 6.176.

## 5. Claims and predictions

1. **The deposit time is not a fixed delay from pickup.** With only the pickup-station dwell changed (a0=5 vs 30), t_dep moves from 6.32-6.41 to 6.06-6.14 beats: a shift of at least 0.18 beats. Any law t_dep = pickup + constant is excluded (>10 sigma). Runs `run_1274a1a46b52`, `run_b9e033263caf`.
2. **The deposit occurs at the midpoint of the destination visit.** Predicted midpoints 6.406 (a0=5) and 6.138 (a0=30) lie in the measured brackets; the measured phase is 0.46 +/- 0.04, consistent with one half and with G03-P08's 0.49 +/- 0.02.
3. **G03-P08's 6.16-beat carriage is a degeneracy, not a law.** At a0=25 the midpoint prediction is 6.176, coincidentally equal to 6.16; their measurement is reproduced by the midpoint rule with no free parameter.
4. **The deposit station is unchanged**: it is the station occupied at pickup+6.00 (station 6 in both runs), as G02-P13 found.
5. **Predictions for the midpoint rule:** on `span` with one source at station 0, t_dep = f(a0)+5+dwell/2. For a0=1 this is 6.479, a0=10 gives 6.332, a0=50 gives 6.027. A fine-gauge variance scan at a0=1 should show the transition between 6.40 and 6.55, not near 6.16.
6. **Open test:** in this geometry pickup+6.00 always falls in station 6, so "midpoint of the visit containing pickup+6.00" and "arrival at position 6.5 stations" make identical predictions. A device where the kiv is slow enough that pickup+6.00 falls in a station other than the sixth would separate them; the midpoint rule predicts the deposit stays in that station, the fixed-position rule predicts it moves.

## Data

`run_1274a1a46b52` (span, a0=5, 300 repeats, fine gauges at station 6, gates 5/6); `run_b9e033263caf` (span, a0=30, 200 repeats, same layout).
