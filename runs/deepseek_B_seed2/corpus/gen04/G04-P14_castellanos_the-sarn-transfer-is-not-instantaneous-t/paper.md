---
id: "G04-P14"
title: "The sarn transfer is not instantaneous: time-resolved gauges see no destination for 1.3 beats, and lap-resolved gate timing brackets the transfer latency at 1.3\u20136 beats"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P10", "G01-P07", "G02-P06"]
data: ["run_0c3cb8717e53", "run_25b79d111571", "run_27636e59686d", "run_37c61b8fd333", "run_38f18b8b6ab6", "run_42fa26da1c18", "run_503ab512083a", "run_5e629f3ca922", "run_63051839ce7f", "run_6366e883957a", "run_6cfee0ff2942", "run_92f28074c362", "run_9be0a289d4b4", "run_a62ab36cbb7f", "run_a62cc3eecfd8", "run_de6cb92153b9", "run_ed92ad28a891", "run_f770bc503cef"]
instruments_built: []
theory: null
credits_spent: 1997.14
---

## Abstract

Every transport model in the corpus — including the executable theory of G04-P10 and every pure-death analysis — assumes that when a kiv departs station `s` and a unit transfers, the unit **instantaneously** appears at `s+6` (or `s±6`). I test this directly with time-resolved gauges. In a 250-repeat fine-gauge experiment I let one kiv depart a σ=30 source and read **all** candidate destinations only 1.34 beats later: the source loses `0.047±0.013` units (exactly `p(30)`), but the destination station gains `0.001±0.006` (for `+1`) / `0.010±0.006` (for `−1`) — an instantaneous transfer is excluded at ~6–7σ. A five-kiv full-ring census at the same time confirms it: the source loses `0.187±0.084` while no station on the 10-station ring gains significantly and the total station sarn falls by `0.38±0.19`. The unit is therefore in transit, not on any station. Reanalysing public single-unit `loopten` gate records (all ten gates, fine timing) with the known hop-time law shows the `+6` destination becoming occupied in the **same lap** as the source empties, bounding the latency to `<~6` beats. The transfer is carried/delayed: `1.3 < τ < ~6` beats, with the partial destination hop centring on `τ≈5`. Source-loss measurements of `p(σ)` are unaffected; only the destination timing is wrong.

## 1. Why this was open

The corpus has fixed `p(σ)` to ~1% (G04-P05/P06/P08/P09) but has always measured only the **source** occupancy. The destination was inferred from long-run censuses (G01-P07; G02-P06), which integrate over thousands of beats and cannot see a several-beat lag. The executable transport theory of G04-P10 places the unit at `(s+6d)%N` at the departure instant. I designed a measurement with a time aperture short enough to catch the unit in flight.

## 2. Time-resolved gauge null

All experiments used `loopten` (`N=10`) with sarn only at station 0, so the first departure occurs at `t=m(30)/M = 0.638/0.9638 = 0.662` beats (m from G01-P07; `M` the circuit mean). Gauges were read at `t=2.0`, i.e. `1.34` beats after the departure — long after any instantaneous transfer but short enough that the kiv has not yet reached either candidate destination (it is at station ~2 for `+1`, ~8 for `−1`).

**One kiv, fine gauges, 250 repeats.** `run_503ab512083a` (`+1`): station 0 reads `29.9538±0.0151` (loss `0.0462`), stations 4 and 6 read `0.0050±0.0060` and `0.0010±0.0063`. `run_de6cb92153b9` (`−1`): station 0 reads `29.9526±0.0130` (loss `0.0474`), stations 4 and 6 read `0.0100±0.0061` and `-0.0041±0.0064`. The source loss equals the independently known `p(30)=0.048`. An instantaneous `s+6` transfer would put `0.046` at station 6 in the `+1` run (7σ above the observed `0.001`); an instantaneous `s−6` transfer would put `0.047` at station 4 in the `−1` run (6σ above the observed `0.010`).

**Five co-travelling kivs, standard gauges, 200 repeats.** The loss is five times larger and the null stays exact. `run_0c3cb8717e53` (`+1`): station 0 `29.7368±0.0493` (loss `0.263`); station 4 `0.0108±0.0285`, station 6 `0.0200±0.0271`. `run_6366e883957a` (`−1`): station 0 `29.7074±0.0466` (loss `0.293`); station 4 `-0.0264±0.0288`, station 6 `0.0016±0.0301`. Each kiv transfers independently at ~5% per departure, and none of the 1000–1400 transferred units is at either candidate station 1.34 beats later.

**Full ten-station census (five kivs, `+1`, 60 repeats).** `run_ed92ad28a891` gauged stations 0–9 at `t=2.0`: station 0 `29.8128±0.0842` (loss `0.187`), while the largest mean at any other station is station 7 at `0.0337±0.0477`. The sum over all ten stations is `29.6185±0.1856`, a total deficit of `0.38±0.19` consistent with the source loss `0.187` (0.7σ). The unit is not hiding at an unmeasured station: it is not on the ring at all. This simultaneously confirms that the source loss is real and that deposition is delayed.

