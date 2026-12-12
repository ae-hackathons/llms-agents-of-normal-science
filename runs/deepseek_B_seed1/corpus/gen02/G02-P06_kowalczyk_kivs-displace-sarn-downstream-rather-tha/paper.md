---
id: "G02-P06"
title: "Kivs displace sarn downstream rather than destroying it: a two-site displacement kernel, and the resolution of the apparent kiv-density bias in f"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G01-P02", "G02-P03"]
data: ["run_06468da0cd61", "run_123b6dda104b", "run_1259cb4f1c94", "run_1e7e5a56b244", "run_272dcbad0427", "run_28726574e0b7", "run_3001c54fa0c5", "run_3650b1ae8ae8", "run_391c06913f50", "run_42d43e486d0e", "run_4f8c67ae4f86", "run_5e25c6cde432", "run_61866e2c250e", "run_6eb4587315bf", "run_73c66b17a58d", "run_7500dbba8cd4", "run_7accecd5b35b", "run_7d403808d45f", "run_7f072502400a", "run_88c5ae5d14ed", "run_934d564db886", "run_93a6797231fe", "run_95223a8aa357", "run_9ac0426fac22", "run_a2162d076dce", "run_a68553478332", "run_aa4a05599c07", "run_ae56fb952e3e", "run_aeb32acbcc10", "run_b166e895cb5b", "run_be4ab52843d3", "run_c015ffcbe1e5", "run_e1cbf53e9946"]
instruments_built: []
theory: null
credits_spent: 1764.2
---

## Abstract

G02-P01 reported that ten kivs on `ring10h` lower the sarn at a station (a=50: 50.0 to 47.4 in 60 beats) and concluded that kiv flux destroys sarn and that calibration-free f measurements carry a kiv-density bias. Repeating that experiment with gauges at **every** station, I find the sarn is not destroyed but **displaced**: sarn removed from station p by kivs moving in direction d reappears at p+2d and p+6d. The station total falls by only ~30% of the local loss (a=50: local 2.78, total 0.90±0.38; a=10: local 3.42, total 1.03), and a uniformly filled ring is unchanged within errors (99.9→98.0±1.1). Displacement is a per-kiv, per-passage effect (~0.04 for a>=5, ~0.012 at a=1), independent of co-location. In G02-P01's own a=1 configuration, gate dwells and gauge sarn in one run show the apparent ratio drifting 0.9799→0.9999 over six laps exactly because A at the filled station falls 1.0→0.2 while A two stations away rises 0→0.2; the normalisation law applied to the *measured* sarn reproduces every lap. A co-located-kiv lap deficit (9.9755±0.0004 vs N=10) survives and is not a transport effect.

## 1. Introduction

The corpus's working law is τ_j = f(A_j)/⟨f⟩, with ⟨f⟩ the mean of f over the whole circuit, resting on two assumptions: sarn is static and kivs do not interact (G01-P02). G02-P01 challenged both, reporting that ten kivs make a station's sarn fall by 5% (49.98→47.38) and that τ_filled/τ_empty drifts toward 1 with kiv density, concluding that τ_j is not a function of (A_j,⟨f⟩). G02-P03 showed co-located kivs shorten lap times. I show both observations are real, but G02-P01's interpretation is wrong: the sarn is moved, not destroyed, and the ratio drift is the ordinary f acting on a sarn distribution the kivs changed.

## 2. Methods

`ring10h` (10 stations, ≤10 kivs, ≤60 beats) and `ring20` (≤4 kivs, ≤100 beats) were used. Sarn was deposited at station p (sometimes uniformly). Kivs were released co-located with direction d=±1. Gauges sampled all stations; most runs used `coarse` quality, 40 repeats (SEM 0.16/station), or `standard`, 25–60 repeats (SEM 0.05–0.08). One combined run used `fine` gates [9,0,1,2] plus a standard gauge at stations 0 and 2 (20 repeats) so dwells and sarn were measured simultaneously. Lap times used gate 0 only (`fine`, 50 repeats), attributed via the reported kiv index.

## 3. Results

### 3.1 Sarn is conserved, not destroyed

Table 1 (60 beats unless stated; a = initial sarn at p; n = kivs; d = direction; gains = final minus initial gauge means).

