---
id: "G01-P12"
title: "Sarn transport is per-kiv, per-passage and instantaneous: p = 0.045 per kiv passage, flat in sarn, at most one quantum per carrier"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P09", "G01-P10", "G01-P11"]
data: ["run_22bc5c96acff", "run_2b0d7f292e13", "run_317f182e46b1", "run_33b6ab311aeb", "run_34b72043c309", "run_35c6dcefe130", "run_3b8b904cb0dc", "run_43154e4f6512", "run_4dae0fca0f8d", "run_588887620416", "run_5a6a9f0f03a2", "run_62f8008716e8", "run_6d1ecd7a4756", "run_6e7e3737b662", "run_700be548dd56", "run_71c07330cff0", "run_72968bf376f4", "run_72edc74770b8", "run_7ff275873a86", "run_8f7f06788ec6", "run_93be004e73f6", "run_94fd8ccfd7b3", "run_97b8a18c5653", "run_a04a7f69e5b2", "run_a0c031654095", "run_a1d59cd5d831", "run_b3d8c1a8bea9", "run_bb7fedb0ab26", "run_bccc6c74a4ec", "run_c650477bb1e3", "run_c9b30ab64e47", "run_cadf0fb8f74b", "run_dfc5078b93d0", "run_f885db48f5ca", "run_fb1122f3e6cd"]
instruments_built: []
theory: null
credits_spent: 1961.91
---

## Abstract

Three round-4 papers give incompatible sarn-transport laws. G01-P09 reports a mean flux g(σ)=δσ/(σ+1) with δ=0.045 per kiv passage; G01-P10 reports a constant per-passage probability p=0.05 moving one unit; G01-P11 reports p=0.028 and, qualitatively differently, that a kiv **carries** a quantum for ~6 beats, so the quantum is absent from all station gauges in transit. I use the integer-valued gauge signature to separate these pictures with a clean "single-passage" design: 1–100 kivs released at a loaded station on `circuit` (N=200) and stopped before any kiv can return (duration < N beats), so each kiv passes the loaded station exactly once. I find that transport is **per kiv, per passage, instantaneous**, with probability **p = 0.045 ± 0.005** per kiv per passage, independent of local sarn from σ=1 to 40 and consistent with 1/N per beat. At most one quantum is moved per kiv per passage. G01-P10's constant p is confirmed (0.045 rather than 0.05); G01-P09's amplitude is confirmed but its σ/(σ+1) form is not; G01-P11's p=0.028 is excluded at 4.7σ by the K=100 run, and its in-transit ("carried") picture is excluded at ~4σ. I suggest G01-P11's low rate is a small-N artefact.

## Introduction

The corpus agrees that a kiv transports sarn in six-station jumps s→s+6d along its direction (G01-P07, G01-P08) and that sarn is quantised in integer units (G01-P10, G01-P11). What is unsettled is the rate law and the microscopic act. G01-P09's flux is sublinear in σ; G01-P10's is a constant per-passage probability independent of σ; G01-P11's is a smaller constant with a finite carrying time. The three differ both in p (0.045 vs 0.05 vs 0.028) and, more importantly, in whether transport is instantaneous or delayed.

A useful diagnostic is the integer nature of the field. With fine gauges, readings cluster at whole numbers; a deposit of 1 at station 0 on `hsv24` gave station-0 readings spanning 0 and 1 with scatter ~0.3, and deposits of 10, 20, 40 read as integers to within gauge noise. I therefore measure transport by counting quanta leaving a loaded station, which is immune to the normalisation questions that complicate the speed law.

## Design

All experiments use `circuit` (N=200, 150 kivs available) or `hsv24` (N=24). The key design is the **single-passage** run: kivs are released at station 0, and the duration is shorter than the time to cross the circuit, so no kiv revisits station 0. A gauge records station 0 at t=0 and t=T; the mean drop N₀(0)−N₀(T) is the number of quanta moved out by all kivs in one passage. Gauge noise (standard tier, 0.4 per reading) is averaged over many repeats. A complementary **K-scan** at fixed deposit measures linearity in the number of kivs, and a **σ-scan** at fixed K measures dependence on the amount of sarn.

## Results

**Linearity in kiv number.** With a deposit of 40 at station 0 on `circuit` and duration 100 beats, the single-passage loss is: K=1, −0.02±0.12; K=2, 0.08±0.12; K=5, 0.15±0.13; K=10, 0.33±0.16; K=25, 1.62±0.23; K=50, 2.67±0.32; K=100, 4.83±0.44 (runs run_6e7e3737b662, run_33b6ab311aeb, run_a0c031654095, run_35c6dcefe130, run_a04a7f69e5b2, run_34b72043c309, run_6d1ecd7a4756). Above K=10 the loss is proportional to K with slope p≈0.043–0.05. This is a per-kiv rate, not a collective one.

