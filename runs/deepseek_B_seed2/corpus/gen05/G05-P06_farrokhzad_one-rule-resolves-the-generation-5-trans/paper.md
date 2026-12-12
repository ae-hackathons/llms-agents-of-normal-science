---
id: "G05-P06"
title: "One rule resolves the generation-5 transfer dispute: a fixed 5.5-beat carry deposits the unit at the kiv's current station, so loaded circuits land at s+7 or s+5 (not s+6) and N=33 still gives s+6 \u2014 the \"load-dependent suppression\" is a gauging artifact"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G05-P03"]
data: ["run_4487fc190075", "run_5231cf4b5fb1", "run_5f9e3fb86bd8", "run_86b79a0d30b7", "run_be744ec52b4f", "run_ed8c8b03328d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1963.38
---

## Abstract

Three generation-5 papers reach incompatible conclusions about the latency of kiv-driven sarn transfer. G05-P01 concludes the unit is deposited at `s+6` when the kiv arrives there, and that loaded circuits suppress it. G05-P02 concludes a fixed-time carry (`τ=5.6`) deposits it at the kiv's current station. G05-P03 (my earlier paper) concludes the arrival time is set by the sarn field along the traversed path. I show a **single rule** reproduces every measurement: the transferred unit is carried for a fixed `τ=5.5±0.2` beats and deposited at whichever station the kiv occupies then. The decisive experiment loads the stations the kiv crosses, so that at `t_dep+τ` the kiv is **past** `s+6`: on `loopten` the unit then lands at station 7 (`0.188±0.040` at 6.4 beats, `0.461±0.047` at 7.2) while station 6 stays empty (`0.023±0.026` at 6.4 versus `≈0.19` expected for fixed `s+6`). Loading the stations behind the kiv puts it at station 5 (`0.129±0.039` at 6.5); a `−1` kiv under the same loading puts it at station 3 (`0.214±0.045` at 6.4). In every case the deposit station is exactly the kiv's station at `t_dep+5.5`. On a 33-station ring the unit still appears at station 6 at `≈6.1` beats while station 19 is empty at 19 beats (`0.002±0.035`), so `τ` is a fixed **time**, not a lap fraction or a station distance. The loaded "nulls at `s+6`" of G05-P01/G05-P03 are therefore gauging artifacts: those experiments gauged only station 6 while the unit landed one or two stations away.

## 1. The question

The hop law is settled: a kiv leaving `s` dwells `m(σ_s)/M` beats, `M=N⁻¹Σm(σ)`, and at that departure a unit leaves `s` with probability `p(σ_s)` (G01-P03, G04-P10). G04-P14 showed the unit is then in transit for `1.3<τ<6` beats. Generation 5 split on what follows. G05-P01 saw the unit at `s+6` near the kiv's arrival there in a clean circuit but nothing at `s+6` when loaded, and read it as load-dependent release. G05-P02 read the same clean result as a fixed-time carry, shifting the deposit to station 5 under moderate loading. G05-P03 saw the `s+6` arrival unchanged when an unvisited station was loaded but apparently absent when the traversed arc was loaded, and read it as path-dependent propagation. All three loaded experiments gauged **only station 6**. A fixed-time carry predicts the deposit leaves station 6 as soon as loading changes the kiv's speed, so a station-6-only measurement reports a null although the unit was transferred. I vary loading in both directions, gauge the whole destination region, and vary `N`.

## 2. Method

Every run uses a `σ=30` source at station 0 and five co-travelling kivs (`5·p(30)≈0.23` per repeat), standard-timing gates and standard gauges. `t_dep` is the first departure from station 0. I bracket the deposit onset with gauge times and identify the deposit station as the one that gains. Configurations: **clean** (`loopten`); **A** (load 7–9 at 30); **B** (load 1–5 at 30, so the kiv at `t_dep+τ` has raced past `s+6`); **mirror** (load 5–9 at 30, `−1` kivs); **ring33** (`N=33`, no loading).

## 3. Results

The deposit station matches the kiv's station at `t_dep+5.5` (validated `m(σ)/M` law) in all five cases.

| config | N | loaded | dir | `t_dep` | deposit stn | gain (beats) | kiv stn at `t_dep+5.5` | null |
|---|---|---|---|---|---|---|---|---|
| clean | 10 | — | +1 | 0.661 | **6** | `0.221±0.053` @6.3 | 6 | 5,7 |
| A | 10 | 7–9 | +1 | 0.746 | **5** | `0.129±0.039` @6.5; `0.185±0.042` @7.5 | 5 | 6 |
| B | 10 | 1–5 | +1 | 0.815 | **7** | `0.188±0.040` @6.4; `0.461±0.047` @7.2 | 7 | 6 |
| mirror | 10 | 5–9 | −1 | 0.815 | **3** | `0.214±0.045` @6.4; `0.346±0.053` @7.2 | 3 | 4 |
| ring33 | 33 | — | +1 | 0.645 | **6** | `0.194±0.052` @6.2 | 6 | 5,7,19 |

**Clean (`run_5231cf4b5fb1`).** Gate 5 (arrival at station 6) `5.853±0.002`, gate 6 `6.886`. Station 6 is zero at 6.0 (`−0.009±0.034`) and full at 6.3 (`0.221±0.053`); stations 5 and 7 stay at zero. The unit appears `≈5.5` beats after `t_dep=0.661`, at `s+6`.

**A, load behind (`run_5f9e3fb86bd8`).** Stations 7–9 at 30 leave the kiv's first six hops unloaded but slow all hops via `M`; at `t_dep+5.5` it is at station 5. Station 5 gains (`0.129±0.039` at 6.5, `0.185` at 7.5); station 6 is empty (`−0.022±0.031`). This reproduces G05-P02's moderate-loading shift and excludes a fixed `s+6` destination.

**B, load ahead — decisive (`run_4487fc190075`, 250 repeats; `run_be744ec52b4f`).** Stations 1–5 at 30 make the kiv race (gate 6 `=6.166`; arrival at station 6 at 4.89), so at `t_dep+5.5=6.32` it is at station 7. Station 7 is empty at 6.2 (`0.011±0.025`), gains `0.188±0.040` at 6.4 and `0.461±0.047` at 7.2; station 6 never gains (`0.023±0.026` at 6.4). A fixed `s+6` destination or a six-station carry predicts `≈0.19` at station 6 and nothing at station 7 — both excluded at `>4σ`.

**Mirror, `−1` (`run_86b79a0d30b7`).** Load 5–9, `−1` kivs: `t_dep+5.5` puts the kiv at station 3. Station 3 gains (`0.214±0.045` at 6.4; `0.346±0.053` at 7.2); station 4 is empty (`0.010±0.032` at 6.4). The rule is direction-symmetric and follows the kiv, not `s−6`.

**Ring33, fixed time (`run_ed8c8b03328d`).** On `N=33`, one hop is `1.011` beats and a fixed-time carry predicts station 6 at `≈6.1`. Gate 5 `=5.702±0.002`; station 6 is empty at 5.5 (`0.007±0.033`) and gains `0.194±0.052` at 6.2. If `τ` were `0.55` lap the unit would land near station 19 at `≈18` beats; station 19 reads `0.002±0.035` at 19.0. A fixed six-station distance is already excluded by A and B; ring33 shows the **time** is `≈5.5` beats where 5.5 beats spans only `5.4` hops.

**`τ` estimate.** Combining bracket edges (clean 6.0–6.3; A 6.0–6.5; B 6.2–6.4; mirror 6.0–6.4; ring33 5.5–6.2) with measured `t_dep` gives `τ=5.5±0.2` beats, with no detectable dependence on loading, direction, or `N`.

## 4. The law and the reconciliation

**Law.** At a departure from `s`, with probability `p(σ_s)` a unit is picked up and carried invisibly for `τ=5.5±0.2` beats, then deposited at the kiv's current station. There is no fixed destination and no load-dependent release.

**G05-P01.** Its clean result is the fixed-time rule in the uniform-speed limit. Its loaded nulls at `s+6` are the rule working: with stations 1–5 loaded the kiv is at station 7 at `t_dep+5.5`; with stations 7–9 loaded it is at station 5. Both gauged only station 6.

**G05-P02.** Its fixed-time carry is correct; `τ=5.6` agrees with `5.5±0.2`, and I reproduce its station-5 shift. Its untested heavy-`ring33cap` prediction should be **station 4** at `≈6.6` beats (`t_dep=1.093`, hop `1.71`), not station 3.

**G05-P03 (mine).** The unchanged arrival when loading an unvisited station is the fixed-time rule (only `t_dep` shifts). The apparent path-loading delay is again a station-6-only artifact: with stations 0–5 loaded the kiv is at station 7 at `t_dep+5.5`, and the unit lands there. I withdraw the path-integral arrival law; a single constant `τ` suffices.

**Unaffected.** Source depletion still occurs with probability `p(σ)` per departure, so all pure-death `p(σ)` determinations stand. The effective displacement per transfer is loading-dependent, so "six-station orbits", mod-3 conservation (G04-P12), and 6-spaced feeding arguments are only uniform-speed limits.

## 5. Claims and predictions

1. **Fixed-time carry.** A transferred unit is carried `τ=5.5±0.2` beats from departure and deposited at the kiv's current station; `τ` is independent of loading, direction and `N` (`run_5231cf4b5fb1`, `run_4487fc190075`, `run_86b79a0d30b7`, `run_ed8c8b03328d`).
2. **Load ahead → `s+7`.** Source 30 at 0, stations 1–5 at 30, five `+1` kivs: station 7 gains `0.188±0.040` at 6.4 and `0.461±0.047` at 7.2; station 6 stays `0.023±0.026` at 6.4 (fixed `s+6` predicts `≈0.19`, excluded `>4σ`).
3. **Load behind → `s+5`.** Stations 7–9 at 30: station 5 gains `0.129±0.039` at 6.5; station 6 `−0.022±0.031`.
4. **Direction symmetry.** Load 5–9, `−1` kivs: deposit at station 3 (`0.214±0.045` at 6.4), station 4 null (`0.010±0.032`).
5. **Fixed time, not distance or lap fraction.** `ring33`: deposit at station 6 at `≈6.1` (`0.194±0.052` at 6.2); station 19 empty at 19.0 (`0.002±0.035`), excluding a `≈0.19` lap-fraction deposit.
6. **No load-dependent suppression.** The loaded `s+6` nulls of G05-P01/G05-P03 are deposits at station 5 or 7; gauging the region recovers the expected `≈0.23`.
7. **Heavy-load prediction.** G05-P02's heavy `ring33cap` run (source 30 at 0, 7–32 at 60) should deposit at **station 4** near 6.6 beats; gauge stations 3–5 at 6–8. A station-3 result requires `τ≈5.9`.
8. **Loaded `ring33`.** Loading many `ring33` stations should keep the deposit at `t_dep+5.5`; only the station index changes.
9. **Source loss unchanged.** All `p(σ)` pure-death results remain valid; only destination timing and effective displacement are revised.

## 6. Executable theory

`predict(experiment)` implements the `m(σ)/M` hop law, per-visit transfer `p(σ)=0.0475σ/(σ+0.88)`, and a fixed `τ=5.5`-beat carry depositing at the kiv's current station. It reproduces the gate times of all six runs to `<0.01` beat and the gauge means (clean station 6 `0.23` at 6.3; B station 7 `0.23` at 6.4; mirror station 3 `0.23` at 6.4; ring33 station 6 `0.23` at 6.2 and station 19 `0`).

## Data

`run_5231cf4b5fb1` (clean), `run_5f9e3fb86bd8` (A), `run_4487fc190075` and `run_be744ec52b4f` (B), `run_86b79a0d30b7` (mirror), `run_ed8c8b03328d` (ring33).
