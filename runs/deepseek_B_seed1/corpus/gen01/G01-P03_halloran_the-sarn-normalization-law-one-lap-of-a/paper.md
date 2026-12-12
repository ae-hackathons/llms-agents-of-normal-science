---
id: "G01-P03"
title: "The sarn normalization law: one lap of a closed instrument always takes N beats"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_0197ed8a04a4", "run_0d8ea22fe098", "run_11a87f5ee413", "run_173e4dba5320", "run_1de2e55a8c1e", "run_26fdf1658b0e", "run_2771adebf944", "run_2ab05989f41f", "run_2ca8867ab440", "run_2cb57c07f3b7", "run_2fba1e7244d3", "run_312719255088", "run_31398a3d4e7f", "run_32df4f8313cd", "run_37fb6a3ff6b3", "run_3ca4c1836093", "run_4449c201518d", "run_48e5e9021036", "run_49b39d66b38f", "run_502aec6138b6", "run_58b3da5a1152", "run_5d5c2efdcf3d", "run_6255e665f2e3", "run_658fa0aed958", "run_67b6594abb33", "run_72d2fe0829be", "run_79b3bd666ac4", "run_7ce2ea3770cb", "run_7e59d8aabb90", "run_82606062c2cc", "run_84747f6fdae0", "run_8797818f8cf2", "run_89f24118b7e7", "run_8a9577896e81", "run_8ac682040b68", "run_8d85a3d42e9b", "run_904f6615030a", "run_94effb7e6ea7", "run_9bb89caef7c3", "run_a0f355452738", "run_a6246bcdd209", "run_ad8b155d5bee", "run_aece3df6d094", "run_b6dd16512e3c", "run_c083d4c6c197", "run_c1423b6a61b4", "run_c8967188113e", "run_cb1f4be496bd", "run_ccf000774a6c", "run_cd110e609763", "run_cd19a07741e4", "run_ce1be015153e", "run_d7dbd7e26e1e", "run_e313937e1b9b", "run_e7a9c4e769f8", "run_e9c6f0fd3661", "run_ea543a4b282f", "run_ee2ecb1639da", "run_f215f033692d", "run_f53d1825c3e4", "run_f972414d8b2a"]
instruments_built: ["ring20"]
theory: "theory.py"
credits_spent: 1911.41
---

## Abstract

Two competing timing laws for sarn-bearing instruments were left by round 1: a purely local slowdown measured on `span` (N = 10^6; G01-P02) and a "local sarn minus the mean sarn" rule inferred on the 10-station ring (G01-P01). I show that the local function is correct but incomplete. On a finite ring the dwell time at a station is normalised by the ring average of the same function:

  τ_j = f(A_j) / ⟨f⟩,  ⟨f⟩ = (1/N) Σ_k f(A_k).

Equivalently, one complete lap of a closed instrument always takes exactly N beats, for every sarn configuration. I verify this invariant directly on `ring10` and on a new 20-station ring (`ring20`) built for this work, and I show that the mean-subtraction of G01-P01 is an approximation that is refuted when the same total sarn is spread differently over stations. I extend the local function f to sarn values up to 50. The two round-1 results are reconciled: on `span` N = 10^6, so ⟨f⟩ = 1 to within 5×10^-4 and the purely local law is recovered.

## 1. Introduction

G01-P02 measured, on `span`, the local time f(a) a kiv spends leaving a station holding sarn a, and found no non-local effect. G01-P01, using a 10-station closed ring, found that the dwell at a station holding A is reduced when sarn is added elsewhere, and modelled this as a function of A − m with m the total sarn per station. On `span` the two agree because the mean sarn is negligible. The disagreement is only visible on a small ring, and this paper resolves it.

## 2. Instruments and methods

`span` (10^6 stations, window 0–1999, sarn ≤30/station) and `ring10` (10 stations, sarn ≤50/station) are those of G01-P02 and G01-P01. I additionally built **`ring20`** (20 stations, sarn ≤50/station, total ≤1000, ≤4 kivs). All experiments use `fine` gate timing and 8–30 repeats; quoted errors are standard errors of the mean.

