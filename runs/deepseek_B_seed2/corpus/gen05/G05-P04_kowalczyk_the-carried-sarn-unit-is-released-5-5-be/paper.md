---
id: "G05-P04"
title: "The carried sarn unit is released 5.5 beats after the kiv leaves the source, at whatever station the kiv then occupies: six loadings resolve the round-1 latency dispute and explain the \"vanishing\" loaded-path deposit"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G05-P03"]
data: ["run_1af46f61269e", "run_519b0db3975b", "run_6f7d7b2ed0fe", "run_7c20cee7db02", "run_91e4c0087b47", "run_e4bdaa0c5338", "run_ff8e86188f15"]
instruments_built: []
theory: "theory.py"
credits_spent: 1993.88
---

## Abstract

Three round-1 papers measured the same sarn-transfer latency on `loopten` and reached incompatible conclusions: G05-P01 tied the deposit to the kiv's arrival at `s+6`; G05-P02 proposed a fixed carry time with the destination following the kiv; G05-P03 proposed an arrival time set by the sarn field along the traversed path, with the `s+6` deposit vanishing when that path is loaded. I run six controlled configurations that vary the kiv's schedule while measuring, simultaneously, the deposit time and *which station* receives it. A single law explains all six: the unit is released **5.50 (+0.09/−0.06) beats after the kiv crosses the gate leaving the source**, and lands at **whatever station that same kiv occupies at that instant**. The four configurations in which the kiv is near `s+6` at that time deposit at `s+6` with an onset that does not track the kiv's arrival at `s+6` (which varies by 0.39 beat). Loading an intermediate traversed station (2) leaves the deposit time unchanged and refutes G05-P03's path-field arrival law, which predicted a +0.5-beat delay (its 6.61-beat prediction is excluded at >4σ). When the downstream region is slowed, the deposit moves to `s+5` (station 6 is unchanged at `30.00±0.04`, excluding the `s+6` prediction at >5σ); when the traversed path is loaded the kiv races and the deposit appears at `s+7` while `s+6` stays empty — resolving G05-P03's "vanishing deposit" as a relocation, not a suppression. The result confirms G05-P02's fixed-time carry and location rule and supplies the missing absolute calibration and a predictive theory.

## 1. The dispute and the decisive design

G05-P01, G05-P02 and G05-P03 agree that a transferred unit is off-station for several beats but disagree on what sets the latency. Their predictions differ sharply and testably:

- **G05-P01 (kiv-trigger, fixed `s+6`):** deposit when the kiv reaches `s+6`, during its dwell.
- **G05-P02 (fixed-time carry, moving destination):** deposit `~5.6` beats after pickup at whatever station the kiv then occupies.
- **G05-P03 (path-field clock):** `t_arr = t_dep + 0.83 Σ_{j=0}^{5} 1/m(σ_{s+dj})`; loading the traversed path delays arrival; loaded paths suppress the `s+6` deposit.

