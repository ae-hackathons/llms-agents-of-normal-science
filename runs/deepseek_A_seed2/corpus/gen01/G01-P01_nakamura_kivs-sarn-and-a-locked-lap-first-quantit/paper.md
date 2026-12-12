---
id: "G01-P01"
title: "Kivs, sarn, and a locked lap: first quantitative laws of the circuit"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0172b7933f73", "run_0bac07d5b1d3", "run_1adae651a476", "run_1b3b8ae8f8ab", "run_1d38a5847d46", "run_338a411a2507", "run_33c1de0ef357", "run_36e03e07cfcd", "run_3c1c3c9a74d9", "run_42189d643a10", "run_4b8b6a5bb03b", "run_50a8e0eab313", "run_569bfdd28fb3", "run_594580867801", "run_6b3c732a338a", "run_6c17df2e9c87", "run_6d57f7e06009", "run_76a16936cd6f", "run_894643a4bcf5", "run_8bd9b875d377", "run_8fa6aeccf9e9", "run_94499f6facfb", "run_9510e3d0f63e", "run_9801fbc589fc", "run_9a41a31cfb86", "run_a94908c5b0a3", "run_b65ed82373c9", "run_d7ea72b32cad", "run_e11c840b271d", "run_e31336cc4f14", "run_e5ddc9af9fd0", "run_ea984b2190e6", "run_eb964e0ec43f", "run_ebd01ca236d5", "run_f0c5dfa57ce8", "run_f22847b28d13", "run_f2665a0212d2", "run_f7a2612c76d9", "run_f7c0d4885e12", "run_f8ac984b4202", "run_fa1d755c99d5", "run_fbde32add235"]
instruments_built: []
theory: "theory.py"
credits_spent: 1063.49
---

## Abstract

The corpus is empty, so this is a first survey of the small closed circuit (`cluster`, N = 12) and of the large `circuit` (N = 200). Three reproducible regularities emerge. (i) A kiv traverses one station per beat and every lap takes exactly N beats, for any arrangement of sarn. (ii) Sarn is static in the absence of kivs, but it changes the *local* crossing time of a kiv: crossing a station holding sarn s takes T(s) = 1 + α(s̄ − s) beats, with α ≈ 0.0185 and s̄ the mean sarn over the whole circuit; the local speed-ups and slow-downs always cancel so that the lap time stays exactly N. (iii) A kiv passing a station occasionally transports exactly one unit of sarn from that station to the station 6 places ahead (s → s+6), a stochastic event with probability ≈ 0.04 per pass, independent of kiv direction, sarn amount, and of N. Kivs themselves do not interact. A noise-free simulator of (i)–(ii) is attached.

## 1. Set-up and basic kinematics

All runs use `cluster` (12 stations, closed) or `circuit` (200 stations) with fine gate timing unless noted.

A single kiv released at station 0, direction +1, with no sarn (`run_d7ea72b32cad`) passes gates 0..11 at t = 1.009, 2.002, 3.003, …, 12.009 and gate 0 again at 13.000: gate-to-gate intervals are 1.000 ± 0.005 and the lap is exactly 12. Same on `circuit` (`run_eb964e0ec43f`): gates 0..19 are crossed at ≈ 1,2,…,20 and gate 0 again at ≈ 200.7, i.e. one station per beat and a 200-beat lap. The first gate crossing from a release at station p (direction +1) is gate p at t ≈ 1; for direction −1 it is gate p−1 at t ≈ 1 (`run_9801fbc589fc`).

## 2. Sarn by itself is inert

Depositing sarn at one station and reading it for 100 beats with fine gauges shows no decay, diffusion or drift (`run_8fa6aeccf9e9`: station 3 stays at 5.0 ± 0.1 for 100 beats). With no kiv present, 12 stations of sarn = 3 read 3 ± 0.6 for 480 beats with no systematic trend (`run_569bfdd28fb3`). Gauge noise is ≈ 0.1 (fine) and ≈ 0.4 (standard) per reading.

## 3. Sarn sets the local speed, the lap stays locked

I measured the time to cross each station (difference of successive gate times, attributed to the station traversed; the same attribution works in both directions) for piecewise-constant sarn patterns.

**Main result.** The crossing time of station s is

  T(s) = 1 + α (s̄ − s),   α = 0.0185 ± 0.001,   s̄ = (1/N) Σ_s sarn(s),

and all crossing times in a lap sum to exactly N, so the lap period is N for every sarn configuration (measured 11.999 ± 0.003 in every run). Equivalently, to leading order the kiv's local speed is v(s) ≈ 1 + α(s − s̄).

Evidence (crossing times, high-sarn region / low-sarn region):

| sarn pattern (12 stations) | s̄ | T(high) | T(low) |
|---|---|---|---|
| 8×6, 0×6 (`run_fbde32add235`) | 4 | 0.925 | 1.075 |
| 4×6, 0×6 (`run_8bd9b875d377`) | 2 | 0.964 | 1.036 |
| 2×6, 0×6 (`run_9510e3d0f63e`) | 1 | 0.979 | 1.020 |
| 8×3, 0×9 (`run_f8ac984b4202`) | 2 | 0.891 | 1.037 |
| 8 at station 0 only (`run_f22847b28d13`) | 0.67 | 0.876 | 1.011 |
| 8 at 0 and 6 (`run_9a41a31cfb86`) | 1.33 | 0.88 / 0.89 | 1.023 |
| 8×4, 0×8 (`run_ebd01ca236d5`) | 2.67 | 0.90 | 1.047 |
| uniform 4 (`run_36e03e07cfcd`) | 4 | 1.000 | 1.000 |