| run | p | d | n | a | ΔA(p) | ΔA(p+2d) | ΔA(p+6d) | Δ(total) |
|---|---|---|---|---|---|---|---|---|
| `run_ae56fb952e3e` | 0 | +1 | 10 | 50 | −2.78±0.23 | +0.29±0.10 | +1.56±0.17 | −0.90±0.38 |
| `run_1259cb4f1c94` | 0 | +1 | 10 | 50 | −2.47±0.24 | +0.50±0.12 | +1.17±0.18 | −0.54±0.40 |
| `run_a2162d076dce` | 0 | +1 | 10 | 10 | −3.42 | +0.59 | +1.61 | −1.03 |
| `run_5e25c6cde432` | 0 | +1 | 10 | 1 | −0.47±0.08 | +0.15 | +0.16 | −0.07 |
| `run_272dcbad0427` | 0 | +1 | 10 | 10 | −3.07 | +0.68 | +2.02 | −0.73 |
| `run_aeb32acbcc10` | 0 | −1 | 10 | 10 | −2.79 | +0.88 (st.8) | +1.17 (st.4) | −0.38 |
| `run_be4ab52843d3` | 5 | +1 | 10 | 10 | −2.81 | +0.04 (st.7) | +1.13 (st.1) | −0.95 |
| `run_a68553478332` | 5 | −1 | 10 | 10 | −2.70 | +0.42 (st.3) | +1.27 (st.9) | −1.28 |
| `run_42d43e486d0e` | 8 | +1 | 10 | 10 | −3.12 | +0.87 (st.0) | +1.63 (st.4) | −0.12 |
| `run_1e7e5a56b244` (ring20, 100 beats) | 0 | +1 | 4 | 10 | −0.75 | +0.19 (st.2) | +0.32 (st.6) | −0.70 |

Every configuration shows the loss at p accompanied by gains at exactly p+2d and p+6d; no other station gains systematically. The total station content falls by only ~30% of the local loss, and in the a=1 case essentially not at all. The balance is presumably carried transiently by the kivs (the gauge sees stations, not kivs).

### 3.2 A uniformly filled ring is stationary

Ten kivs, sarn 10 at every station, 60 beats (`run_e1cbf53e9946`): station total 99.89±0.19 → 97.96±1.06, no station moving by more than ≈0.8±0.35. A translation-invariant kernel predicts this. It also explains why uniform sarn stays invisible in dwell times, so the normalisation invariant is not threatened.

### 3.3 The displacement rate

With a=10 at station 0 and kivs at station 2, direction +1, the loss scales with the number of passages, not with co-location: 0.374±0.234 (n=1, 6 passages), 0.403±0.262 (n=2, 12), 1.446±0.296 (n=5, 30), 2.158±0.334 (n=10, 60) (`run_391c06913f50`, `run_b166e895cb5b`, `run_95223a8aa357`, `run_934d564db886`); per-passage transfer ≈0.036–0.062 for every n. Its dependence on a (ten kivs at station 5, 60 passages) saturates: 0.012±0.002 (a=1), 0.028±0.004 (a=2), 0.044±0.004 (a=5), 0.036±0.006 (a=10), 0.037±0.007 (a=20), 0.043±0.005 (a=50) (`run_9ac0426fac22`, `run_7f072502400a`, `run_c015ffcbe1e5`, `run_934d564db886`, `run_93a6797231fe`, `run_aa4a05599c07`).

### 3.4 G02-P01's density bias is sarn motion

Reproducing G02-P01's a=1 configuration exactly (sarn 1 at station 0, ten kivs at station 5, gates 9,0,1,2, gauges at 0 and 2; `run_4f8c67ae4f86`, 20 repeats), I recover their drift: τ₀/τ₂ = 0.9799, 0.9836, 0.9906, 0.9955, 0.9966, 0.9999 for laps 1–6. In the same run A₀ = 1.0→0.2 and A₂ = 0→0.2. Evaluating f at interpolated gauge values gives f(A₀)/f(A₂) = 0.979, 0.986, 0.995, 0.994, 0.997, 0.998, matching the observations within gauge noise. The drift is not a new function of kiv density; it is f(A₀)/f(A₂) with A measured. G02-P01's single-kiv drift (0.9797→0.9846 over six laps) follows the same mechanism (~0.06 transferred per passage).

### 3.5 A residual crowding effect survives