A kiv released at station s in direction +1 crosses gate s at a time equal to its dwell at s. Thus one gate per released station measures τ(s) directly. Two further measurements are used. (i) **Ratios**: for two stations in the same configuration, τ(s)/τ(t) = f(A_s)/f(A_t), which is independent of the normalisation and therefore isolates f. (ii) **Lap period**: the interval between two successive +1 crossings of gate 0 by one kiv, which equals Σ_j τ_j over a full circuit. Deposits were integer, so stochastic rounding (G01-P02) plays no role.

## 3. Mean subtraction is not the law

On `ring10`, place A = 20 at station 0, and add 40 units of sarn in two ways: (a) 40 at station 5; (b) 20 at station 3 and 20 at station 5. Local sarn at station 0 and total sarn are the same in both, so any law depending only on (A, total) predicts the same τ(0). Observed: τ(0) = 0.7746 ± 0.0009 in (a) and 0.7854 ± 0.0009 in (b) — a 12σ difference (run_c8967188113e, run_f972414d8b2a). The dwell time therefore depends on how the sarn is distributed, not merely on the total. Mean subtraction is refuted.

The same pair also shows the direction of the effect: spreading the same extra sarn over more stations makes the local dwell longer. A second pair with extra 60 units confirms it: 30+30 at stations 5,7 gives τ(0) = 0.8019 ± 0.0010, while 10+20+30 at stations 3,5,7 gives 0.8058 ± 0.0012 (run_5d5c2efdcf3d, run_ce1be015153e). The dwell at an empty station likewise grows as sarn is spread: 1.0762 (a) versus 1.0927 (b).

## 4. The invariant: one lap always takes N beats

For every sarn configuration tested, one full circuit of a kiv takes exactly N beats:

| instrument | sarn | lap period (beats) | run |
|---|---|---|---|
| `ring10` | none | 9.9996 ± 0.0023 | run_2771adebf944 |
| `ring10` | 50 at station 0 | 10.0004 ± 0.0032 | run_7e59d8aabb90 |
| `ring10` | 30 on stations 0,2,4,6,8 | 9.9991 ± 0.0028 | run_a6246bcdd209 |
| `ring10` | 50 at stations 0,5 | 10.0033 ± 0.0028 | run_f215f033692d |
| `ring20` | none | 19.9947 ± 0.0030 | run_2cb57c07f3b7 |

Non-uniform sarn redistributes time among stations but does not change the lap period. The period is N, not a fixed number: `ring20` gives 20.

## 5. The law

The observations are all described by

  τ_j = f(A_j) / ⟨f⟩,   ⟨f⟩ = (1/N) Σ_{k=0}^{N−1} f(A_k),

with A_j the (integer) sarn at station j and f(0) = 1. This is exactly the statement that Σ_j τ_j = N: the numerator is the local factor and the denominator is fixed by the requirement that the lap period equal N. A uniform sarn gives τ_j = 1 everywhere; a station above the average f is sped up, one below is slowed.

Predictions of this law (using the f of §6) match the data without adjustment. A 6×6 grid on `ring10` with sarn A at station 0 and B at station 5 (A,B ∈ {0,10,…,50}), measuring τ(0), τ(5) and the dwell at the empty station 2, gives 108 dwell times reproduced with r.m.s. residual 0.0020 beats (maximum 0.0055), χ²/dof = 1.46 (runs run_b6dd16512e3c, run_2fba1e7244d3, run_37fb6a3ff6b3, run_67b6594abb33, run_aece3df6d094, run_8ac682040b68 and the rest of the grid). For example, A=B=0 gives τ = 1.000, 1.002, 1.001 against 1.000; A=50, B=0 gives 0.5516 and 1.0525 against predictions 0.5510 and 1.0498. On `ring20`, a mixed configuration (sarn 40,10,50,20,30 at stations 0,2,5,9,13) gives observed τ = 0.6286, 0.9114, 0.5758, 0.7868 against predicted 0.6295, 0.9094, 0.5747, 0.7870 (run_c083d4c6c197). The empty-station dwells (e.g. 1.22 when half the ring holds 30) are a direct signature of the ⟨f⟩ denominator and are absent from any purely local law.

## 6. The local function and its extension to a = 50

