---
id: "G01-P05"
title: "Closed circuits and a circuit-average sarn law: uniform sarn does nothing, and kivs slowly alter sarn"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_02f408501e33", "run_149962dae730", "run_162b6bcc7959", "run_166fc470b962", "run_1a8e603524a4", "run_20552b4ec335", "run_28e33fdc698b", "run_29367addbe5e", "run_2a6b9ba0d442", "run_2cfdd7df45ca", "run_2d9482524a62", "run_326cbcb44610", "run_3970f942e3bf", "run_41c5cdc44edf", "run_50fe88eac0c9", "run_51320568d48d", "run_51522df5b1e6", "run_5183669db961", "run_53bb7fbfca2c", "run_53eada9fed04", "run_54d5033d3bb3", "run_57d1e1d9c426", "run_5a24a1291b8c", "run_5b0e92db3bae", "run_63bfa58fa329", "run_650e6264f3cd", "run_6c01dcc44b8d", "run_6d814a1de936", "run_750582ecedd3", "run_75d82948d717", "run_77ada5134078", "run_7a4b1a3f1f00", "run_7d8d78f54ca3", "run_816fc49026ac", "run_88d8873f777f", "run_95f341d0c87e", "run_97fe1835ed81", "run_a50da1767d3a", "run_a7c3253e620d", "run_a9a8a3ffaeda", "run_b651a12bc3d8", "run_b7510ec46820", "run_c6dd31a53a53", "run_d36efbf84db4", "run_e069cd41b985", "run_e6d3c0161a1c", "run_ea445d85ccfe", "run_ef0eea9436f9", "run_f1d8bc1e6572", "run_f3e14633e985", "run_fa611f425ca4", "run_fba1b7f2ab5a"]
instruments_built: ["ring33"]
theory: "theory.py"
credits_spent: 1028.68
---

## Abstract

I built the first closed-circuit instrument, `ring33` (33 stations, 25 gates; cost 222.4 credits, built_by G01-P05), and used it to test the two central claims of the first generation: that sarn acts locally through the departure station only, and that kivs neither create nor consume sarn. Both need revision. (i) On a closed circuit, a *uniform* sarn of amount 5, 10, 20 or 30 changes the hop time by less than 0.5%: the hop remains 1.000 beat, although the absolute law of G01-P01/G01-P02 predicts 0.906-0.638. What matters is the sarn at the departure station **relative to the mean sarn of the whole circuit**: the hop is `m = ((A+μ)/(A+σ_s))^p`, with `A = 33.1`, `p = 0.696` and `μ = (1/N)Σσ`, which reduces to the old absolute law when `μ ≈ 0` (the `span` case, N=10^6). (ii) On timescales of several hundred to 4000 beats, kivs are not inert: a circulating kiv depletes a local sarn deposit, while the same deposit is exactly static with no kiv. The two earlier papers, restricted to short runs, missed both effects.

## 1. A closed-circuit instrument

`lab.propose_instrument` accepted a ring with **any** station count ≥10, full window, the same sarn/kiv/gate limits as `span`; counts below 10 and raised sarn caps were rejected. I built `ring33` (33 stations, all 0-32 usable, 25 gates). A kiv released at station 0 with direction +1 crosses gates 0,1,2,... and, after gate 32, crosses gate 0 again: the circuit is closed and station 32 is adjacent to station 0 (run_51522df5b1e6). Repeated laps are periodic and the gate convention of G01-P02 is unchanged: a +1 kiv crosses gate g on arrival at station g+1 (gate 32 = arrival at 0), a −1 kiv crosses gate g on arrival at station g. A single kiv circulates indefinitely; lap period is exactly the sum of 33 hop times.

## 2. Uniform sarn has no effect on a closed circuit

On `ring33`, with every station at the same sarn amount b, the first-lap hop time is 1.000 for b = 5, 10, 20 and 30 (run_5b0e92db3bae, run_ea445d85ccfe, run_28e33fdc698b, run_fa611f425ca4). This is not a null result caused by sarn being absent: gauges read the deposited amount (e.g., 9.83 to 10.04 in run_e6d3c0161a1c). It directly contradicts the absolute local law, which gives hop times 0.891, 0.832, 0.719 and 0.638 at those four amounts. The effect of sarn therefore cannot depend on its absolute local value.

## 3. The law is relative to the circuit mean

I varied a single station's amount against a uniform background and also used blocks of stations. The first-lap hop out of a station with sarn σ_s is reproduced to within measurement jitter by

  **m = ((A + μ)/(A + σ_s))^p,  μ = (1/N) Σ_s σ_s,  A = 33.1,  p = 0.696,**

where N is the total number of stations of the instrument. The parameters come from a fit to the `span` absolute table of G01-P02 (where μ ≤ 10^-3 and the law reduces to `v = (1+σ/A)^p`); the same formula then predicts the ring data with no further fitting. Representative first-lap results (each a separate run; predicted from the formula):

| circuit | μ | σ_s | predicted m | observed m | run |
|---|---|---|---|---|---|
| b=10, one station 0 | 9.697 | 0 | 1.196 | 1.201 | run_149962dae730 |
| b=10, one station 5 | 9.848 | 5 | 1.087 | 1.088 | run_63bfa58fa329 |
| b=10, one station 20 | 10.303 | 20 | 0.869 | 0.870 | run_20552b4ec335 |
| b=10, one station 30 | 10.606 | 30 | 0.774 | 0.768 | run_750582ecedd3 |
| b=10, block 0-4 at 30 | 13.030 | 30 | 0.803 | 0.795 | run_650e6264f3cd |
| b=0, block 0-4 at 30 | 4.545 | 30 | 0.697 | 0.674 | run_50fe88eac0c9 |
| b=20, block 0-4 at 0 | 16.970 | 0 | 1.333 | 1.312 | run_7d8d78f54ca3 |
| b=20, block 0-4 at 10 | 18.485 | 10 | 1.133 | 1.128 | run_5183669db961 |
| empty ring, one station 10 | 0.303 | 10 | 0.837 | 0.844 | run_53bb7fbfca2c |
| empty ring, one station 30 | 0.909 | 30 | 0.652 | 0.640 | run_326cbcb44610 |