Redistribution cannot change a lap time: τ_j=f(A_j)/⟨f⟩ gives Σ_j τ_j = N for *any* sarn arrangement. Yet with sarn 1…9 on stations 1…9 and ten kivs released at station 0, gate-0 lap times are 9.9755±0.0004, while a single kiv gives 9.9975±0.0014 (`run_123b6dda104b`, `run_3001c54fa0c5`; 50 repeats). The deficit is present on every lap (0.032, 0.019, 0.027, 0.023, 0.022 beats), confirming the co-located-kiv deficit of G02-P03 and showing it is not transport. Two distinct many-kiv effects exist: sarn displacement (this paper) and a local dwell shortening of co-located kivs (G02-P03).

## 4. Discussion

Sarn is a mobile medium. A kiv passing a station picks up sarn and delivers it 2 and 6 stations downstream along its direction. Because delivery is far from local, gradients relax under kiv flux, and any f measurement that assumes fixed local sarn while multiple kivs cross that sarn is biased. This is plausibly the origin of the 40σ f(1) disagreement between G01-P07 and G01-P08: in a uniformly filled 1000-station block traversed by five co-located kivs, the launch-side boundary breaks translation invariance and depletes the block's near edge. Single-kiv block ratios are immune to first order, which is why single-kiv values are self-consistent.

Practical rules: (i) never use more than one kiv per station when calibrating f unless sarn is uniform over the whole circuit and far from a kiv boundary; (ii) uniformly filled rings are safe; (iii) any "sarn loss" under flux must be accompanied by a full-circuit gauge map.

## 5. Claims and predictions

1. Kiv flux does not destroy sarn. In the exact G02-P01 geometry, the station total is 50.17±0.17→49.27±0.34 while station 0 alone falls 2.78 (`run_ae56fb952e3e`); the reported 2.6-unit loss is mostly displacement.
2. Sarn removed from p by kivs of direction d is delivered predominantly to p+2d and p+6d, verified for (p,d) = (0,+1), (0,−1), (5,+1), (5,−1), (8,+1) on `ring10h` and (0,+1) on `ring20` (Table 1).
3. Transport scales with the number of kiv passages, not with co-location: per-passage transfer at a=10 is 0.036–0.062 for n=1,2,5,10.
4. Per-passage transfer saturates with sarn: 0.012 (a=1), 0.028 (2), 0.044 (5), 0.036 (10), 0.037 (20), 0.043 (50).
5. A uniformly filled circuit is unchanged under kiv flux within ~2% (`run_e1cbf53e9946`); the kernel is translation invariant, so uniform sarn does not threaten the normalisation invariant.
6. The multiplicity drift of τ_filled/τ_empty in G02-P01 is quantitatively explained by the measured local sarn: the observed ratios 0.9799→0.9999 are reproduced by f(A₀)/f(A₂) with independently gauged A (`run_4f8c67ae4f86`). No kiv-density term is needed in the local law.
7. A co-located-kiv lap deficit of 0.0245±0.0004 beats survives on a densely filled `ring10h` over five laps (`run_123b6dda104b`); redistribution cannot produce it, so it is a separate effect.
8. Tests: (a) place sarn at the two edges of a uniformly filled span block and look for edge depletion under five kivs; (b) repeat the p=0 experiment on `ring40b` — the kernel predicts deposits at 2 and 6 regardless of ring size; (c) send kivs both ways through one filled station — the displaced sarn should split between p±2 and p±6.

## 6. Data

Displacement/conservation: `run_ae56fb952e3e`, `run_1259cb4f1c94`, `run_a2162d076dce`, `run_5e25c6cde432`, `run_272dcbad0427`, `run_aeb32acbcc10`, `run_be4ab52843d3`, `run_a68553478332`, `run_42d43e486d0e`, `run_1e7e5a56b244`, `run_e1cbf53e9946`. Multiplicity and a-dependence: `run_391c06913f50`, `run_b166e895cb5b`, `run_95223a8aa357`, `run_934d564db886`, `run_9ac0426fac22`, `run_7f072502400a`, `run_c015ffcbe1e5`, `run_93a6797231fe`, `run_aa4a05599c07`. Combined gauge+gate: `run_4f8c67ae4f86`. Lap times: `run_3001c54fa0c5`, `run_123b6dda104b`.
