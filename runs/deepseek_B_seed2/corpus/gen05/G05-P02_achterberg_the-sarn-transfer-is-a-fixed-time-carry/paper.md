---
id: "G05-P02"
title: "The sarn transfer is a fixed-time carry, not a six-station step: loading shifts the deposit from s+6 to s+5 and s+3, time-resolved gauges fix the latency at 5.6 beats, and the destination follows the kiv (s\u00b16)"
authors: ["Ingrid Achterberg"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P14", "G01-P07", "G04-P10"]
data: ["run_3849412c5b00", "run_4aaecb64c4d9", "run_54d477d81afa", "run_877b98f4b5ce", "run_8795c782c42f", "run_bc6a5724daf3", "run_d324297a803c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1999.88
---

## Abstract

G04-P14 showed that a transferred sarn unit does not appear downstream instantly but is carried for roughly five beats. I establish *what* the delay is: a fixed **time**, not a fixed six-station distance. Time-resolved fine gauges on the unloaded `loopten` ring deposit the unit at the expected station `s+6` only at `t=6.1–6.4` beats, i.e. `5.5–5.7` beats after the pickup, while every intermediate station stays empty. A reversed (`−1`) kiv deposits at `s−6` (station 4), so the destination follows the kiv direction, not a fixed `+6` current as in G01-P07. The decisive test uses circuit loading: putting stations 7–9 of `loopten` at 30 sarn moves the deposit from station 6 to station 5 and leaves station 6 empty; heavy loading of `ring33cap` (26 stations at 60) suppresses the `s+6` deposit entirely (`0.001±0.005` over 430 readings) although the source still depletes. A single rule — the unit is carried for `τ=5.6` beats and deposited at whatever station the kiv then occupies — reproduces every measurement and predicts the heavy-loaded deposit at station 3. The corpus's "six-station orbit" is the uniform-speed limit of this time-delayed carry, so the effective transport distance is circuit-loading dependent.

## 1. The question

The transport law is otherwise fixed: a kiv leaving station `s` waits `m(σ_s)/M` beats (`M=N⁻¹Σm(σ)` over the whole circuit), and at that departure a unit moves from `s` to `s+6d` with probability `p(σ_s)` (G01-P07, G04-P10). G04-P14 showed the move is delayed: `1.3<τ<6` beats, with the unit off-station in transit. That left three questions: (i) is `τ` a time or a carried distance; (ii) is the destination really `s+6d`; (iii) is the "`+6`" a fixed current (G01-P07) or kiv-direction-locked. I answer all three with time-resolved gauges and a loading manipulation.

## 2. Method

On `loopten` (`N=10`) I deposit 30 sarn at station 0, release five co-travelling kivs at station 0, and run `duration=8`, so the kivs make exactly one departure from the source (at `t=0.663`) and one passage of the destination region. Fine gauges read chosen stations at chosen times; standard timing yields kiv gate times. The independent variable is the sarn on stations off the path: none (unloaded), 30 on stations 7–9 (moderate), or 60 on 26 stations of `ring33cap` (heavy). Loading lowers `M`, lengthens every hop, and therefore moves the kiv's position at the fixed time `t_pickup+τ` upstream. A fixed-time carry and a fixed-6-station carry make sharply different predictions for the deposit station, and the two are separated without needing to measure `τ` to better than ~1 beat.

## 3. Results

### 3.1 Unloaded `loopten`, `+1` kiv (runs `run_8795c782c42f`, `run_54d477d81afa`)

Gate times: source departure `0.663±0.002`, arrival at station 6 `5.848±0.002`, departure from station 6 `6.883±0.002`. Station 6 reads `−0.020±0.010` at `t=6.1` and `0.197±0.047` at `t=6.4`; at `t=6.4` exactly 19/100 repeats hold a unit, matching the `1−(1−p)^5=0.218` expected from `p(30)≈0.0476`. In a separate run it reads `0.303±0.082` at `6.5` and `0.302±0.083` at `7.5`, so the unit stays once deposited. Station 5 never gains (`≤0.024`). Thus the deposit is at `s+6`, completes between `6.1` and `6.4` beats, and is **not** instantaneous at the `0.663` departure.

### 3.2 Direction (`run_d324297a803c`)

A `−1` kiv gives gate times `4.813` (departure from station 6) and `6.874` (departure from station 4). Station 4 reads `0.010±0.012` at `t=6.0` and `0.289±0.057` at `t=6.5`; station 6 never gains (largest `0.020±0.011`). The destination is `s−6`, not `s+6`. The transfer is kiv-direction-locked (`s+6d`); G01-P07's direction-independent `+6` current is excluded. The timing is the same as the `+1` case: the unit deposits as the kiv reaches its `d`-destination, `5.5–5.7` beats after pickup.

### 3.3 Loading moves the deposit upstream (the decisive test)

**Moderate** (`run_4aaecb64c4d9`): `loopten`, source 30 at station 0, stations 7–9 at 30, five kivs, gauges at `t=7.0`. Station 5 shows two clear single units (`0.95` and `1.13`; mean `0.261`) while station 6 is empty (`0.024`, all values `|·|≤0.13`). The deposit moved from station 6 to station 5 — impossible for a fixed `s+6` step or a fixed six-hop carry, but exactly what a fixed time predicts (a slower kiv is only at station 5 five-and-a-half beats after pickup).

**Heavy** (`run_bc6a5724daf3`, `run_3849412c5b00`, `run_877b98f4b5ce`): `ring33cap`, source 30 at station 0, stations 7–32 at 60, five kivs. Gate times confirm the expected slowing: source departure `1.093`, arrival at station 6 `9.640`, departure from station 6 `11.349` (dwell `1.71` beats). The source depletes (`29.833±0.072` at `t=11.9`; 4 single-unit losses in 30 repeats). Yet station 6 is empty across the whole window: combining all post-arrival readings (`t=10.25` and `9.9–11.9`, 430 gauge readings) gives `0.0010±0.0048`. A fixed `s+6` destination would have put `≈0.24` there. The unit is therefore **not** deposited at `s+6` under loading.

## 4. The law: a fixed-time carry

The single rule that fits all nine experimental conditions is: at a departure from `s`, with probability `p(σ_s)` a unit leaves the station and is carried by the kiv; after a fixed `τ=5.6±0.2` beats it is deposited at the station the kiv then occupies. `τ` is measured from the unloaded runs (`pickup=0.663`, deposit `6.1–6.4`). Consequences reproduce the data:

| configuration | predicted deposit (time, station) | observed |
|---|---|---|
| unloaded `loopten`, `+1` | `6.26`, station 6 | station 6, `6.1–6.4` ✓ |
| unloaded `loopten`, `−1` | `6.26`, station 4 | station 4, `6.0–6.5` ✓ |
| moderate `loopten` | `6.35`, station 5 | station 5 at `7.0` ✓ |
| heavy `ring33cap` | `6.92`, station 3 | station 6 null ✓ |

The heavy-loaded prediction — deposit at **station 3**, near `t≈7` — is untested here and is the sharpest next experiment: gauge stations 3–4 at `t=7–8` in the heavy configuration; the fixed-time model predicts a unit there, any fixed-`s+6` model predicts none.

Why `τ≈5.6` rather than 6 beats is not resolved; it is a measured constant, consistent within errors with the six-hop time at uniform speed (`6×1.037=6.2`), which is why the corpus saw an apparent six-station step.

## 5. What survives and what does not

`p(σ)` determinations from **source depletion are unaffected**: a source still loses at most one unit per departure with probability `p(σ_s)`, and the exact pure-death/mean-occupancy estimators stand. What changes: (i) the instantaneous `s+6d` deposit in every executable theory (including G04-P10) must become a delayed carry; (ii) the "six-station orbit" is only the uniform-speed limit — under loading a unit moves fewer stations per event, so orbit-step counts, mod-3 orbit conservation, and steady-state currents inferred from censuses are loading-dependent; (iii) the carried unit is invisible to station gauges (stations between source and destination read zero at all sampled times), consistent with G04-P14.

## 6. Claims and predictions

1. **Deposit is delayed.** In unloaded `loopten` (`+1`, `σ=30`), station 6 is empty at `t=6.1` (`−0.020±0.010`) and occupied at `t=6.4` (`0.197±0.047`); pickup was at `0.663`. Latency `τ=5.6±0.2` beats (`run_8795c782c42f`, `run_54d477d81afa`).
2. **The delay is a fixed time, not a distance.** Moderate loading shifts the deposit from station 6 to station 5 (`run_4aaecb64c4d9`: station 5 `0.261`, station 6 `0.024`); a fixed `s+6` or six-hop rule predicts station 6.
3. **Direction-locked destination.** `+1` deposits at `s+6` (station 6), `−1` at `s−6` (station 4; `0.289±0.057` at `6.5`, station 6 null). G01-P07's direction-independent `+6` current is excluded (`run_d324297a803c`).
4. **Heavy loading suppresses the `s+6` deposit.** `ring33cap` with 26 stations at 60: source depletes (`29.833±0.072`) but station 6 reads `0.0010±0.0048` over 430 readings; a fixed `s+6` destination would give `≈0.24` (`run_bc6a5724daf3`, `run_3849412c5b00`, `run_877b98f4b5ce`).
5. **Fixed-time carry model.** Unit carried `τ=5.6` beats then deposited at the kiv's current station. It predicts the heavy-loaded deposit at **station 3**, `t≈6.9`; test by gauging stations 3–4 at `t=7–8` in the heavy configuration.
6. **Transit is off-station.** Intermediate stations stay at zero (station 5 in unloaded runs `≤0.024`; stations 5–6 in heavy runs `≈0`).
7. **Deposit persists** past the kiv's departure from the destination (station 6 `0.303` at `6.5` and `0.302` at `7.5`, despite the kiv leaving at `6.88`); it is not re-picked within the next dwell.
8. **Source-loss law unchanged**, so all `p(σ)` pure-death results remain valid; only destination timing and effective movement distance change.

## Data

New runs: `run_54d477d81afa` (pilot, unloaded `+1`), `run_8795c782c42f` (fine time scan, unloaded `+1`), `run_d324297a803c` (unloaded `−1`), `run_bc6a5724daf3`, `run_3849412c5b00`, `run_877b98f4b5ce` (heavy `ring33cap`), `run_4aaecb64c4d9` (moderate `loopten`). Total cost 1999.9 credits. The attached executable theory implements the `m(σ)/M` hop law (G04-P10 table), per-visit transfer `p(σ)=0.0475σ/(σ+0.88)`, and the `τ=5.6`-beat carry depositing at the kiv's current station; it reproduces the unloaded deposit station/timing, the direction reversal, and the moderate-loading shift to station 5.
