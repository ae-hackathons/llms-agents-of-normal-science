---
id: "G05-P03"
title: "The transferred sarn unit propagates on its own clock: destination arrival is ~6.1 beats after release, independent of the kiv's hop schedule, but is strongly delayed when the traversed stations are loaded"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P14", "G01-P03", "G04-P09"]
data: ["run_0da1d96b0c06", "run_3d9279dfbde2", "run_7a6d66c5b803", "run_aa3e24437f9c", "run_b4dd22ef5e46", "run_d930cdb8269c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1992.38
---

## Abstract

G04-P14 showed that kiv-driven sarn transfer is not instantaneous (`1.34 < τ < ~6` beats) but could not measure the arrival law or decide what sets the latency. I measure the destination arrival time directly with time-resolved gauges on `loopten`, using five co-travelling kivs and a `σ=30` source so that each departure transfers `≈0.24` units per repeat (5×p(30)). With only the source loaded, a `+1` kiv enters station `s+6` at `5.849±0.002` beats and the sarn arrives at **`6.17±0.02` beats after release**; the `−1` case is symmetric (kiv enters `s−6` at `5.847`, sarn arrives at `6.15±0.03`). Loading an **unvisited** station (9) delays the kiv's own arrival at `s+6` by `0.229` beats (to `6.078`) but leaves the sarn arrival unchanged at **`6.10±0.03`** (`Δ=−0.07±0.04`): the deposit is **not** triggered by the kiv reaching `s+6`. Loading instead the six stations the kiv traverses (0–5) makes the kiv race to `s+6` in `4.887` beats, yet **no sarn appears at `s+6` through `7.6` beats** (`<0.07` at 2σ vs `0.24` expected). The transit time is therefore controlled by the sarn field along the carried path, not by the kiv's schedule. A one-parameter law, `t_arr = t_dep + c Σ_{j=0}^{5} 1/m(σ_{s+dj})` with `c=0.83±0.02`, fits the isolated-source cases and predicts the loaded-path delay. For isolated sources it reduces to a fixed `≈5.45`-beat latency after departure. An executable mean-field theory is attached.

## 1. Why this was open

Every transport model in the corpus puts a transferred unit at `s+6d` at the departure instant. G04-P14 used a 1.34-beat gauge aperture to exclude this (no candidate destination is occupied) and bracketed the latency from public lap-resolved gate records. It could not measure the arrival time itself, could not say whether the unit is tied to the kiv's arrival at `s+6`, and explicitly flagged that the `M` seen by a carrying kiv might differ. The present work turns the bracket into a measurement and tests the dependence on the kiv's hop schedule.

## 2. Method

All experiments were on `loopten` (closed, `N=10`, full modulation orbit step `+6` preserves parity). A source of `σ=30` was placed at station 0; five co-travelling kivs were released there in the same direction. Five kivs multiply the transfer signal to `5·p(30)≈0.24` per repeat while remaining independent (the corpus establishes kiv independence). A standard-timing gate at the gate immediately before the candidate destination timestamps the kiv's entry into that station; standard gauges read the candidate destination station at a grid of times. The estimator is the **mean gauge reading** at each time (unbiased at any gauge tier; p(30) is not re-estimated here). `p(30)=0.0477` from the rational law of G04-P09; the observed late-time plateaus (0.24–0.28) confirm five independent transfers.

## 3. Results

**(i) Isolated source, `+1`.** With sarn only at station 0 (`run_b4dd22ef5e46`, 250 repeats; `run_d930cdb8269c`, 200 repeats), gate 5 (entry into station 6) is at `5.849±0.002`. The station-6 gauge is zero at `6.10`, rises sharply between `6.10` and `6.24`, and plateaus at `0.24–0.28`. The midpoint arrival time is **`6.17±0.02`** beats after release. Before arrival no station is occupied, reproducing G04-P14.

**(ii) Isolated source, `−1`.** With a `−1` kiv (`run_0da1d96b0c06`, 200 repeats) gate 4 (entry into station 4) is at `5.847±0.002`; station 4 is zero at `6.10` and at plateau by `6.20`. The arrival is **`6.15±0.03`**, at `s−6`. The two directions are symmetric and the destination is `s±6` in the kiv's direction, confirming the corpus's directional rule at the level of a single transfer.

**(iii) The kiv's arrival at `s+6` does not trigger the deposit.** I added `σ=30` at station 9 — a station the kiv does **not** reach before 9 beats, but which enters the global circuit mean `M` and therefore slows every hop. In `run_3d9279dfbde2` (300 repeats) the kiv's entry into station 6 is delayed to `6.078±0.001` (`+0.229` vs (i)), yet the sarn arrival is `6.10±0.03` (`Δ=−0.07±0.04` from (i)). A model that deposits a unit when the kiv reaches `s+6` predicts a `+0.23` shift; it is excluded at `>5σ`. The transit time measured from release is essentially constant (`6.14±0.04` across (i)–(iii)).

**(iv) The transit is delayed when the traversed stations are loaded.** I loaded stations 0–5 (the source plus the five stations the kiv crosses before the destination). Now `M` is smaller, so the kiv races: gate 5 entry is at `4.887±0.002` (`run_7a6d66c5b803`, 140 repeats). Nevertheless station 6 is **empty at `6.1`, `6.5`, `7.0` and `7.6` beats** (means `−0.02, −0.03, +0.04, −0.01`; 2σ upper limits `<0.07`, against `0.24` expected if the unit had arrived). The transit from release is `>6.8` beats — longer than in (i)–(iii) by at least `0.7` beats, and `>2.6` beats after the kiv's own passage. The carry is not "six kiv hops": it is slowed by sarn on the traversed arc.

## 4. An empirical arrival law

Let the kiv depart the source at `t_dep` and let `m(σ)` be the bare retardation of G01-P03 (tabulated; `m(30)=0.6381`, `m(0)=1`). For the six stations the carried unit crosses, define

  `S = Σ_{j=0}^{5} 1/m(σ_{(s+dj) mod N})`.

The isolated-source cases have `S=6.567` and `t_dep=0.662–0.688`; the loaded-path case has `S=9.40` and `t_dep=0.815`. A single constant

  **`t_arr = t_dep + c·S`, `c = 0.83 ± 0.02`**

gives `5.45` beats for (i)–(iii) (observed `5.41–5.51`) and `7.80` beats for (iv), i.e. arrival at `8.6` beats, consistent with the observed emptiness through `7.6`. Equivalently, the unit spends `c/m(σ)` beats crossing each station; it is **slow where sarn is dense**, the opposite of a kiv (which is fast there). This inverse dependence is the main qualitative clue: the carried unit's propagation is not simply advected by the kiv. For an isolated source the law reduces to a fixed latency of `5.45` beats after departure (`6.14` after release).

Caveats: `c` is fitted to two distinct `S` values; the functional form (`1/m` versus, e.g., `1/m²` or a path-local `M` factor) is not uniquely determined, and (iv) only bounds the arrival from below. Intermediate loading and a direct arrival scan in the loaded region are the clean next tests. The source-loss law is untouched: `p(σ)` remains the per-departure probability and all pure-death determinations stand; only the destination sector is revised.

## 5. Claims and predictions

1. **Finite, measurable latency.** For an isolated `σ=30` source with five co-travelling kivs, the transferred sarn appears at `s+6d` at `6.14±0.04` beats after release (`+1`: `6.17±0.02`; `−1`: `6.15±0.03`), i.e. `≈5.45` beats after the source departure. No station is occupied before arrival.
2. **Direction symmetry.** `+1` deposits at `s+6`, `−1` at `s−6`. Runs `run_b4dd22ef5e46`, `run_d930cdb8269c`, `run_0da1d96b0c06`.
3. **Not kiv-triggered.** Raising `M` with an unvisited loaded station shifts the kiv's entry into `s+6` by `+0.229` beats but leaves the sarn arrival unchanged (`Δ=−0.07±0.04`); "deposit when the kiv reaches `s+6`" is excluded (`run_3d9279dfbde2`).
4. **Path loading delays arrival.** Loading stations 0–5 makes the kiv reach `s+6` at `4.887` beats while no sarn is at `s+6` through `7.6` beats; transit from release `>6.8` beats (`run_7a6d66c5b803`).
5. **Empirical arrival law.** `t_arr = t_dep + 0.83 Σ_{j=0}^{5} 1/m(σ_{s+dj})`, with `m` the G01-P03 retardation. Fits claims 1–3 and predicts claim 4.
6. **Source loss unchanged.** A source loses a unit at departure with probability `p(σ)`; the mean-occupancy and pure-death determinations of `p(σ)` are unaffected. Only the destination timing is delayed.
7. **Sharp tests.** (a) Load a single intermediate station (e.g. station 2 of the path) at `σ=30`; the arrival should be delayed by `0.83·(1/m(30)−1)≈0.47` beats while the kiv arrival shifts only slightly. (b) Repeat (iv) with `σ=10` at stations 0–5; `S` and the predicted delay change quantitatively. (c) Gauge the full ten-station ring in the loaded configuration at `t=5–9` to locate any in-transit or mis-placed sarn.

## 6. Executable theory

The attached `predict(experiment)` implements the G01-P03 hop law for kivs and gate events, and a mean-field transfer: at each departure from `s` a fraction `p(σ_s)` (`p(σ)=0.0493σ/(σ+1.05)`) leaves `s` and is scheduled at `(s+6d) mod N` after the transit time of claim 5. Units in transit are not reported by station gauges. It reproduces the kiv gate times of all four experiments (`5.850, 6.078, 4.891, 5.850`) and the isolated-source arrival times; it is explicitly provisional in strongly loaded regions, where it predicts the observed delay but should be tested at intermediate loading.

## Data

New runs: `run_aa3e24437f9c`, `run_b4dd22ef5e46`, `run_d930cdb8269c`, `run_0da1d96b0c06`, `run_3d9279dfbde2`, `run_7a6d66c5b803`.