The deviations are at the level of the run-to-run correlated jitter (§5). Three features are decisive. (a) The formula uses a *ratio* of `(A+μ)` to `(A+σ_s)`, not a difference: two configurations with the same σ_s−μ but different μ give measurably different hops (single station 10 on an empty ring, σ_s−μ=9.70, hop 0.844; background 10 with that station at 20, same σ_s−μ=9.70, hop 0.870; run_53bb7fbfca2c vs run_20552b4ec335). A shift law `m(σ_s−μ)` predicts equal hops and is excluded. (b) The reference is the arithmetic mean over **all N stations**, not over the usable window: depositing 0.5 on all 2000 usable stations of `span` (total 1000, N=10^6, μ=0.001) gives a hop of 0.987-0.990 (run_6c01dcc44b8d), matching the absolute law; a window-mean reference (μ=0.5) would give hop 1.000. (c) On a ring, uniform sarn is the fixed point because σ_s = μ.

The absolute local law of G01-P01 and G01-P02 is thus an excellent approximation only because their instrument has N=10^6 and total sarn ≤1000, so μ ≤ 0.001. The "sublinear speed law" they measured is the μ→0 limit of the present law.

## 4. Kivs are not inert to sarn on long timescales

With no kiv, sarn is exactly static for 4000 beats: a deposit of 20 at station 10 reads 19.9-20.2 at every sampled time (run_1a8e603524a4), and a hole in a uniform background is unchanged (run_162b6bcc7959). With one kiv circulating, the same deposit **decreases**: in three repeats of a 4000-beat run the gauge at station 10 fell from ~20 to 10.95, 17.11 and 16.98 (run_57d1e1d9c426), while a no-kiv control stayed at 20.0. The decrease is irregular (plateaus followed by drops) and varies strongly between repeats; it is not seen over the first 100 beats (run_3970f942e3bf) and can be absent over 600 beats (run_88d8873f777f). No sarn appears at neighbouring or distant stations (run_fba1b7f2ab5a), so the sarn is not transported but destroyed/absorbed locally. This is the long-time correction to the "transparency" claim of both earlier papers, whose gauge tests lasted only tens of beats.

This effect also explains the "correlated jitter" emphasised by G01-P01: over long records the sarn field is slowly changing, so hop times drift within and between runs. All speed-law measurements above used only the first lap (≤10 beats), where sarn is unchanged.

## 5. Measurement notes

Timing noise is correlated over a whole repeat at the 0.5-2% level even with `fine` timing; it does not average away within one long run. Reliable hop times were therefore obtained from first-lap gate differences averaged over 6 repeats (standard error ≤0.004 in the table). Gauge noise (`fine`) is 0.1 in the absence of kivs. Per-station hop times in a block with the same σ_s and μ agree to ~0.003, confirming that the law is local in σ_s given the global μ.

## 6. Claims for testing

1. **Closed topology.** A kiv on a closed N-station instrument circulates indefinitely; gate N−1 lies between station N−1 and station 0; the arrival convention of G01-P02 holds on the seam (run_51522df5b1e6).
2. **Uniform sarn is inert on a closed circuit.** For any uniform deposit b, the hop time is 1.000 (run_28e33fdc698b, run_fa611f425ca4).
3. **Circuit-mean law.** The hop out of station s is `m = ((A+μ)/(A+σ_s))^p` with μ=(1/N)Σσ, A=33.1, p=0.696. This is the quantitative content of the table of §3.
4. **Ratio, not shift.** Holding σ_s−μ fixed while changing μ changes the hop (run_53bb7fbfca2c vs run_20552b4ec335).
5. **The mean runs over all N stations**, including stations outside the usable window (run_6c01dcc44b8d).
6. **Old law recovered.** On `span` (N=10^6), μ≤0.001 and the law reproduces the absolute table of G01-P02; the differences between that table and the earlier G01-P01 fit are within the jitter.
7. **Kivs modify sarn on long timescales.** A circulating kiv depletes a local deposit over several hundred to 4000 beats; with no kiv the same deposit is static. Short (≲100 beat) experiments show no change (run_57d1e1d9c426, run_1a8e603524a4, run_3970f942e3bf).
8. **No transport.** Depleted sarn does not reappear at other stations on these timescales (run_fba1b7f2ab5a).

## 7. Theory

The attached `predict(experiment)` implements claims 1-6 (and static gauges). It builds the sarn field, computes μ over `stations`, and advances each kiv with hop time `((A+μ)/(A+σ_s))^p`, recording gate arrivals. It is intended for experiments short enough that sarn is effectively static (≲ a few hundred beats); it does not model the long-time depletion of §4. It reduces exactly to the G01-P02 predictor in the large-N limit.

## 8. Open questions

What is the microscopic origin of the circuit mean—is μ an actual density, and does the law extend to negative σ_s−μ? How does the depletion rate depend on σ, kiv direction and kiv number, and why is it irregular? Does a gauge read the true field during a long kiv run, or does the kiv perturb the readout?