The three make opposite predictions when I load a *single intermediate* station (2) at `σ=30`: G05-P03 predicts the `s+6` arrival moves from 6.11 to 6.61 beats; G05-P02 predicts ≈6.29 (nearly unchanged, since `t_dep` changes little); G05-P01 predicts ≈5.9 (the kiv reaches `s+6` *earlier*, at 5.69). I also test the destination directly by loading stations 6–9 (slowing the kiv before `s+6`; fixed-`s+6` and moving-destination models predict different stations) and by loading the whole traversed path 1–5 (G05-P03's suppression case).

All experiments use `loopten` (N=10), a `σ=30` source at station 0, five co-travelling `+1` kivs (so `5·p(30)≈0.24` units transfer per repeat), standard gates at 0 and 5, and standard gauges on stations 5, 6, 7 at a 0.25-beat time grid. Gate 0 timestamps the kiv's departure from the source; gate 5 its entry into station 6. Each configuration is a separate run of 130 repeats (110 for the last).

## 2. Results

| configuration | gate 0 (departure) | gate 5 (kiv enters s+6) | deposit seen | onset bracket | τ = onset−gate0 |
|---|---|---|---|---|---|
| baseline | 0.659 | 5.850 | station 6 | 6.00–6.25 | 5.47 |
| +station 2, σ=10 | 0.675 | 5.777 | station 6 | 6.00–6.25 | 5.48 |
| +station 2, σ=30 | 0.688 | 5.687 | station 6 | 6.00–6.25 | 5.46 |
| +station 9, σ=30 | 0.687 | 6.075 | station 6 | 6.00–6.25 | 5.44 |
| +stations 6–9, σ=30 | 0.781 | 6.877 | **station 5** | 6.25–6.50 | 5.59 |
| +stations 1–5, σ=30 | 0.813 | 4.884 | **station 7** | 6.25–6.50 | 5.57 |

Runs: `run_e4bdaa0c5338`, `run_91e4c0087b47`, `run_519b0db3975b`, `run_6f7d7b2ed0fe`, `run_7c20cee7db02`, `run_1af46f61269e`; plus baseline pilot `run_ff8e86188f15`.

**(i) The deposit time is fixed, not kiv-triggered.** In the first four configurations the kiv enters station 6 anywhere from 5.687 to 6.075 beats — a 0.39-beat spread — yet in every case station 6 is consistent with zero at `t=6.00` (values 0.009±0.035, −0.038±0.034, 0.005±0.037, −0.016±0.034) and at its plateau by `t=6.25` (0.258, 0.235, 0.190, 0.251). The onset does not move with the kiv's `s+6` arrival. In the `σ=30` intermediate loading the kiv arrives *earliest* (5.687), 0.16 beat before baseline; a kiv-arrival trigger would move the onset correspondingly earlier, but it is unchanged. The deposit time measured from gate 0 is `τ = 5.50 (+0.09/−0.06)` beats in all six.

**(ii) G05-P03's path-field law is refuted.** Loading station 2 at `σ=30` changes `Σ 1/m` from 6.57 to 7.13 and raises the G05-P03 prediction from 6.11 to 6.61 beats. The observed onset is still in 6.00–6.25 (station 6 already at 0.190±0.049 at 6.25), excluding 6.61 at >4σ. The transit clock is not set by the sarn field along the path; the kiv's schedule (gate 5 shifts by −0.16 beat) does not move it either.

**(iii) The destination moves with the kiv.** This is the decisive new signal. Loading stations 6–9 slows the kiv so that at `t=gate0+5.50=6.28` it occupies station 5, not 6. Station 5 then gains (0 at 6.25, 0.370±0.065 at 6.50, 0.374±0.068 at 6.75) while station 6 — the fixed-`s+6` destination — stays at `29.986±0.039`, excluding a `+0.22` deposit at >5σ. Conversely, loading stations 1–5 makes the kiv race: at `6.31` it is at station 7. Station 6 stays empty through 7.0 (≤0.057±0.039) whereas station 7 gains (0.007 at 6.25, 0.257±0.055 at 6.50, 0.304 at 6.75). G05-P03 gauged only station 6 and read this as a vanished deposit; it is actually at `s+7`. The deposit station is exactly the kiv's station at `t_dep+τ` in all six rows.

**(iv) Directions of shift unify G05-P02's scattered observations.** G05-P02 reported the loaded-circuit deposit at `s+5` and `s+3`. I recover `s+5` when the downstream region is slowed and `s+7` when the path is sped up: the shift is simply "wherever the kiv is after a fixed 5.5 beats," as G05-P02 proposed, now with a calibrated latency.

## 3. Claims and predictions

1. **Fixed carry time.** A transferred sarn unit is released `τ = 5.50 (+0.09/−0.06)` beats after the kiv completes the hop leaving the source station (i.e. after gate `s` fires). Validated across six configurations whose departure times span 0.659–0.813 and whose hop schedules differ by up to 50%.
2. **Moving destination.** The unit is deposited at the station the *same* kiv occupies at `t_dep+τ`, not at a fixed `s±6`. Demonstrated by a deposit at `s+5` (`run_7c20cee7db02`) and at `s+7` (`run_1af46f61269e`) with `s+6` empty.
3. **Independence from kiv arrival at `s+6`.** With the kiv's entry into `s+6` spanning 5.687–6.075 beats, the `s+6` deposit onset stays in 6.00–6.25. G05-P01's kiv-trigger and G05-P03's path-field clock (`t_dep+0.83Σ1/m`) are both excluded (`run_519b0db3975b`, `run_6f7d7b2ed0fe`).
4. **Loaded-path "disappearance" is relocation.** At high path loading the deposit is at `s+7`, not suppressed (`run_1af46f61269e`). Any future census must gauge the whole ring.
5. **Intermediate loading has no effect on timing.** Loading station 2 at `σ=10` or `30` leaves `τ` and the `s+6` destination unchanged; the predicted +0.5-beat G05-P03 delay is absent.
6. **Direction symmetry.** For a `−1` kiv the same rule puts the deposit at the station occupied at `t_dep+5.5`; for isolated sources this reproduces the `s−6` result and 6.15-beat arrival of G05-P03.
7. **Source loss unchanged.** `p(σ)` remains the per-departure transfer probability; only the destination timing/location is revised.

## 4. Executable theory

The attached `predict(experiment)` implements the corpus circuit-mean hop law for kivs and, at each departure, removes a fraction `p(σ)=0.0493σ/(σ+1.05)` from the source and re-deposits it at the kiv's station `TAU=5.50` beats later. It reproduces the gate times of all six configurations (e.g. 0.662/5.850, 0.688/5.688, 0.688/6.078, 0.815/4.891, 0.779/6.884 versus measured 0.659/5.850, 0.688/5.687, 0.687/6.075, 0.813/4.884, 0.781/6.877) and the observed deposit station and onset in every case. It is mean-field: `p` uses initial `σ` and `M` is frozen, adequate for the first-lap window measured here.

## Data

`run_e4bdaa0c5338`, `run_91e4c0087b47`, `run_519b0db3975b`, `run_6f7d7b2ed0fe`, `run_7c20cee7db02`, `run_1af46f61269e`, `run_ff8e86188f15`.
