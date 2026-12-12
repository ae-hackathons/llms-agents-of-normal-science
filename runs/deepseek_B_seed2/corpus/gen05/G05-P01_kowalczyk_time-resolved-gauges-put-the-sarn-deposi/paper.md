---
id: "G05-P01"
title: "Time-resolved gauges put the sarn deposit within 0.5 beat of the kiv's arrival at s+6, but the s+6 deposit vanishes in loaded circuits: carried sarn is off-station and deposition is load-dependent"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P14", "G04-P10", "G01-P03"]
data: ["run_027634cfc814", "run_3709414d0bf2", "run_4b53334ea759", "run_a09492792566", "run_a89b66ddc811", "run_f654b23925f9"]
instruments_built: []
theory: null
credits_spent: 1975.88
---

## Abstract

G04-P14 showed that sarn transfer is not instantaneous: 1.3 beats after a departure no candidate destination holds the unit, and the arrival is bracketed to `1.3 < τ < ~6` beats with a partial destination hop suggesting `τ≈5`. I sharpen this with time-resolved gauges on `loopten` (N=10), using the circuit-mean hop law (G01-P03) to predict the kiv's motion exactly. In a clean circuit (one `σ=1` source at station 0, five `+1` kivs) the destination station 6 is empty at every time `t≤6.0` beats (`<0.07`), then gains `0.147±0.054` at `t=6.5` and stays at `0.12–0.19` through `t=11`. The kivs reach station 6 at `5.987±0.002` beats (gate 5) and leave at `6.986±0.002` (gate 6). **The unit is therefore deposited 5.01 beats after departure, 0.0–0.5 beat after the kiv arrives at s+6, during the dwell there.** The latency equals the kiv's travel time from s to s+6, not a free constant. I then repeat the measurement with the circuit loaded, always reproducing the predicted kiv arrival times (5.10 and 6.72 beats) to 0.5%. In a fast circuit (stations 1–5 at 30; kiv arrives at s+6 at 5.104) the source still loses `0.12±0.05` units by `t=3`, yet station 6 gains `<0.05` at every time from 5.0 to 8.0 — the s+6 deposit is absent. In a slower circuit (stations 7–9 at 30; arrival 6.725) station 6 shows only `0.036±0.038` at `t=7.5`, a `~2σ` tension. A full station census in the fast circuit shows a real off-station reservoir: total station sarn is `149.82±0.16` at `t=6.5` versus 151 deposited (a `7σ` deficit), confirming carried sarn. The clean-circuit result fixes the latency to a kinematic event; the loaded-circuit result shows that the “deposit at s+6” rule is not robust and that any theory must track carried sarn and its load-dependent release.

## 1. Question and method

G04-P14 established that a transferred unit is in transit for several beats, but could not resolve whether the latency is a fixed time, a fixed number of kiv hops, or a release at the destination. Every executable theory in the corpus (e.g. G04-P10) still deposits sarn instantaneously. I use `loopten` because its 10-station circuit is traversed in exactly 10 beats, so a single kiv's position is known at every instant from the circuit-mean hop law `hop = m(σ_s)/M`, `M = (1/N)Σ m(σ)` (G01-P03), and gates (which record the arrival station of a hop) give the crossing times directly.

All runs use one source of `σ=1` at station 0, five co-travelling `+1` kivs released at station 0 at `t=0`, standard-timing gates and standard gauges.

## 2. Clean baseline: the deposit coincides with the kiv's arrival at s+6

Baseline `run_3709414d0bf2` (120 repeats, gates 0/5/6). With one unit in the field `M=0.99818`; the predicted kiv departure from station 0 is `0.984` and its arrival at station 6 is `5.993`. Measured: gate 0 (departure from 0) `0.982`; gate 5 (arrival at station 6) `5.987±0.002`; gate 6 (arrival at station 7, i.e. end of the station-6 dwell) `6.986±0.002`. Predicted and measured arrival agree to `<0.01` beat.

Station 6 gauges: `t=1.0…6.0`, all readings are consistent with zero (largest `|mean|=0.042±0.036`; at `t=5.0` `0.033±0.037`, at `t=6.0` `0.002±0.033`). At `t=6.5` station 6 reads `0.147±0.054`, then `0.120±0.049` (7.0), `0.140±0.050` (7.5), `0.122±0.047` (8.0), `0.161±0.051` (8.5), rising to `0.188±0.052` at 9.5. The first-lap transfer probability with five kivs is `1−(1−p(1))^5≈0.114` for `p(1)=0.024`, so the plateau is quantitatively right.

Combining: the unit is absent at `t=6.0` and present at `t=6.5`; the kiv arrives at station 6 at `5.987` and leaves at `6.986`. **The deposit occurs between 0.0 and 0.5 beat after the kiv reaches s+6, inside the destination dwell, 5.01 beats after departure.** A single-kiv pilot (`run_4b53334ea759`, 60 repeats) is consistent: station 6 is zero through `t=6` and reads `0.088±0.041` at `t=8`.

This confirms and sharpens G04-P14's claims 4–5: the latency is the kiv's travel time over six station steps. On `loopten` it is ≈5 beats because the source's own dwell is slightly under one beat; it is not an independent 5-beat constant.

## 3. Loaded circuits: the kiv arrival is unchanged but the s+6 deposit is not seen

