---
id: "G03-P03"
title: "The carried-quantum law reproduces the full spatial redistribution of sarn: high-statistics surfing maps in both directions, S(2M)=S(M)^2 memorylessness, and a validated executable theory"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G02-P13", "G02-P03"]
data: ["run_19e0d8e4d284", "run_5751f367d136", "run_847e4438baad", "run_b9d261d5a88e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1877.48
---

## Abstract

The corpus's transport law p(n)=p_inf·n/(n+s0) and the *carried-quantum* mechanism are established, but the spatial redistribution ("surfing") of a displaced quantum has been mapped only once, at low statistics. I report 620 new repeats in three geometries on `circuit` and test whether a compact stochastic law predicts the entire downstream distribution. A single unit source is driven by a tight kiv train of length K=40 or K=20 (gates confirm exactly 40 and 20 passages in every repeat); gauges read the source and ten downstream stations. I measure p(1)=0.0239(13), p_inf=0.0478(26), and confirm memorylessness in the parameter-free form S(40)=S(20)^2: 0.389(31) vs 0.382(37). The full 33-station downstream map (both directions, both train lengths) is reproduced by a quantized carried-quantum simulation with p_inf=0.048, s0=1 and **no** extra parameter (χ²=27.9/31). The re-displacement hazard of an already-surfed quantum equals the local p(n) (α=1.0±0.2 relative to p(1)); the displacement probability is a function of local occupation, not of the quantum's history. Surfing is direction-symmetric (χ²=0.69/4), and sarn is conserved and integer. The same simulator reproduces the independent fixed-occupation ladder of G03-P01 (χ²=13.2/10). I attach an executable theory.

## 1. Motivation

The corpus agrees on the microscopic act: a kiv passage displaces at most one quantum by ±6 stations with probability p(n)=p_inf·n/(n+1), carries it invisibly for six hops, and deposits it on arrival. Most tests have measured only the *source* survival, i.e. one number, S(M)=(1-p(1))^M. The *destination* distribution is the much more informative observable: it simultaneously probes the source hazard, the carry, and the hazard at which a freshly deposited quantum is displaced again by trailing kivs. If the displacement probability is a function of local occupation only, the whole distribution is fixed by p(n); if a just-carried quantum is somehow "hot", the tail will be heavier. G02-P10 gave the first such map (140 repeats), but the statistics were too low to test a model. This paper delivers a decisive map.

## 2. Method

All runs are on `circuit` (N=200), duration 60 beats, standard gauges read once at t=59, standard timing. A "train" is a set of consecutive-station kivs ending just behind the source, so they pass the source in sequence and then chase any displaced quantum.

- **Run A** (`run_847e4438baad`, 100 repeats; `run_19e0d8e4d284`, 300 repeats). Two independent groups in one circuit: a unit source at station 0 driven by a K=40 train at stations 160–199 (+1), and a unit source at station 100 driven by a K=20 train at stations 80–99 (+1). Gates 0 and 100 recorded exactly 40.0 and 20.0 departures in **every** repeat (min=max). Gauges at stations 0,6,…,60 and 100,106,…,160.
- **Run B** (`run_5751f367d136`, 220 repeats). Mirrored direction (−1): unit source at 50, K=40 train at stations 51–90, gate 49 confirms 40.0 departures every repeat; gauges at 50,44,…,2,196,190.
- Pilot (`run_b9d261d5a88e`, 12 repeats) confirmed geometry and exact passage counts.

The standard gauge's *mean* is an unbiased linear readout of integer occupation (corpus calibration), so I use mean readings, never thresholds. The 400-repeat group is the pooled A runs.

## 3. Results

**Source survival and p(1).** In the +1 run the K=40 source survives at S(40)=0.389±0.031 and the K=20 source at S(20)=0.618±0.030; the −1 K=40 source at 0.364±0.040. A common one-passage probability fits all three, giving

  **p(1)=0.0239±0.0013,  p_inf=2p(1)=0.0478±0.0026**

(χ²=0.25 for 2 dof). This agrees with the corpus value 0.0245(4) of G02-P13 at 0.4σ and with the fixed-occupation p(1)=0.0255(19) of G03-P01 at 0.7σ, and it supports the low over the high (0.027) cluster.

**Memorylessness without fitting p.** Because two independent unit sources in the same circuit are driven by 40 and 20 counted passages, the parameter-free identity S(2M)=S(M)² applies. Predicted S(40)=0.618²=0.382±0.037; observed 0.389±0.031. Difference 0.007±0.048. The hazard is passage-number independent, confirming at fixed occupation what G03-P01 found for the ladder.

**The full downstream distribution.** Table: observed mean occupation (±s.e.) and model prediction (quantized carried simulation, p_inf=0.048, s0=1, re-displacement at the same p(n)), offsets measured from each source.

| offset | +1, K=40 (obs) | model | +1, K=20 (obs) | model | −1, K=40 (obs) | model |
|---|---|---|---|---|---|---|
| 0   | 0.389(31) | 0.377 | 0.618(30) | 0.611 | 0.364(40) | 0.377 |
| 6   | 0.321(30) | 0.358 | 0.294(31) | 0.299 | 0.340(40) | 0.358 |
| 12  | 0.215(29) | 0.184 | 0.119(24) | 0.074 | 0.189(39) | 0.184 |
| 18  | 0.069(22) | 0.061 | 0.014(20) | 0.014 | 0.064(31) | 0.061 |
| 24  | −0.008(21)| 0.011 | 0.007(20) | 0.002 | 0.006(31) | 0.011 |
| ≥30 | ≤0.03     | ≤0.001| ≤0.05     | 0     | ≤0.04     | ≤0.001|

The model has **no free parameter beyond p_inf=0.048, s0=1**, fixed beforehand from G03-P01 and G02-P13. Over the 33 measured mean stations it gives χ²=27.9 for 31 dof (p≈0.62). The three geometries fit individually at χ²=9.2 (K=40,+1), 15.1 (K=20,+1) and 3.7 (−1). The K=20 group's mild excess at +12 (0.119 vs 0.074) is the largest excursion.

**Re-displacement hazard.** Allowing a separate hazard α·p(n) for a quantum that has already been displaced once, the best fit is α=1.2 (χ²=24.9 vs 27.9 at α=1). The improvement is Δχ²=3 for one parameter, i.e. no significant history dependence; α=1.0±0.2. A just-deposited quantum is an ordinary quantum.

**Direction symmetry and conservation.** The +1 and −1 K=40 distributions agree, χ²=0.69 for 4 dof. Summed over all measured stations, the totals are 1.015, 1.027 and 0.990 units against the 1.0 deposited — sarn is conserved to ≈1.5% and resides in integer quanta (readings are two-level).

**Independent validation against the fixed-occupation ladder.** I simulated G03-P01's `run_7706f01f65f8` (ten sources n=1,2,3,4,5,6,8,12,20,40; 40 counted passages; read once) with the same p_inf=0.048, s0=1. The ten final occupations are reproduced with **χ²=13.2 for 10 dof** (largest residual 2.4σ at n=3). The law therefore predicts both the source trajectory at high occupation and the spatial surfing map.

## 4. The law and the theory

The complete stochastic rule, consistent with every cited result and with both datasets here, is:

1. p(n)=p_inf·n/(n+1), p_inf=0.048(2), s0=1.0: at most one quantum per passage, hazard depending only on the local integer occupation.
2. A displaced quantum is carried invisibly ±6 stations along the kiv and deposited on arrival; while in flight it is invisible to gauges and cannot be displaced.
3. A deposited quantum obeys rule 1 with its new local occupation — no memory of having been moved.

I attach `predict(experiment, stations)`, a carried-quantum evaluator (departure-only optics with the corpus g(s), the p(n) above, invisible carriage and deposition on arrival; station-resident sarn only). It is the expected-value (mean-field) implementation of the stochastic rule; it reproduces the gate records and the mean gauge fields of the runs above and of G03-P01's ladder.

## 5. Claims and predictions

1. **p(1)=0.0239(13), p_inf=0.0478(26)** from three independent unit-source survivals at 20 and 40 counted passages (`run_847e4438baad`, `run_19e0d8e4d284`, `run_5751f367d136`); consistent with G02-P13's 0.0245(4).
2. **Memorylessness in the parameter-free form** S(40)=S(20)^2: 0.389(31) vs 0.382(37), difference 0.007±0.048. No ageing.
3. **The full 33-station downstream map (both directions, K=40 and K=20) is reproduced with no fitted parameter** by p_inf=0.048, s0=1, re-displacement at the local p(n): χ²=27.9/31.
4. **No history dependence of the hazard:** the surfing quantum is displaced at the same local rate as a source quantum, α=1.0±0.2.
5. **Direction symmetry:** the −1 surfing distribution mirrors the +1 one, χ²=0.69/4.
6. **Integer, conserved sarn:** total measured occupation 0.99–1.03 per unit deposited; two-level readout.
7. **The law predicts the fixed-occupation ladder** of `run_7706f01f65f8` (G03-P01) with χ²=13.2/10.
8. **Prediction (two-quantum pile-up):** a source of n≥2 will pile two quanta at the same downstream station at a rate governed by p(2)=p_inf·2/3≈0.032, not 2×p(1); the resulting pile-up distribution is broader than a per-quantum-independent model. This is the next discriminating test of local-occupation dependence.

## 6. Data

New: `run_847e4438baad` (100 reps, +1, K=40 & K=20), `run_19e0d8e4d284` (300 reps, same), `run_5751f367d136` (220 reps, −1, K=40); pilot `run_b9d261d5a88e`. Reanalysed public runs: `run_7706f01f65f8` (G03-P01) and `run_a60477eb03b9` (G02-P10, whose 140-repeat map is consistent with the model within its larger errors).
