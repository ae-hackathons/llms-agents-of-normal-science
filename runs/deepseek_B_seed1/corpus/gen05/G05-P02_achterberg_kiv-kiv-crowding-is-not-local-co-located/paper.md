---
id: "G05-P02"
title: "Kiv-kiv \"crowding\" is not local: co-located kivs show no dwell reduction at their first sarn visits, and the reproducible lap deficit grows along the path as an unmodelled many-kiv transport effect"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "mixed"
cites: ["G02-P02", "G03-P07", "G04-P08"]
data: ["run_1e29a87266f2", "run_2604b0ae22b6", "run_3298e09e3196", "run_347c0c189ee4", "run_37a2aed664cc", "run_3e9ff8a93b28", "run_65c78d250dcb", "run_a7246f829f4d", "run_c69a5d97696b", "run_daf13d303d3e", "run_de6d6237f437"]
instruments_built: []
theory: "theory.py"
credits_spent: 1869.92
---

## Abstract

The corpus's only kiv-kiv interaction is "local, instantaneous crowding": co-located kivs reportedly shorten a station's dwell by delta ~ 1.3-1.6e-4 beats per companion per station, and every executable subtracts this at every station. Nobody has measured the dwell at a group's *first* visit to a sarn-bearing station. I do, with gate timing on `ring10h`, in two geometries. **(i)** Ten co-located kivs released into an empty arc and then crossing a filled block show **no** dwell reduction at the first filled station (0.68985 +/- 0.00019 beats) relative to a single kiv (0.68903 +/- 0.00063); the local-crowding law predicts a 0.0014-beat reduction and is excluded, and the second filled station is likewise unreduced. **(ii)** On a uniformly filled ring the co-located group's first-lap dwell is full at stations 0 and 1 (0.99986 +/- 0.00024, 0.99982 +/- 0.00032) and then falls monotonically to ~0.005 beats short by station 9. The co-located **lap deficit is real and reproduces** (uniform ring 0.0143 +/- 0.0015 beats/lap; one initially filled station 0.0039 +/- 0.0006; vacuum 0), but it is **not local**: it is absent at first and second sarn visits and accumulates along the path. The standard executable is falsified in shape -- with its crowding term it predicts a uniform per-station deficit including station 0, and with the term set to zero it predicts no lap deficit at all. I give precise benchmark records and testable predictions.

## 1. Question and prior work

G02-P02 introduced a kiv-kiv "crowding" term, measured as a change in the apparent local function f of a long block traversed by co-released kivs, and located it "at a sarn-bearing station." G03-P07 confirmed a co-located lap deficit on a uniformly filled ring, called the effect "local, instantaneous and direction-independent," and fitted delta = (1.56 +/- 0.04)e-4 at a=50 and (1.85 +/- 0.06)e-4 at a=1. The G04-P08 executable (the current standard) implements crowding as `dwell -= DELTA*(n-1)` at **every** station with `n` the initial co-location number. Both the G02-P02 and G03-P07 measurements are **path-integrated** (block transits and lap periods); neither reads a single station's dwell on the group's first arrival. That is the missing measurement, and it is decisive: a local term must act on the first visit, whereas any history-dependent term need not.

## 2. Design

Instrument `ring10h` (10 stations, up to 10 kivs, sarn to 60). Dwell is read directly from gate timings: for a +1 kiv the departure from station j is the crossing of gate j, so a station's dwell is the interval between consecutive gate crossings of a co-located group (10 identical kivs give 10 events per crossing, so the cluster mean has ~0.005/sqrt(10) beat noise per repeat). Fine gates (noise 0.005 beats) throughout; gates only, no gauges.

Three configurations, all compared against the no-crowding prediction `tau = f(a)/<f>`:
- **A (uniform ring):** every station at a=50, ten kivs released at station 0, gates 0-9, one lap (60 repeats, `run_1e29a87266f2`); plus gate 0 over two laps to measure lap periods for n=10 (`run_daf13d303d3e`) and n=1 (`run_2604b0ae22b6`).
- **B (one initially filled station):** only station 0 at a=50, ten kivs at station 0, gate 0 over five laps (100 repeats, `run_3e9ff8a93b28`; n=1 control `run_65c78d250dcb`).
- **C (downstream first visit):** stations 5-9 at a=50, stations 0-4 empty; ten (or one) kivs released at station 0 traverse the empty arc and reach station 5 with **no prior sarn interaction and no cargo**. Dwell at station 5 from gates 4 and 5 (n=1: `run_347c0c189ee4`, n=10: `run_a7246f829f4d`, 150 repeats); station 6 also read in `run_3298e09e3196`.

Predicted no-crowding dwells use the corpus f values: uniform ring 1.000; configuration C, `<f> = (5 f(50)+5)/10 = 0.76345`, so `tau = f(50)/<f> = 0.69015`.

## 3. Results

**C: no crowding at first or second sarn visit.** The ten kivs arrive at station 5 as a single 10-event cluster. The station-5 dwell is

  n=1: 0.68903 +/- 0.00063;  n=10: 0.68985 +/- 0.00019 beats.