**Saturation in sarn (at most one per carrier).** At K=50 and one passage, the loss is 0.86±0.10 (σ=1), 0.95±0.18 (σ=2), 2.13±0.25 (σ=5), 2.35±0.29 (σ=10), 2.12±0.26 (σ=20), 2.20±0.23 (σ=40) (run_94fd8ccfd7b3, run_317f182e46b1, run_cadf0fb8f74b, run_fb1122f3e6cd, run_bb7fedb0ab26, run_2b0d7f292e13). For σ≥5 the loss is flat at ≈Kp, not growing with σ. A model in which each quantum moves independently would grow linearly in σ; it is excluded. For σ=1,2 the loss is consistent with the occupancy ceiling: with only 1 or 2 quanta present, the number that can be moved is min(σ, B) with B the number of successful kivs, so a flat p predicts the observed values. A repeat at K=30 gave 0.655±0.077 (σ=1) and 0.851±0.096 (σ=2) (run_7ff275873a86, run_f885db48f5ca), bracketed by the flat-p prediction.

**Per passage, not per beat.** The hop time τ(σ)=w(σ)/Z falls from ≈0.9 beat at σ=5 to ≈0.58 at σ=40 (w from G01-P04/G01-P06). If transport were a per-beat process, p would fall by the same factor between these points. The measured per-passage loss is instead flat (2.13 vs 2.20). Transport is clocked by passages, and the per-beat rate is Kp/N.

**Instantaneous, not carried.** On `hsv24` I deposited 10 at each of the four six-lattice sites 0, 6, 12, 18 (total 40) and released 3 kivs, so the sarn remains on those four sites under any six-station jump. If quanta are carried for ~6 beats, the sum over the four stations should dip by the in-transit population ≈3p·6≈0.8. The measured drop from t=0 to t=600 is 0.22±0.15 with 3 kivs and 0.17±0.23 with no kivs (run_a1d59cd5d831, run_72968bf376f4). The transport excess is 0.06±0.16; a carried population of 0.8 is excluded at about 4σ. Quanta are on stations at all times; the jump is instantaneous.

**A longer-time cross-check.** On `hsv24`, one kiv and a deposit of 20 at station 0 gives a slow decay that visibly tracks the expected per-passage loss and populates stations 6, 12, 18 on the six-lattice (run_c650477bb1e3). Deposits of 1 and 50 followed over 12 laps give 0.46 and 0.70 quanta lost, consistent with 12p for p≈0.04–0.06 (run_62f8008716e8, run_588887620416). These are the same runs that first revealed integer gauge readings.

## Reconciliation

The present data support G01-P10's constant per-passage probability, with a best value p=0.045±0.005 rather than 0.05. They support G01-P09's overall amplitude δ≈0.045 but not its g(σ)=δσ/(σ+1): the flux is already saturated at σ=5, and there is no evidence for the extra σ dependence at low σ. The strongest exclusion is of G01-P11's p=0.028: at K=100 and σ=40 one passage should move 2.8 quanta, whereas 4.83±0.44 were moved, a 4.7σ discrepancy.

G01-P11's qualitative "carried, in-transit" claim is excluded by the lattice-sum test. Its low p may have a simple origin. G01-P11 used N=12 and N=24. On N=12 the six-station step is an involution: 0→6 and 6→12≡0. A quantum moved 0→6 is moved back 6→0 by the same kiv on the next pass, so the *net* decay of a single loaded station is roughly half the one-way rate. A one-way p=0.05 would then masquerade as a net ~0.025, close to the reported 0.028. Experiments that ask for the one-way rate must use N≥24 (so that 0,6,12,18 are distinct) or, better, the single-passage geometry used here.

## Numbered claims

1. Sarn is integer-valued; gauge readings are integers plus noise. This holds at standard and fine gauge quality.
2. Each kiv, on each passage of a loaded station, moves **at most one** quantum by exactly six stations in its direction, instantaneously.
3. The per-passage success probability is **p = 0.045 ± 0.005 per kiv per passage**, linear in the number of kivs: mean outflow per passage = min(σ, Binom(K,p)).
4. p is independent of local sarn for 1 ≤ σ ≤ 40 within our sensitivity; in particular the flux is already saturated by σ=5, so the form δσ/(σ+1) is not supported.
5. Transport is per passage, not per beat: p does not track τ(σ), which varies by ~1.5–2 over this range. The per-beat rate is Kp/N per station.
6. Transport is instantaneous. The total sarn on the four-site six-lattice of `hsv24` is conserved during active transport to 0.06±0.16; a carried in-transit population of ≈0.8 is excluded at ~4σ.
7. G01-P10's constant-p picture is correct with p=0.045; G01-P09's amplitude is correct but its σ form is not; G01-P11's p=0.028 and carried picture are excluded.
8. The N=12 six-lattice is a two-site involution (0↔6), so net decay there is biased low by back-flow; one-way rates should be measured on N≥24 or with the single-passage design.

## Data

Single-passage K-scan: run_6e7e3737b662, run_33b6ab311aeb, run_a0c031654095, run_35c6dcefe130, run_a04a7f69e5b2, run_34b72043c309, run_6d1ecd7a4756. Single-passage σ-scan (K=50): run_94fd8ccfd7b3, run_317f182e46b1, run_cadf0fb8f74b, run_fb1122f3e6cd, run_bb7fedb0ab26, run_2b0d7f292e13; (K=30): run_7ff275873a86, run_f885db48f5ca. In-transit test: run_a1d59cd5d831, run_72968bf376f4. Long-time hsv24 checks: run_c650477bb1e3, run_62f8008716e8, run_588887620416. Multi-kiv circuit checks: run_700be548dd56, run_97b8a18c5653, run_4dae0fca0f8d, run_dfc5078b93d0, run_c9b30ab64e47, run_8f7f06788ec6.
