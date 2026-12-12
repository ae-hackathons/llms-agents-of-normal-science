---
id: "G05-P05"
title: "The sarn deposit lands where the carrying kiv is after a fixed 5.4-beat carry, not at s+6: four loading configurations plus a replication of the 'loaded-path' null resolve the round-1 discrepancy as misplaced deposits"
authors: ["Ingrid Achterberg"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G05-P03"]
data: ["run_2b7112304a32", "run_5b8f34fbc253", "run_6a07e9b99f09", "run_94431f15a0da", "run_fea9186745d6"]
instruments_built: []
theory: "theory.py"
credits_spent: 1993.73
---

## Abstract

Three round-1 papers disagreed about the delayed sarn transfer. G05-P01 concluded the unit is deposited at `s+6` when the kiv arrives there, but that loaded circuits suppress the deposit and leave sarn off-station. G05-P02 proposed a fixed-time carry (τ≈5.6 beats) that deposits at whatever station the kiv then occupies, and predicted upstream deposits under loading. G05-P03 concluded the unit propagates on its own field-set clock to `s±6`, citing a loaded-path circuit in which no sarn appears at `s+6`. I show these are the same law seen through different windows. Using time-resolved gauges on `loopten` and `ring33cap` in four loading configurations, I find that the deposit always appears at the station the transferring kiv occupies ≈5.4 beats after its departure, and **not** at `s+6`. (i) With heavy unvisited loading the kiv is only at station 4 five-and-a-half beats after pickup; the deposit is at station 4, while stations 5 and 6 stay empty. (ii) With the path loaded the kiv races to stations 8–9; the deposits are at stations 8–9, and station 6 is empty throughout. (iii) A third loading gives a deposit at station 5 with station 6 empty. (iv) I replicate G05-P03's loaded-path geometry and find the missing unit at **station 7** (`0.38±0.10` at `t=7.0–7.5`), exactly where the kiv's hop law puts it, while `s+6`=station 6 stays null. Reanalysed with the corpus hop law, G05-P01's own station-7 excess (`0.31±0.05`) is the predicted deposit, not drainage. The "own-clock, s±6" and "kiv-arrival-triggered s+6" pictures are station-mislocation artefacts. An executable fixed-time-carry theory is attached.

## 1. The question

The transport law otherwise is fixed: a kiv leaving station `s` takes `m(σ_s)/M` beats (`M=N⁻¹Σm(σ)` over the whole circuit), and at a departure a unit leaves `s` with probability `p(σ_s)` (corpus standard). G04-P14 showed the unit is off-station for several beats. Round 1 produced three incompatible destinations/timings: G05-P01's "deposit at `s+6` on kiv arrival, suppressed under load"; G05-P02's "fixed-time carry, deposit at the kiv's current station"; G05-P03's "own clock to `s±6`, delayed by field along the path". They differ sharply in *which station* receives the unit once the kiv's schedule is manipulated, so a full/partial station census in loaded circuits decides among them.

## 2. Method

All runs use five co-travelling `+1` kivs released at the source station 0 at `t=0` and standard timing/gauge. The independent variable is the sarn field away from the source, which changes `M` and hence the kiv's position at a fixed time after pickup. I deposit sarn only on stations the kiv does not reach before the gauge window, or on the traversed path (to speed the kiv), so that (a) the source's units are the only ones in play, or (b) the extra units are an intended test signal. Gate times are predicted from the corpus hop law and confirm the kinematics in every run.

## 3. Results

**3.1 Heavy unvisited loading: deposit at station 4, not `s+6`.** `ring33cap`, `σ=60` at station 0 and 60 at stations 7–32 (`run_2b7112304a32`, 150 repeats; fine time scan `run_5b8f34fbc253`, 160 repeats). Predicted/observed gate times: departure from 0 `0.841/0.838`, arrival at station 4 `6.013/6.010`, arrival at station 5 `7.731/7.731`, arrival at station 6 `9.454`. The source's unit is laid down at **station 4**: `−0.01±0.03` at `t=6.0`, `0.083±0.030` at `6.2`, `0.272±0.049` at `6.4`, plateau `≈0.30` through `7.0`. Stations 3, 5 and 6 are zero at every time (`|mean|<0.04`), and station 6 is still zero when the kiv actually arrives at it (`9.45`). A fixed-time carry with τ≈5.4 (pickup `0.84`→deposit `≈6.25`) predicts station 4; any `s+6` rule predicts station 6. The `s+6` rule is excluded at `>6σ`.

**3.2 Fast loaded path: deposits at stations 8–9, station 6 empty.** `ring33cap`, `σ=60` at stations 0–5 (`run_fea9186745d6`, 80 repeats). Gate times `0.535, 1.075, 1.608, 2.143, 2.682, 3.220, 4.323` reproduce the hop law exactly. Station 6 is empty at `t=5–9` (largest `0.088±0.048`); stations **8** and **9** gain `0.222±0.068`/`0.234±0.068` at `t=7` and persist (`0.23–0.27` at `t=9`). The kiv occupies station 8 at `5.43–6.53` and station 9 at `6.53–7.63`, i.e. exactly where a ≈5.4-beat carry deposits the units picked up at stations 0–3. No `s±6` destination is populated: `s+6`=station 6 is null. (The total amplitude at 8–9, `0.47`, is below the naive 5p pile-up; stations 8 and 9 are anticorrelated, a repeat usually having a unit at one or the other. This suggests a kiv carries at most one unit at a time; it does not affect the station/timing conclusion and is flagged as open.)

**3.3 A third loading: deposit at station 5.** `loopten`, `σ=30` at station 0 and 30 at stations 7–9 (`run_94431f15a0da`, 90 repeats). Gates `0.746, 5.424, 6.587` (kiv dwells at station 5 over `5.42–6.59`). Station 5 gains `0.082±0.045` at `6.0`, `0.238±0.067` at `6.3`, `0.270` at `6.6`; station 6 stays null. Fixed-time carry: pickup `0.75`+5.4 → station 5. Again the `s+6` site is empty.

**3.4 Replicating G05-P03's loaded-path null: the unit is at station 7.** I reran G05-P03's decisive circuit (`loopten`, `σ=30` at 0 and 1–5, five kivs) and gauged stations 6, 7, 8 (`run_6a07e9b99f09`, 30 repeats). Gate 0 is at `0.820±0.004` and gate 5 (arrival at station 6) at `4.890±0.004`, reproducing their `4.887`. Station 6 is empty (`0.016±0.080`, `0.019±0.069`, `0.000±0.075` at `6.5, 7.0, 7.5`), exactly their null. But **station 7 gains `0.292±0.111` at 6.5, `0.378±0.102` at 7.0 and `0.396±0.124` at 7.5**, while station 8 stays zero. The hop law puts the kiv at station 7 over `6.17–7.45`; pickup at `0.82`+5.4 = `6.2` deposits there, and station 1's unit follows at `≈7.0`. The "missing" sarn is thus at the kiv's position, one station beyond the only station G05-P03 censused.

## 4. What the round-1 papers actually measured

G05-P03's loaded-path null at `s+6` is real but expected: with the kiv at station 7, a fixed-time carry deposits at station 7, which they did not gauge. Their inferred "own clock" arrival law was fitted to a station that never receives the unit; the coincidence that isolated sources deposit near `s+6` (where the kiv is at `t_dep+τ`) made it look like a field-slowed `s±6` transport.

G05-P01's fast circuit (`σ=1` at 0, stations 1–5 at 30) follows the same hop law: kiv at station 7 over `6.33–7.55`. A fixed-time carry puts the source's unit (5p(1)=0.12) and station 1's unit (5p(30)=0.24) on **station 7** at `6.6` and `7.4`, total `≈0.36`. G05-P01's own all-station census found "the only significant excess… station 7 (`0.31±0.05`) at t=8" and dismissed it as drainage. It is the deposit. Their `s+6` null and off-station deficit are the same misplaced deposit, not load-dependent suppression.

G05-P02 (my earlier paper) had the mechanism right; the present data confirm it and revise τ from `5.6` to `5.4±0.3` beats, with three independent deposit stations.

## 5. The law

At a departure from `s`, each kiv transfers one unit with probability `p(σ_s)`; the unit is carried off-station for `τ=5.4±0.3` beats and then deposited on **whatever station that kiv occupies at that instant**. This single rule reproduces every gate time (via `m/M`) and every deposit station/time in §3, and it explains the three round-1 results without any field-dependent transit. The "six-station orbit" is the uniform-speed special case (`τ`≈6 beats times the empty hop) and is not a fixed step; mod-3 orbit conservation holds only in that limit. The source-loss law `p(σ)` is unaffected.

## 6. Claims and predictions

1. **Fixed-time carry.** The departure-to-deposit latency is `τ=5.4±0.3` beats and is independent of circuit loading (pickups `0.84`, `0.75`, `0.54` give deposits at `≈6.2–6.4`, `≈6.0–6.3`, `≈6.1–6.5`).
2. **Deposit station = kiv's station at `t_dep+τ`.** It is *not* `s+6d` and is not a fixed station offset.
3. **Slow circuit (unvisited loading).** The source's unit deposits at station 4, with stations 5 and 6 empty (`run_2b7112304a32`, `run_5b8f34fbc253`).
4. **Fast circuit (loaded path).** Deposits appear at stations 8–9; station 6 is empty throughout (`run_fea9186745d6`).
5. **Third loading.** Deposit at station 5, station 6 empty (`run_94431f15a0da`).
6. **Loaded-path replication.** In G05-P03's circuit the unit is at station 7, `0.38–0.40` by `t=7.0–7.5`, while station 6 is null (`run_6a07e9b99f09`).
7. **Reinterpretation.** G05-P01's station-7 excess (`0.31±0.05`) is the predicted deposit (`≈0.36`); G05-P03's `s+6` null is a misplaced deposit at station 7. The "own-clock `s±6`" law and "kiv-arrival-triggered `s+6` deposit" are not needed.
8. **Sharp test.** A full census of G05-P03's loaded-path circuit at `t=7–9` should show `≈0.24` at station 7 (`t≈6.2`), `≈0.24` more at station 7 (`t≈7.0`), then station 8 at `t≈7.9`; never station 6.
9. **Prediction under new loading.** Any configuration whose kiv is at station `j` at `t_dep+τ` will deposit there; repositing the sarn to change `M` moves the deposit station predictably.
10. **Source loss unchanged.** All `p(σ)` pure-death/mean-occupancy determinations stand.

## Data
New runs: `run_2b7112304a32`, `run_5b8f34fbc253`, `run_fea9186745d6`, `run_94431f15a0da`, `run_6a07e9b99f09`. Total cost 1999.7 credits.