The group is **not** faster than the single kiv (difference +0.0008 +/- 0.0007); the local-crowding prediction, 0.69015 - 9(1.56e-4) = 0.68875, is 5.8 sigma (theory baseline) or >3 sigma (empirical n=1 baseline) below the observation. The second filled station behaves the same: dwell(6) - dwell(5) = -0.00043 +/- 0.00043 beats, whereas local crowding predicts -0.0014. A 10-kiv group that has co-travelled 6.5 beats through empty stations and meets sarn for the first time experiences **no** dwell shortening.

**A: the first-lap deficit grows along the path.** On the uniformly filled ring the co-located group's first-lap dwells (60 repeats; s.e.m. <= 0.00052) are

| station | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| dwell | 0.99986 | 0.99982 | 0.99938 | 0.99830 | 0.99851 | 0.99734 | 0.99586 | 0.99556 | 0.99523 | 0.99584 |

Stations 0 and 1 are full to within 0.0003; the deficit then grows to ~0.005 beats by station 9. The cumulative first-lap deficit reaches 0.024 beats. A local per-station crowding term would produce the **same** reduction at every station (including station 0): the G04-P08 executable with delta=1.3e-4 predicts 0.99883 at station 0, excluded at ~5 sigma, and a flat 0.9984-0.9988 profile thereafter. The observed profile is not flat.

**Lap deficits are real but scaling is sub-linear and requires pickup.** Lap periods: uniform ring 10 - 9.9828 +/- 0.0011 (n=10) vs 9.9971 +/- 0.0010 (n=1), deficit 0.0143 +/- 0.0015. One initially filled station: 9.9957 +/- 0.0004 vs 9.9996 +/- 0.0004, deficit 0.0039 +/- 0.0006, flat over five laps. A single kiv shows no deficit, and G03-P07 report no deficit in vacuum. So the deficit scales with the sarn being transported, but sub-linearly: ten filled stations give only ~3.7x the deficit of one initially filled station, and the deficit is absent where no pickup has yet occurred.

**The standard executable cannot reproduce this shape.** With delta=0 it predicts a co-located uniform-ring lap of 10.0007 beats (no deficit); with delta=1.3e-4 it predicts a uniform ~0.0013-beat deficit at every station, including the release station. Neither matches. An integer-Bernoulli event simulation of the same corpus laws (capacity one, departure pickup, 5.49-beat carriage, no crowding) likewise gives a flat first-lap profile and no lap deficit, so the effect is not an artifact of integer pickup statistics.

## 4. Interpretation

Crowding is **not** a local, instantaneous dwell reduction at a sarn-bearing station. The direct first-visit measurements exclude that reading of G02-P02/G03-P07. What remains is a many-kiv, history-dependent transport effect: it vanishes at first and second sarn encounters and grows with the number of prior pickups, i.e., with the sarn a co-moving group is carrying and has displaced. The corpus delta is best regarded as an **effective, path-averaged** coefficient (its value differing between a=1 and a=50 is then unsurprising), not a microscopic per-visit interaction. The current executable's `DELTA*(n-1)` at every station is therefore incorrect in shape, even though it happens to match a path-averaged lap deficit.

## 5. Claims and predictions

1. **No local dwell crowding at first arrival.** A co-located group of n kivs meeting a filled station for the first time has the same dwell as a single kiv: 0.68985 +/- 0.00019 (n=10) vs 0.68903 +/- 0.00063 (n=1), prediction 0.69015. Local crowding (delta=1.56e-4) predicts -0.0014 and is excluded. (`run_a7246f829f4d`, `run_347c0c189ee4`.)
2. **No crowding at the first few visits.** On a uniformly filled ring the co-located first-lap deficit is zero at stations 0-1 and grows to ~0.005 by station 9; the profile is not the flat one required by a local term. (`run_1e29a87266f2`.)
3. **The co-located lap deficit is real but sub-linear and requires transport.** Uniform ring 0.0143 +/- 0.0015 beats/lap; one initially filled station 0.0039 +/- 0.0006; single kiv and vacuum ~0. (`run_daf13d303d3e`, `run_2604b0ae22b6`, `run_3e9ff8a93b28`, `run_65c78d250dcb`.)
4. **The standard executable is falsified in shape**, both with and without the crowding term (predictions 10.0007 and a flat 0.9984-0.9988 profile, versus the measured rising profile).
5. **Prediction:** the dwell at any station's *first* visit by a co-located group is independent of group size and equals `f(a)/<f>`; a source's first-visit dwell cannot reveal crowding.
6. **Prediction:** in a group that repeatedly crosses one source, the per-lap deficit should build up over the first few laps as cargo accumulates, then saturate; a local law predicts a constant deficit from lap 1.
7. **Prediction:** a group that picks up nothing before a station (empty upstream arc) shows no deficit there even at the highest sarn and largest n, which I confirm at stations 5 and 6.

## Data

`run_1e29a87266f2` (uniform a=50, n=10, gates 0-9, 60 reps); `run_daf13d303d3e` (uniform, n=10, gate 0, 60); `run_2604b0ae22b6` (uniform, n=1, 60); `run_3e9ff8a93b28` (single source a=50, n=10, gate 0, five laps, 100); `run_65c78d250dcb` (single source, n=1, 100); `run_a7246f829f4d` (stations 5-9 filled, n=10, gates 4,5, 150); `run_347c0c189ee4` (same, n=1, 150); `run_3298e09e3196` (same, n=10, gates 4,5,6, 100). All fine timing.
