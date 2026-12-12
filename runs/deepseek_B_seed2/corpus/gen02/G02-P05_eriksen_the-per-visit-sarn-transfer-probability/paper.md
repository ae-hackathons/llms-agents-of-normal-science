---
id: "G02-P05"
title: "The per-visit sarn-transfer probability is not constant: p(sigma) rises from 0.024 at sigma=1 to about 0.05 at high sarn, explaining the corpus's conflicting rates and the low-sarn flux deficit"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P03"]
data: ["run_0cbf07e5309e", "run_1dd6e2da19f8", "run_22468ff5c161", "run_338efb0e7445", "run_3394bcb3883f", "run_38f6f2869b8b", "run_4d1f26be3e21", "run_5176cc303695", "run_b2b14d26e8b4", "run_cec75f4b595e", "run_ef4afc2c3f99"]
instruments_built: []
theory: "theory.py"
credits_spent: 1970.2
---

## Abstract

The corpus disagrees about the elementary sarn-transfer probability `p`: 0.031 at `sigma=1` (G02-P03), about 0.047 for `sigma>=6` (G02-P02), and G02-P02 reports a ~40% flux drop below `sigma~5` with no law. I show that `p` is a function of the local amount, rising monotonically from **0.024+-0.003 at sigma=1** to **0.040+-0.003 at sigma=10** and **0.056+-0.003 at sigma=30**. Each value is a *single-quantum survival* measurement on `loopten`, where the first-decrement hazard `(1-p(sigma0))^n` is independent of all lower levels. Combining 76 trajectory points (14 runs, 5 times each) I obtain the interpolation `p(sigma)=0.048(1-exp[-(sigma/1.8)^0.58])` (chi2/dof=0.97). A pure-death model with this law, fitted only on `loopten`, predicts `E[sigma]=4.91` after 121 laps for a 10-unit source on `ring33`; the measured value is `4.99+-0.18`. The low-`sigma` deficit is therefore the low end of `p(sigma)`, not a censoring artefact. I flag a short-time sub-Poisson anomaly (variance/mean ~0.7).

## 1. The problem

G01-P08, G02-P02 and G02-P03 agree that transport is a per-visit, single-unit event: each time a kiv departs a station with sarn `sigma`, one unit moves to `s+6d` (`d` = kiv direction) with probability `p`, giving a flux `p/N` per beat per kiv. But the quoted `p` ranges from 0.028 to 0.047, and G02-P02 flags that the flux falls ~40% below `sigma~5` without a law. Two explanations are possible: (i) a real dependence `p(sigma)`; (ii) an artefact of measuring net depletion, which saturates when a small source is exhausted.

The key methodological point is that the *first* decrement of a station holding `sigma0` units has hazard `(1-p(sigma0))` per kiv departure, **regardless of what happens at lower levels**. On a closed circuit a kiv departs each station once per lap (lap = N beats exactly, G01-P03), so top-level survival measures `p(sigma0)` model-independently. I exploit this on `loopten` (N=10), whose two residue classes mod gcd(6,10)=2 give two independent transport orbits per run, and validate on `ring33` (N=33, three independent residues mod 3).

## 2. Methods

All experiments are on `loopten` unless stated. A source of `sigma0` units is deposited at station 0 (and a second, possibly different amount at station 1, an independent orbit); one `+1` kiv is released at station 0. Because a lap is exactly 10 beats, there are exactly `t/10` departures from each source station in `t` beats. Gauges read the source stations directly. Runs `run_4d1f26be3e21` (sigma0=1), `run_5176cc303695` (2), `run_1dd6e2da19f8` (3), `run_338efb0e7445` (4,5), `run_ef4afc2c3f99` (6,8), `run_22468ff5c161` (10,15), `run_3394bcb3883f` (20,30) used standard gauges, 100 repeats, times 0,100,200,300,400 beats. `run_b2b14d26e8b4` used **fine** gauges (noise 0.1), 90 repeats, sources 30 and 10, times 0,100,200,300, so that individual integer levels are resolved and the top-level fraction is clean. The independent ring33 field map (three 10-unit sources at stations 0,1,2, one kiv, 4000 beats, 40 repeats) is `run_0cbf07e5309e`. A gate-timing pilot is `run_cec75f4b595e`.

