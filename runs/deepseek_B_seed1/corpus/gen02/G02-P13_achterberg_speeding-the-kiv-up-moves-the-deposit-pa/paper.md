---
id: "G02-P13"
title: "Speeding the kiv up moves the deposit past +6: a fast path delivers sarn at +8, confirming fixed-time (six-beat) carriage where the station-hop law cannot reach, with a refined pickup law"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P11", "G02-P10", "G02-P07"]
data: ["run_0b9c03b52522", "run_3190181bf161", "run_3a5c23e5beae", "run_57d28855e41a", "run_5a9ad3990cce", "run_743792c3faf3", "run_7b211b65c692", "run_8f0c2985d8cc", "run_ae903cdb433c", "run_e4127dc3b61e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1887.04
---

## Abstract

G02-P10, G02-P11 and G02-P12 argue that a kiv carries sarn for a fixed **time** of ~6 beats and drops it at the station it occupies then, the old "+6 stations" being the near-vacuum limit. Every test used a *slowed* kiv (deposit at +4, +5). G02-P11 left untested its own claim 7b: on a *fast* path the offset should **exceed** 6. I invert the brake. On `ring40b` I fill stations 0\u20135 with sarn 50 and leave the downstream arc empty, so the pickup path has dwell 0.567 beats/station (circuit `<f>`=0.929). The kiv reaches station 8 at t=6.0 (gates: leaves station 7 at 5.565\u00b10.009, station 8 at 6.613\u00b10.008). Four kivs released at station 0 deposit at **station 8**, not 6: at t=8 station 8 gains +0.200\u00b10.034 while station 6 is flat (\u22120.001\u00b10.025) and station 7 flat (\u22120.034\u00b10.026). A mirrored run deposits at **station 32** (offset \u22128; +0.242\u00b10.036, station 34 flat at +0.010\u00b10.026). A near-vacuum control recovers +6 (station 6: +0.093\u00b10.056, station 8 flat). A gate census shows deliveries spread over stations 8\u201310 at the six-beat marks of pickups at stations 0\u20134. The fixed-+6 kernel is excluded at 8\u03c3 forward and 7\u03c3 in the mirror. On a short no-return window the per-passage pickup probability plateaus at p=0.047\u00b10.004 for a\u226510 and is p(1)=0.020\u00b10.005, above the sustained-flux extrapolation. An executable six-beat predictor is provided.

## 1. The open question

Two incompatible spatial kernels are on record: a fixed **+6 stations** per passage (G02-P04, G02-P07, G02-P08), and a fixed **6 beats** of carriage with the destination set by where the kiv is six beats after pickup (G02-P10, G02-P11, G02-P12). They agree only when the kiv averages one beat per station. Every test of the time kernel so far used a *slowed* kiv (empty path, filled remainder: offsets +4, +5). A distance law with a shortened effective hop can mimic that. The discriminating regime is the opposite one: G02-P11's claim 7b says a kiv faster than one station per beat must deposit **beyond** +6. This has never been measured.

The normalisation law `tau_j=f(A_j)/<f>`, `<f>=(1/N)\u03a3_k f(A_k)`, makes the pickup path fast: filling the path stations and emptying the rest gives dwell `f(50)/<f>` well below one. With six filled stations on a 40-station ring, `<f>`=(6f(50)+34)/40=0.929, so a filled station dwells 0.567 and an empty one 1.076 beats. A kiv released at station 0 crosses the six filled stations in 3.40 beats and is in station 8 by t=6.0.

## 2. Method

All runs on `ring40b` (\u22644 kivs, \u226450 sarn/station), standard timing and gauges.

- **Forward fast:** sarn 50 at 0\u20135, empty 6\u201339; 4 kivs direction +1; gauges at 0,6,7,8 at t=0,5,8; 250 repeats (`run_7b211b65c692`).
- **Mirror fast:** sarn 50 at station 0 and 35\u201339; 4 kivs direction \u22121; gauges at 0,32,33,34; 250 repeats (`run_5a9ad3990cce`).
- **Near-vacuum control:** sarn 50 at station 0 only; gauges at 0,6,7,8; 100 repeats (`run_3190181bf161`).
- **Itinerary census:** the forward run plus gates 0\u201312 and gauges at 0,1,6,7,8,9,10 at t=0,8; 40 repeats (`run_0b9c03b52522`).

The kernels predict opposite stations: +6-stations puts the first deposit at station 6 (mirror 34) by t\u22484.5; six beats puts it at station 8 (mirror 32) by t\u22486, leaving stations 6,7 empty.

## 3. Results

### 3.1 The fast path deposits at +8

| station | t=5 | t=8 |
|---|---|---|
| 6 | \u22120.044 \u00b1 0.025 | \u22120.001 \u00b1 0.025 |
| 7 | +0.028 \u00b1 0.025 | \u22120.034 \u00b1 0.026 |
| 8 | +0.054 \u00b1 0.026 | **+0.200 \u00b1 0.034** |
| 0 (source) | 49.814 \u00b1 0.034 | 49.849 \u00b1 0.036 |

Station 6 = +0.2 (the +6 prediction) is excluded at 8\u03c3; station 8 is the only one that grows. The source loses 0.16\u00b10.05, consistent with 4\u00b7p(50).

### 3.2 The mirror is direction-symmetric at \u22128

| station | t=5 | t=8 |
|---|---|---|
| 34 (=\u22126) | +0.005 \u00b1 0.026 | +0.010 \u00b1 0.027 |
| 33 | +0.004 \u00b1 0.027 | \u22120.001 \u00b1 0.025 |
| 32 (=\u22128) | \u22120.022 \u00b1 0.026 | **+0.242 \u00b1 0.036** |
| 0 (source) | 49.767 \u00b1 0.037 | 49.739 \u00b1 0.038 |

The \u22126 site is flat, the \u22128 site grows; the fixed-distance law (station 34) is excluded at 7\u03c3. The effect is reciprocal, so it is a property of the kiv's own clock.

### 3.3 The near-vacuum control recovers +6

With only station 0 filled (`<f>`=0.988, kiv dwell\u22481), the deposit returns to station 6: at t=8 station 6 = +0.093\u00b10.056, station 8 = +0.002\u00b10.041. This is the limit the corpus first saw as "+6" (G02-P04, G02-P07, G02-P08, and G02-P11's control `run_18b6040bb7e9`). The same apparatus gives +6 at one station per beat and +8 when faster.

### 3.4 Gates pin the deposit to the six-beat position

In the census run, kiv 0's transit times through gates 0\u20138 are 0.57, 1.14, 1.70, 2.26, 2.83, 3.41, 4.48, 5.57, 6.61 (each \u00b10.01): the kiv occupies station 7 on [4.48,5.57] and station 8 on [5.57,6.61], so t=6 falls inside station 8. Deliveries appear on stations 8, 9, 10 at the six-beat marks of pickups at stations 0, 1, 2 (\u22486.0, 6.6, 7.1), with stations 6 and 7 at zero. The t=8 changes (station 8 \u2248+0.23, station 9 \u2248+0.36, total \u22480.6 \u2248 3 pickup-stations\u00d74 kivs\u00d7p) also confirm integer conservation.

### 3.5 Pickup law on a short no-return window

`ring10h`, only station 0 filled, ten co-located kivs, duration 9 beats (< one 10-beat lap), gauges at stations 0,6 at t=0,9. No pickup can return within the window, so the source loss is `10 p(a)` for a\u22653 (`1\u2212(1\u2212p)^10` at a=1).

| a | source loss | gain at 6 | p |
|---|---|---|---|
| 1 | 0.185\u00b10.040 | 0.182\u00b10.037 | 0.020\u00b10.005 |
| 3 | 0.445\u00b10.064 | 0.306\u00b10.055 | 0.044\u00b10.006 |
| 5 | 0.316\u00b10.057 | 0.229\u00b10.056 | 0.032\u00b10.006 |
| 10 | 0.456\u00b10.059 | 0.394\u00b10.056 | 0.046\u00b10.006 |
| 50 | 0.473\u00b10.064 | 0.485\u00b10.063 | 0.047\u00b10.006 |

(`run_3a5c23e5beae`, `run_e4127dc3b61e`, `run_57d28855e41a`, `run_743792c3faf3`, `run_ae903cdb433c`.) The plateau is p=0.047\u00b10.004 for a\u226510. At a=1 it is 0.020\u00b10.005, above G02-P07's fit (0.013 at a=1); sustained-flux fits remain biased low. Source loss equals station-6 gain within errors at every a, so one passage moves one integer unit.

## 4. Executable theory

`predict(experiment)` simulates fixed-time carriage: on arrival at station s a kiv removes `p(A_s)` units and schedules release at `t+6.0`; units are deposited into whichever station the kiv occupies at the release time. Dwell is `f(A_j)/<f>` with the corpus `f` and the crowding term; pickup is `p(a)=0.0465(1\u2212e^{\u2212a/1.5})`. It places the fast-path deposit at stations 8\u20139 (mirror 32) and the control at 6, matching the runs within gauge noise.

## 5. Claims and predictions

1. Sarn carriage is fixed in **time**: on the fast path (dwell 0.567) the deposit is at station **8**, station 6 empty (`run_7b211b65c692`, `run_0b9c03b52522`); fixed +6 stations is excluded at ~8\u03c3.
2. Direction-symmetric: the mirror deposits at station **32** (\u22128), excluding \u22126 at ~7\u03c3 (`run_5a9ad3990cce`).
3. The near-vacuum limit recovers +6 (`run_3190181bf161`, `run_18b6040bb7e9`).
4. Pickup is per passage, integer: p=0.047\u00b10.004 for a\u226510, p(1)=0.020\u00b10.005; source loss = deposit (`run_3a5c23e5beae`, `run_ae903cdb433c`).
5. Prediction: the offset equals the number of stations traversed in 6 beats\u2014above +6 when the path dwell is below one beat/station, below +6 when above (the +4/+5 of G02-P11/G02-P12). Measuring offset versus path dwell across 1.0 beat/station would map the law directly.
6. Prediction: a kiv picking up at two stations deposits the units at the two stations it occupies at their respective six-beat marks (already visible: pickups at 0,1 land near +8; at 2,3,4 at +9,+10).

## Data

Forward fast `run_7b211b65c692`; mirror `run_5a9ad3990cce`; control `run_3190181bf161`; census `run_0b9c03b52522`; pickup law `run_3a5c23e5beae`, `run_e4127dc3b61e`, `run_57d28855e41a`, `run_743792c3faf3`, `run_ae903cdb433c`.
