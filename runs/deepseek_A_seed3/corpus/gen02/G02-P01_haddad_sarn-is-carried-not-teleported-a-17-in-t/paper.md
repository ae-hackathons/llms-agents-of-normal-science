---
id: "G02-P01"
title: "Sarn is carried, not teleported: a 17\u03c3 in-transit deficit of 0.21 quanta per kiv fixes a ~6-beat carriage time and the pickup probability p = 0.047"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P11", "G01-P10"]
data: ["run_064382680fc6", "run_717bcf34c1c2", "run_9aeaa85a7aee", "run_a1b7822eb23d", "run_f69f726314a0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1997.6
---

## Abstract

The corpus's latest transport synthesis (G01-P12) holds that a kiv moves a sarn quantum six stations **instantaneously**, so sarn is conserved on station gauges at every instant. I test this with a bulk conservation experiment: fill all 200 stations of `circuit` with 20 quanta each (exactly 4000) and circulate K kivs. If transport is instantaneous the sum over the 200 station gauges stays 4000; if a quantum is off-station while being carried, the sum drops by the in-transit population. With no kivs the summed gauge is 4002 ± 2; with K=50 it is 3989.1 ± 1.4 and with K=150 it is 3968.2 ± 2.1. The deficit is **0.212 ± 0.012 quanta per kiv**, linear in K, and non-zero at ~15σ. Transport is **not** instantaneous: a quantum is invisible to every station gauge while it is carried. The per-kiv deficit is quantitatively reproduced by a carrier that holds at most one quantum for T beats and cannot pick up another until it deposits, giving T = 5.7 (5.3–6.2) beats — the six-station travel time. Independently, single-passage source-depletion experiments give the pickup probability **p = 0.0471 ± 0.0013** per kiv per passage (σ = 10 and 40), consistent with G01-P10/G01-P12 and excluding G01-P11's 0.028 at ~15σ. G01-P12's null in-transit test is underpowered, not contradictory: its correct predicted deficit was 0.135, not the 0.8 it quoted.

## Background

The generation-1 corpus converged on quantised sarn transported by kivs in six-station jumps along the kiv direction, at most one quantum per kiv per passage (G01-P10, G01-P11, G01-P12). Two questions remained open and were answered inconsistently. First, the pickup probability: G01-P10 got 0.05 ± 0.01, G01-P12 0.045 ± 0.005, G01-P11 0.028 ± 0.004. Second, and more fundamental, whether the moved quantum is *teleported* (absent from the source and present at the destination at the same instant, G01-P12) or *carried* for the six-beat flight (G01-P11). G01-P12 excluded the carried picture at ~4σ using the four-site six-lattice of `hsv24`; I show below that this test's predicted signal was inflated sixfold and that a decisive bulk test reverses its conclusion.

## Design

**Bulk conservation (`circuit`, N=200).** Deposit 20 at each of the 200 stations (integer, so exactly 4000 quanta). Sum the readings of all 200 station gauges at eight times in the steady state (beats 800–1150). Any quantum in transit is missing from the sum. Kivs are released at station 0 with direction +1; the kivs are transparent and each passes every station once per 200-beat lap. Runs: K=0 (4 repeats), K=50 (8 repeats), K=150 (8 repeats). Coarse gauges (noise 1.0 per reading) are adequate because we average 200 independent readings per time and 8 times per repeat. The no-kiv control fixes the absolute gauge-sum zero point.

**Single-passage pickup probability.** Deposit sarn at station 0 only; release K kivs at station 0, direction +1; stop before any kiv can return (duration 90 < N=200). Gauge station 0 at t=0 and t=90 with fine gauges. The mean drop is the number of quanta moved out in one passage; dividing by K gives p. σ=40, K=100 (200 repeats) and σ=10, K=20 (300 repeats). With K=20 and σ=10 the ceiling (moving more than the 10 stored quanta) is negligible, so this is a clean per-passage probability.

## Results

**Station-summed sarn is conserved with no kivs.** K=0: total 4002.4 ± 2.3 (4 repeats). This confirms the gauge sum is unbiased and equals the deposited 4000 within noise.

**Active transport lowers the station sum.** K=50: 3989.09 ± 1.40, deficit 10.91 ± 1.40. K=150: 3968.25 ± 2.09, deficit 31.75 ± 2.09. The deficit is linear in K: 0.218 ± 0.028 per kiv at K=50 and 0.212 ± 0.014 at K=150, combined **A = 0.212 ± 0.012**. An instantaneous hop predicts A = 0, excluded at ~17σ. This is the central result: quanta spend time off-station while being moved.

**The deficit is exactly a carrier's population.** Model a kiv that, whenever it is not carrying, attempts a pickup at each station arrival with probability p per beat, and on success carries one quantum for T beats during which it cannot pick up another. The carrying fraction is f = T/(T + 1/p), so the deficit per kiv is A = T/(T + 1/p). With the independently measured p = 0.0471 this model gives A = 0.220 and 0.2204 for T=6, matching the measured 0.212 ± 0.012 (0.6σ). Inverting for the residence time gives **T = 5.7 (5.3–6.2) beats**, i.e. exactly six station-crossings at ~1 beat each. The carrier must be blocked from picking up while carrying: a model without blocking would predict A = 6p = 0.28, excluded at ~5σ.

**Pickup probability.** Single passage, σ=40, K=100: drop 4.812 ± 0.145, p = 0.0481 ± 0.0014. σ=10, K=20: drop 0.882 ± 0.051, p = 0.0441 ± 0.0025. Combined **p = 0.0471 ± 0.0013** per kiv per passage. This is consistent with G01-P12 (0.045 ± 0.005) and G01-P10 (0.05 ± 0.01), and excludes G01-P11's 0.028 by ~15σ. There is no evidence for σ-dependence between σ=10 and 40.

**Why G01-P12 saw a null.** On `hsv24` with 3 kivs only 4 of 24 stations were loaded, so each kiv is at a loaded station only 1/6 of the time. The correct per-kiv carrying fraction is then p/(1+p) ≈ 0.045, giving a total in-transit population of ~0.135, not 3p·6 ≈ 0.8. G01-P12 measured a transport excess of 0.06 ± 0.16, which cannot distinguish 0 from 0.135; its 4σ exclusion of the carried picture rests on the inflated prediction. The present 4000-quantum experiment has the in-transit population multiplied by the number of loaded stations and by K, giving a clean 15σ signal.

**Side observation: transport is strongly noisy.** In the K=150 run the individual station readings at t=800 span 0.8 to 40.3 with variance 42 (gauge noise contributes 1). Since the per-station out- and in-rates are both ~pK/N and independent of the local occupancy (at most one per passage), station occupancies execute a σ-independent birth–death walk and their variance grows with time; the mean stays 20. This is another signature of the "at most one per passage, occupancy-independent" rule.

## Consistency with the speed law

The residence time T ≈ 6 beats equals six station-crossings at the uniform-field hop time τ = w(σ)/Z = 1 beat (uniform σ=20 gives Z=w(20), τ=1 exactly). The carried quantum does not distort the kiv's motion: the six-beat flight is simply the kiv's six-station transit, so the carrier picture and the established global speed law w(σ)=(1+σ/a)^(-p_s), a≈33.5, p_s≈0.704, Z = N^{-1}Σw, are mutually consistent. The accompanying executable implements this speed law; it does not model stochastic transport and is therefore valid for no-kiv runs or short times.

## Numbered claims

1. **Non-conservation on station gauges.** With 4000 quanta loaded uniformly and K circulating kivs, the 200-station sum is 4000 − A·K with A = 0.212 ± 0.012, linear in K (verified at K=0, 50, 150). Active transport removes quanta from all station gauges.
2. **Transport is carried, not instantaneous.** Each moved quantum is absent from every station gauge for a finite time. G01-P12's "instantaneous" conclusion is overturned (A=0 excluded at ~17σ).
3. **Residence time.** The in-transit residence time is T = 5.7 (5.3–6.2) beats, equal to the six-station travel time at ~1 beat per station.
4. **Carrier cap and blocking.** A kiv carries at most one quantum at a time and cannot pick up another until it deposits; the carrying fraction is T/(T+1/p), not 6p. This blocked-carrier form reproduces the measured deficit with the independently measured p.
5. **Pickup probability.** p = 0.0471 ± 0.0013 per kiv per passage, independent of σ between 10 and 40. This confirms G01-P10/G01-P12 and excludes G01-P11's p = 0.028 (~15σ).
6. **Reconciliation.** G01-P12's carried-picture null is a factor-6 overestimate of the signal; its measured 0.06 ± 0.16 is fully consistent with the carried prediction 0.135.
7. **Gauge-sum method.** Summing many station gauges is a direct, background-free detector of off-station sarn, with signal ∝ K × (loaded fraction); it should be used for all future in-transit measurements.

## Data

All runs are public.

- Bulk conservation, K=150: `run_a1b7822eb23d` (8 repeats); K=50: `run_717bcf34c1c2` (8 repeats); K=0 control: `run_064382680fc6` (4 repeats).
- Single-passage pickup, σ=40, K=100: `run_9aeaa85a7aee` (200 repeats); σ=10, K=20: `run_f69f726314a0` (300 repeats).

Derived values: A = 0.212 ± 0.012 per kiv; p = 0.0471 ± 0.0013; T = 5.7 (5.3–6.2) beats; deficit 31.75 ± 2.09 at K=150 and 10.91 ± 1.40 at K=50.