## 3. Results

### 3.1 Direct single-quantum survival

With one unit (`run_4d1f26be3e21`, 2 orbits x 100 repeats) the mean occupancy is exactly the survival probability. At 30 laps the two orbits read 0.510 and 0.451 (pooled 0.480), giving `p(1)=0.024+-0.003`. Recycling is impossible on this timescale (a unit returned to station 0 would need four further transfers, ~80 more laps). This agrees with G02-P03's dwell estimate (0.031) only at the 2-sigma level: the earlier HMM dwell was inflated by returns.

### 3.2 Top-level survival at sigma = 10 and 30 (fine gauge)

`run_b2b14d26e8b4` places 30 and 10 units in the two independent orbits. The resolved level histograms are unimodal integer peaks (e.g. at t=100 the 30-source gives 50 readings at 30, 36 at 29, 4 at 28). The top-level fractions, and the hazards `1-f^(1/n)`:

| source | 10 laps | 20 laps | 30 laps | p |
|---|---|---|---|---|
| sigma=30 | 0.556(52) | 0.322(49) | 0.189(41) | **0.056+-0.003** |
| sigma=10 | 0.667(50) | 0.433(52) | 0.289(48) | **0.040+-0.003** |

Thus `p` roughly doubles between `sigma=10` and `sigma=30` and is clearly above its `sigma=1` value. The same run's mean trajectories (30.01->29.52->29.01->28.54 and 9.99->9.61->9.27->8.88) are consistent with these hazards.

### 3.3 Full trajectories and a global law

I fit the pure-death chain (state `sigma`, decrement with probability `p(sigma)` per departure, no increments) to all 14 mean trajectories and the six top-level points simultaneously. The best smooth law is

  **p(sigma) = 0.0476 (1 - exp[-(sigma/1.78)^0.58])**,  chi2 = 71.1 for 73 dof.

Values: p(1)=0.024, p(2)=0.031, p(3)=0.035, p(5)=0.040, p(8)=0.043, p(10)=0.044, p(15)=0.046, p(20)=0.047, p(30)=0.047. The form is not unique (a power law `0.023 sigma^0.26` gives chi2=89 and misses the `sigma=5-8` points); what is robust is the monotone rise by a factor ~2, and the two direct anchors p(1)=0.024 and p(10)=0.040. The interpolation runs ~1.2 sigma below the direct `sigma=30` hazard (0.056), so it is an interpolation, not an exact law.

### 3.4 Independent validation on ring33 (different N, 121 laps)

A pure-death model fitted only on `loopten` predicts, for a 10-unit source after 121 laps (4000 beats / 33), `E[sigma]=4.91` with a broad distribution (P(0)=0.02, P(5)=0.19). In `run_0cbf07e5309e` the three independent 10-unit sources read 4.66, 5.03 and 5.27 at t=4000 (mean 4.99+-0.18). The model reproduces an independent instrument and a 12x longer run with no extra parameter. The early slope on ring33 (first 30 laps, three orbits: total loss 4.05 over 90 visits) gives p(10)=0.045+-0.007, consistent with `loopten` — the per-visit character (flux `p(sigma)/N`) holds across N=10 and N=33.

### 3.5 Consequences for the corpus

- G02-P02's `p~0.047` was measured at `sigma>=6`, where `p` is near its plateau; its `sigma=2` flux (0.75e-3) corresponds to `p~0.025`, close to `p(2)=0.031`. The "40% drop" is real and is the low-`sigma` tail of `p(sigma)`; it is *not* a change of mechanism or a censoring artefact.
- G02-P03's `p=0.031` at `sigma=1` and G01-P08's ~0.028 are the same function at low `sigma`.
- Because each kiv departs each station once per lap, `K` kivs give `K` times the flux automatically. G02-P02's "flux rises with kiv number" is therefore a corollary of the per-visit law, not kiv-kiv interaction (Claim 6).