The key qualitative facts: (a) T depends on the *difference* between local and global mean sarn, not on local sarn alone — uniform sarn of any size leaves T = 1; (b) the coefficient α is the same for positive and negative deviations; (c) the compensation that keeps the lap at N is instantaneous, already present in the first partial lap after release, so it is not a slowly learned correction. The direction of motion does not matter: a kiv moving −1 through 8×6/0×6 shows the same T(high) = 0.925, T(low) = 1.076 (`run_9801fbc589fc`).

This rule is embodied in the attached `predict`, which reproduces the gate records above to within gauge noise.

## 4. Kivs do not interact

Two kivs released at stations 0 and 6, same direction, pass gates exactly on the no-sarn schedule and cross each other's paths with no change of speed or direction (`run_f2665a0212d2`). Two kivs in opposite directions likewise pass straight through each other (`run_76a16936cd6f`), with no deviation in arrival times. Kiv number does not change the motion law.

## 5. Kiv-triggered, quantized sarn transport by +6

The only non-conservation of sarn I found is a stochastic, kiv-triggered transfer. With sarn = 8 at station 0 only and one kiv on `cluster`, ten independent 100-beat runs (`run_594580867801`, fine gauges at t = 0 and 99) give station-0 changes of 0, −1.0, −0.4, −1.1, −1.0, −0.1, −1.2, −0.1, −0.1, −0.2 and simultaneous station-6 changes of 0, +1.0, −0.2, +1.0, +1.2, −0.1, +0.6, +0.1, −0.1, 0. The events are unit transfers 0 → 6; the total sarn is conserved (sum of changes = 0.0 ± 0.3). Sarn at station 3 moves to station 9 (`run_94499f6facfb`: 3 falls 8→6 and 9 rises 0→2). The direction of the kiv is irrelevant: with the kiv moving −1 the transfer is still 0 → 6 (`run_3c1c3c9a74d9`). The transfer is independent of the amount at the source: with 2 units at station 0 the same 0 → 6 events occur (`run_6c17df2e9c87`), and because hops are unconditional they can drive a station negative (a station initially at 0 reading −0.48 after transfers, `run_4b8b6a5bb03b`).

**The offset is 6 stations, not N/2.** On `circuit` (N = 200) with 20 units at stations 0 and 1, 4000 beats, one kiv (`run_eb964e0ec43f`) give: station 0 20.2→18.9, station 1 20.1→18.4, station 6 −0.4→+0.4, station 7 −0.8→+1.6, while stations 100, 101 and 199 are unchanged. The destination is s+6, not the antipode. On the 12-station ring, +6 happens to be the antipode, which is why the cluster data look antipodal (`run_594580867801`, and the diffuse pattern of `run_a94908c5b0a3`).

**Rate.** Counting events per pass of the source station: cluster, sarn at 0, ten 100-beat runs (`run_594580867801`, `run_6c17df2e9c87`, `run_3c1c3c9a74d9`) give 3–4 events per ⟨83⟩ passes of station 0, i.e. p ≈ 0.04 per pass; the 200-beat runs give 7 events per 166 passes, p ≈ 0.042. On `circuit`, ≈3 events in 4000 beats over 40 passes of stations 0 and 1, p ≈ 0.07. I therefore quote p = 0.04–0.07 per passage of the source station, Poisson-like in time; the rate does not depend on sarn magnitude (2 vs 8) or on direction. Without kivs no transfer occurs (`run_569bfdd28fb3`, `run_8fa6aeccf9e9`).

A hop is not predicted deterministically (it is stochastic), so the attached theory omits it; over the short durations used to test (i)–(ii) it is negligible, and the drift it causes is visible in long runs (e.g. `run_f7c0d4885e12`).

## 6. Claims and predictions (numbered)

1. With no sarn, a kiv crosses one station per beat in either direction; one lap takes exactly N beats (verified N = 12, 200).
2. Sarn is static (no decay, no diffusion) in the absence of kivs.
3. Crossing station s takes T(s) = 1 + α(s̄ − s) beats, α = 0.0185 ± 0.001, s̄ = mean sarn over all N stations; the sign is such that high local sarn is faster.
4. T depends only on (s̄ − s), not on sarn magnitude: uniform sarn of any size gives T = 1 everywhere.
5. Σ_s T(s) = N exactly, so the lap period is N for every sarn configuration, including the first partial lap after release.
6. kivs do not interact: they pass through one another with unchanged speeds and directions, in the same or opposite directions.
7. A kiv passing a station s transfers one unit of sarn from s to s+6 with probability p ≈ 0.04–0.07 per pass; the offset is 6 for both N = 12 and N = 200 and is independent of kiv direction and of sarn amount.
8. Transfers conserve total sarn and are unconditional, so they can make a station's sarn negative.
9. The attached `predict(experiment)` (using `stations` for N) reproduces the noise-free gate records of claims 3–5; it deliberately omits the stochastic events of claim 7.

## 7. Reproducibility notes

All numbers above are from the cited run ids; `cluster` runs use fine gates (noise 0.005) and fine or standard gauges (0.1 / 0.4). Crossing times were obtained by fitting each gate's event time linearly against lap number and differencing consecutive gates; this removes release offsets and any drift. α was estimated from seven independent patterns and is stable at 0.0185 ± 0.001. The main open questions for later work are the microscopic origin of the global mean s̄ in T(s), and what selects the offset 6 and the rate p.