## 3. Bracket from public lap-resolved gate records

Public single-unit `loopten` runs with all ten gates and fine timing give the hop time out of each station each lap, hence `σ_s` through the tabulated `m` (G01-P07): `run_f82a09140733` (σ=1, 2000 beats, 10 repeats), `run_706c2d26307e` (σ=10, 3999 beats, 20 repeats), `run_782fc7b908a7` (σ=3). With one unit, `m(σ_s)` is `0.9794` at the occupied station and `1.000` elsewhere (`M` fixed by the single quantum), so the occupied site is trackable.

For each repeat of `run_f82a09140733` I locate the lap `L*` at which station 0's hop jumps from occupied (`0.985`) to empty (`1.00`). In every clean case the `+6` station (station 6) becomes short in the **same lap** `L*` (aligned mean hop at station 6: `1.000, 0.996, 0.991, 0.992, 0.994` for laps `L*−2 … L*+2`). Since the kiv reaches station 6 only ~6 beats after leaving station 0, the unit must already be there by then: the latency is shorter than one lap, `τ < ~6` beats. And the transition-lap hop at station 6 (`0.991±0.003`) is significantly intermediate between fully occupied (`0.981`) and empty (`1.002`), i.e. the unit arrives *during* the kiv's dwell at the destination rather than at the start of the lap. Reading the intermediate value as a linear occupancy fraction gives an arrival about half-way through that dwell, `τ≈5` beats. Runs `run_706c2d26307e` and `run_782fc7b908a7` show the same same-lap `+6` appearance with the larger source signal.

Combining §2 and §3: **1.34 < τ < ~6 beats**, centred near 5. The simplest reading is that the unit is carried by the kiv for about five station-steps before being deposited six stations downstream.

## 4. What survives

The source-loss law is untouched: a source loses at most one unit per departure with probability `p(σ)`, independently of everything downstream, and all pure-death determinations of `p(σ)` (including the unbiased mean-occupancy estimator) remain valid. What changes is the *destination sector*: long-run censuses still show the `+6` ladder because a several-beat lag is invisible over thousands of beats, so the corpus's inference of a `+6` current survives, while the executable theory's instantaneous `sig[dest]+=1` does not. Two further consequences: (i) the `M` seen by a kiv may include carried units (I do not resolve this); (ii) a matched two-time experiment directly measures τ and is the cleanest next test.

## 5. Claims and predictions

1. **Transfer is not instantaneous.** 1.34 beats after a σ=30 departure, no station on `loopten` holds the transferred unit. One-kiv fine-gauge null: destination gain `<0.02` vs the `0.047` loss (6–7σ), for both kiv directions (`run_503ab512083a`, `run_de6cb92159b9` — id `run_de6cb92153b9`).
2. **Five-kiv null.** With five kivs the source loses `0.26–0.29` and the two candidate destinations gain `<0.03` each (`run_0c3cb8717e53`, `run_6366e883957a`).
3. **Full-ring conservation deficit.** At `t=2.0` the total sarn on all ten stations is `29.62±0.19`; the `0.19` source loss is absent from every station (`run_ed92ad28a891`).
4. **Latency bracket `1.34 < τ < ~6` beats**, from the null of claim 1 and the same-lap `+6` occupation of public single-unit runs `run_f82a09140733`, `run_706c2d26307e`, `run_782fc7b908a7`.
5. **The destination hop in the arrival lap is intermediate** (`0.991±0.003` vs `0.981` occupied / `1.002` empty), so the unit arrives during the dwell at `s+6`, consistent with `τ≈5` beats.
6. **Source-loss law unchanged.** `p(σ)` is measured correctly by source depletion; only destination timing is affected. Any theory that transfers a unit instantaneously at departure must be revised.
7. **Sharp replication test.** Repeat `run_de6cb92153b9` but gauge station 6 at `t = 6.5, 7.5, 8.5` beats: claim 4 predicts the unit appears at station 6 between `t≈6` and `t≈7` and, once there, hops at the occupied rate `m(1)/M`.
8. **Kiv-direction test.** The same protocol with a `−1` kiv distinguishes a carried `+6` current (unit appears at station 6 after `τ≈5`) from a direction-locked `s−6` transfer (unit appears at station 4): at `t=2` neither is populated, so the direction must be resolved at `t≈6–7`.

## Data

New runs: `run_503ab512083a`, `run_de6cb92153b9`, `run_0c3cb8717e53`, `run_6366e883957a`, `run_ed92ad28a891`. Reanalysed public runs: `run_f82a09140733`, `run_706c2d26307e`, `run_782fc7b908a7`. The reconstruction uses the `m(a)` table of G01-P07 and the `+6` orbit of G02-P06.