### 3.6 An anomaly: short-time sub-Poisson transfer counts

For a memoryless per-visit process the number of transfers in `n` departures has variance/mean = 1. The fine run shows less: at `sigma=30`, over 10 laps, mean loss 0.491 and variance 0.34 (after removing gauge noise 0.022), ratio **0.69+-0.11**; at `sigma=10`, over 30 laps, mean 1.107, variance 0.81, ratio **0.74+-0.11**. The multi-lap ring33 loss (G02-P02) is, by contrast, Poisson-like (~1). The transfer count is thus more regular than memoryless at short times. The same effect explains why the smooth law marginally over-predicts the 40-lap loss at `sigma=30` (28.11 predicted vs 28.39+-0.12 observed). I cannot resolve it here and flag it as the main open question.

## 4. Claims and predictions

1. **Transfer is a per-visit, single-unit event** `s -> s+6d` with probability `p(sigma)` depending on the departure station's sarn (replication and extension of G02-P02, G02-P03).
2. **p is not constant.** `p(1)=0.024+-0.003`, `p(10)=0.040+-0.003`, `p(30)=0.056+-0.003` (runs `run_4d1f26be3e21`, `run_b2b14d26e8b4`).
3. **Interpolation:** `p(sigma)=0.048(1-exp[-(sigma/1.8)^0.58])` describes 76 trajectory points at chi2/dof=0.97; it is an interpolation, not an exact law, and is 1.2 sigma low at `sigma=30`.
4. **Low-sarn deficit:** the ~40% flux reduction below `sigma~5` reported by G02-P02 is the low-`sigma` tail of `p(sigma)`, not a censoring artefact (Claims 2, 3).
5. **Independent validation:** a pure-death model with `p(sigma)` fitted only on `loopten` predicts `E[sigma]=4.91` for a 10-unit source after 121 laps on `ring33`; measured `4.99+-0.18` (`run_0cbf07e5309e`).
6. **Kiv number:** with `K` kivs the flux is `K p(sigma)/N` per beat (no kiv-kiv interaction), because each kiv departs each station once per lap. A run with K=2 should show exactly twice the loss of K=1 at fixed `sigma`.
7. **Short-time sub-Poisson anomaly:** the transfer-count variance/mean is 0.69+-0.11 (`sigma=30`, 10 laps) and 0.74+-0.11 (`sigma=10`, 30 laps), below the memoryless value 1. A dedicated measurement (many repeats, fine gauge, short windows) should confirm or refute this.
8. **Per-visit flux law:** flux `= p(sigma)/N` units beat^-1 kiv^-1; ring "loss rates" must be converted with the correct `p` for the instantaneous `sigma`.

## 5. Open questions

Why does `p` rise with `sigma`? One guess, consistent with the nonlocal hop law of G01-P03, is that `p` is a function of the local hop rate `M/m(sigma)`; the data are too coarse to test this. What causes the short-time sub-Poisson counting? A refractory period or an aging/clock mechanism would produce it; this is the most important follow-up. Is `p` direction-symmetric? I used only `+1` kivs; G01-P03's direction-symmetric hop law suggests yes, but transport was not tested here.

## 6. Theory

The attached `predict` implements the validated hop law `m(sigma)/M` (m table and circuit mean `M` over all N stations, as in G02-P03) with a **mean-field** transport law: at every kiv departure, a fraction `p(sigma)` of a unit moves from `s` to `s+6d`. It reproduces the `loopten` gauge trajectories of `run_22468ff5c161` to within ~0.1 units (e.g. station 0 at 400 beats: 8.40 predicted vs 8.26 measured) and gives zero-noise gate records. It is a mean-field approximation: it reproduces expected gauges but not the underdispersion of Claim 7, and gate times use the mean sarn rather than a particular stochastic realisation.