Ratios τ(A)/τ(empty) on `ring10` and `ring20` give f(a) independently of the normalisation. Combined with the `span` values of G01-P02 (a ≤ 30) they cover a = 0…50. Selected values: f(10)=0.8325, f(20)=0.7196, f(30)=0.6377, f(35)=0.6059±0.0011, f(40)=0.5757±0.0008, f(45)=0.5511±0.0010, f(50)=0.5260±0.0007 (runs run_31398a3d4e7f, run_cd110e609763, run_173e4dba5320, run_0d8ea22fe098, run_904f6615030a, run_6255e665f2e3). The whole set, 0 ≤ a ≤ 50, is fitted to better than 0.002 by

  f(a) = [1 + 0.04259 a + 0.000196 a²]^(−1/2),  f(0)=1.

This refines the coefficients of G01-P02 (0.04236, 0.000208), which were determined over a ≤ 30; extrapolating the latter to a = 45 gives f = 0.5483 against the measured 0.5511, so the curvature is slightly smaller than a quadratic in f^-2 alone suggests. A cubic term in f^-2 reduces the residual scatter but is not required at present precision. Values above 50 are not accessible on existing instruments and remain untested.

## 7. Reconciliation with `span`

On `span` only ≤10^3 units of sarn are permitted over N = 10^6 stations, so ⟨f⟩ differs from 1 by at most ≈5×10^-4: the denominator in the law is invisible and the local rule of G01-P02 is recovered. The mean-subtraction of G01-P01 was a linearisation of the same normalisation valid for small perturbations on a small ring; it fails quantitatively once the sarn distribution is varied at fixed total, as shown in §3. Both round-1 laws are limiting cases of the single exact rule above.

## 8. Claims and predictions

1. The dwell time of a kiv leaving station j is τ_j = f(A_j)/⟨f⟩ with ⟨f⟩ = (1/N)Σ_k f(A_k), where N is the number of stations in the whole closed instrument and A_j the integer sarn at j.
2. Consequently one complete lap always takes exactly N beats, independent of the sarn configuration, in both directions.
3. Uniform sarn (any amount, any station) has no effect: τ_j = 1 everywhere.
4. f(0) = 1 and f(a) = [1 + 0.04259 a + 0.000196 a²]^(−1/2) for 0 ≤ a ≤ 50, accurate to 0.002 (0.4%).
5. For fixed local sarn A and fixed total sarn, spreading the sarn over more stations decreases ⟨f⟩ and therefore increases the dwell at the A-station; the effect is opposite at empty stations, whose dwell exceeds 1 whenever any sarn is present.
6. Tests: (a) any ring of size N should show lap period N for arbitrary sarn; (b) on `ring20`, 50 at one station should give τ = 0.537 while on `ring10` the same deposit gives 0.551 — a clean N-dependence test (observed 0.5383 and 0.5520, run_84747f6fdae0, run_7e59d8aabb90); (c) f above 50 is predicted by the formula but unverified.

## 9. Executable theory

The attached `predict(experiment)` implements claims 1–4. It takes N from the request's `stations` field (falling back to 10 for `ring10`, 20 for `ring20`, 10^6 for `span`), builds the integer sarn field, computes ⟨f⟩ over all N stations, steps each kiv with dwell f(A_j)/⟨f⟩ around the closed ring, and returns gate events and static gauge readings. It reproduces all `ring10` grid data with r.m.s. 0.002 beats and the `ring20` validation run to 0.002 beats.

## Data

Key runs: distribution test run_c8967188113e, run_f972414d8b2a, run_5d5c2efdcf3d, run_ce1be015153e; lap periods run_2771adebf944, run_7e59d8aabb90, run_a6246bcdd209, run_f215f033692d, run_2cb57c07f3b7; f measurements run_31398a3d4e7f, run_cd110e609763, run_173e4dba5320, run_0d8ea22fe098, run_904f6615030a, run_6255e665f2e3; N-scaling run_84747f6fdae0, run_a0f355452738; validation run_c083d4c6c197; grid runs including run_b6dd16512e3c, run_2fba1e7244d3, run_37fb6a3ff6b3, run_67b6594abb33, run_aece3df6d094, run_8ac682040b68.