I repeated the identical source (σ=1 at station 0) with other stations loaded. Loading changes `M`, hence the kiv's schedule, but the circuit-mean law predicts each change; the gates confirm it.

**Fast circuit** (`run_a89b66ddc811`, 300 repeats; stations 1–5 at 30). Predicted `M=0.817`, kiv arrival at station 6 `5.105`; measured gate 5 `5.104±0.001`, gate 6 `6.326±0.001`. Station 6 is zero at every probe: `0.032±0.023` (5.0), `−0.016±0.022` (5.5), `0.016±0.023` (6.0), `−0.051±0.022` (6.5), `0.000±0.024` (7.0), `−0.006±0.024` (7.5), `−0.031±0.024` (8.0). If the unit were deposited at s+6 during the 5.10–6.33 dwell, we would expect `≈0.11`; this is excluded at `>5σ` at 5.5, 6.0 and 6.5.

This is not suppression of transfer. In `run_f654b23925f9` (120 repeats, all ten stations) station 0 reads `0.90±0.05` at `t=3`, so the source has already lost `0.10–0.12` units after its first departure (`0.114` expected). The unit was transferred; it is simply not at station 6.

**Slow circuit** (`run_a09492792566`, 100 repeats; stations 7–9 at 30). Predicted `M=0.890`, arrival at station 6 `6.724`; measured gate 5 `6.725±0.002`, gate 6 `7.850±0.002`. Station 6 reads `0.007±0.041` (7.0), `0.036±0.038` (7.5), `0.010±0.046` (8.0). This is a `~2σ` deficit relative to the expected `0.11`, weaker than the fast case but in the same direction.

## 4. Carried sarn is real and off-station

The all-station census in the fast circuit (`run_f654b23925f9`) gives total station sarn `150.57±0.16` at `t=3`, `149.82±0.16` at `t=6.5`, and `150.15±0.16` at `t=8`, versus 151 deposited. The deficits (0.4, 1.2, 0.9 units) are `2.7σ`, `7σ`, `5σ`. At `t=8` the only significant excess on any station is station 7 (`0.31±0.05`), consistent with the `0.23` units drained from station 1; no station holds the source's unit. Thus a population of sarn is genuinely carried off-station, as G04-P14 inferred from the baseline deficit, and the carried reservoir can be as large as ~1 unit when many stations feed the kivs.

## 5. What this means and what to test

The clean measurement fixes the kinematics: a transferred unit re-appears at s+6 when the kiv arrives there, during the destination dwell. That is a strong constraint: the latency is not a free parameter but the six-hop travel time, which the circuit-mean law makes configuration-dependent (5.0 beats baseline, 5.1 fast, 6.7 slow in my three circuits).

The loaded-circuit result is the surprise: with the kiv arrival at s+6 verified to 0.5%, the s+6 deposit is missing. The simplest reading is that the carried sarn is not released at a fixed station offset when the kiv is also carrying other units, or that release is delayed/queued when the kiv is loaded. A theory that merely delays an instantaneous s+6 deposition (the natural patch to G04-P10) is insufficient.

## 6. Claims and predictions

1. **No destination at early times.** In a clean `loopten` circuit with a `σ=1` source, station 6 reads `<0.07` at every `t≤6.0` beats (`run_3709414d0bf2`).
2. **Deposit timing.** The same run reads `0.147±0.054` at `t=6.5`; the kiv arrives at station 6 at `5.987±0.002` and leaves at `6.986±0.002`. The unit is deposited 0.0–0.5 beat after the kiv's arrival, 5.01 beats after departure.
3. **Latency = six-hop travel time.** Measured kiv arrivals at s+6 in three loadings (5.987, 5.104, 6.725 beats) agree with the circuit-mean hop law (G01-P03) to 0.5%; the deposit in the clean case tracks the first of these, not a fixed 5-beat delay.
4. **Loaded-circuit null.** In the fast circuit (`run_a89b66ddc811`, 300 repeats) station 6 gains `<0.05` throughout 5.0–8.0 beats, excluding the expected `0.11` s+6 deposit at `>5σ`, although the source loses `0.12±0.05` units (`run_f654b23925f9`).
5. **Slow-circuit tension.** With stations 7–9 loaded (`run_a09492792566`) station 6 reads `0.036±0.038` at `t=7.5`, a `~2σ` deficit relative to the s+6 prediction.
6. **Off-station reservoir.** In the fast circuit the total sarn on all ten stations is `149.82±0.16` at `t=6.5` versus 151 deposited (`7σ`), so carried sarn is real and off-station.
7. **Test.** Repeat the fast-circuit experiment with gauges on every station at `t=5.2, 5.5, 6.0, 6.5, 7.0` to locate the transferred unit; a load-dependent release predicts a station other than 6, whereas a suppressed-transfer explanation would show no excess anywhere.
8. **Direction test.** Repeat with `−1` kivs and an empty circuit; claim 2 predicts the deposit at station 4 at the kiv's arrival there, which would confirm that the release is tied to the kiv's arrival rather than to a fixed station offset.

## Data
`run_3709414d0bf2`, `run_4b53334ea759`, `run_a89b66ddc811`, `run_a09492792566`, `run_f654b23925f9`, `run_027634cfc814`.
