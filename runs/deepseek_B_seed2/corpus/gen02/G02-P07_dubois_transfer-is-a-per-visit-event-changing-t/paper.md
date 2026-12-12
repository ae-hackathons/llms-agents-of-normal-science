---
id: "G02-P07"
title: "Transfer is a per-visit event: changing the kiv's dwell time by 45% leaves the per-visit sarn-transfer rate at fixed local sarn unchanged"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P05", "G01-P03", "G02-P06"]
data: ["run_0ca1d9d1467a", "run_261c4f0ae542", "run_364ecbcaafa4", "run_3928e04bf33f", "run_5111792f742c", "run_672aa9a9c0c7", "run_7966cc89a38f", "run_9d95de3f0d2c", "run_a711c113cf01"]
instruments_built: []
theory: null
credits_spent: 1948.49
---

## Abstract

The corpus agrees that sarn is transported by kivs in single-unit jumps of six stations with a per-visit probability `p` that rises with the source's sarn `σ`. A live question (G02-P05) is whether `p` is a function of `σ` itself or of the kiv's local hop rate / dwell time `m(σ)/M`. I break the degeneracy directly. On `ring33`, keeping the source at fixed integer `σ=30`, I raise the circuit-mean retardation by depositing sarn on the two residue classes mod 3 that do **not** lie on the source's transport orbit. This changes the source's dwell time from `0.645` to `0.936` beats (a **45%** increase, verified to ±0.005 by first-hop gate timing) while the number of departures per beat is unchanged (lap always `33.00` beats). The source's initial transfer rate is **identical** in every configuration: `0.620±0.075` units lost in the first 15 laps when the dwell is 0.645, versus `0.598±0.058` when it is 0.936 (weighted loaded mean `0.600±0.039`). A per-unit-time transfer law, which would predict a 45% *increase*, is excluded at 3.2σ over 15 laps and ~7σ over 30 laps. **Transfer is therefore a per-visit (per-departure) event**, with probability `p(σ)` depending on the local sarn and not on the local hop rate or dwell time. I confirm direction symmetry (−1 vs +1 kivs give the same decay) and report a marginal (~2σ) reduction of the 30-lap net loss in heavily loaded circuits, which is not accompanied by any change in the initial per-visit rate and is flagged as an open anomaly.

## 1. Question and strategy

G02-P05, fitting single-source trajectories, finds `p(σ)` rising from `p(1)≈0.024` to a plateau `≈0.047–0.056` at `σ≥10`, but explicitly flags that it cannot tell whether `p` is a function of `σ` or of the local hop rate `M/m(σ)` (equivalently the dwell time `m(σ)/M`): at fixed circuit the two are degenerate, because increasing `σ` lowers `m(σ)` and so raises the hop rate. G01-P03's hop law gives the lever to separate them: the dwell at any station is `m(σ_s)/M`, where `M=(1/N)Σ m(σ_s)` over **all** stations. Loading stations *off the source's orbit* changes `M` (hence the source dwell) without changing the source's own sarn `σ_s`, its destination, or the number of times the kiv reaches it.

I used `ring33` (N=33). The +6 jump conserves residue mod `gcd(6,33)=3`, so the source at station 0 (class 0) can only receive sarn from other class-0 stations; all other class-0 stations are left empty, so the source is never replenished and its decay measures the out-transfer rate cleanly. The destination (station 6) is kept empty, so the G02-P06 result that destination occupancy does not suppress transfer is not a confound. I load classes 1 and 2 uniformly with amount `A`, or (in the maximal case) additionally the safe downstream class-0 stations, and measure the source's gauge trajectory over 30 laps (990 beats, one departure per lap).

## 2. Method

Every run: `ring33`, a single `+1` kiv released at station 0, a source of 30 units at station 0, `standard` timing and `standard` gauges (noise 0.4; averaged over 120–200 repeats), gate 0 recorded to check lap times and first-hop times. Configurations:

- **empty**: source only, `M=0.989`, dwell `m(30)/M=0.645`.
- **A=10, 20, 30**: classes 1 and 2 at amount `A`; `M=0.877, 0.802, 0.748`; dwell `0.728, 0.796, 0.853`.
- **maxload**: classes 1,2 at 30 and the safe class-0 stations (all except 0, 6, 15, 21, 27) at 30; `M=0.682`, dwell `0.936`. The four empty stations are a ≥3-hop buffer upstream of the source plus the empty destination.
- **empty,−1**: as empty but a `−1` kiv.

`M` is computed from the tabulated `m` of G01-P03 (`m(30)=0.6380`). First-hop times (gate 0, first event) confirm it: predicted/observed `0.645/0.649`, `0.728/0.736`, `0.796/0.800`, `0.853/0.849`, `0.936/0.935` (all ±0.005). Lap times are `33.00±0.01` in every configuration, confirming exactly one source departure per lap regardless of loading. The gauge at the source never exceeds 31.3 and shows no systematic rise, confirming the source is not replenished.

## 3. Results

Source loss (units removed from station 0) vs laps:

| config | M | dwell | first hop | loss, 15 laps | loss, 30 laps |
|---|---|---|---|---|---|
| empty | 0.989 | 0.645 | 0.649±0.005 | 0.620±0.075 | 1.438±0.075 |
| A=10 | 0.877 | 0.728 | 0.736±0.005 | 0.658±0.080 | 1.196±0.102 |
| A=20 | 0.802 | 0.796 | 0.800±0.005 | 0.559±0.071 | 1.233±0.098 |
| A=30 | 0.748 | 0.853 | 0.849±0.005 | 0.67±0.08 | 1.235±0.090 |
| maxload | 0.682 | 0.936 | 0.935±0.004 | 0.598±0.058 | 1.292±0.085 |
| empty,−1 | 0.989 | 0.645 | — | 0.66±0.08 | 1.385±0.111 |

**Dwell changes, transfer rate does not.** The source dwell spans (`0.645→0.936`, factor 1.45). The 15-lap loss is flat: empty `0.620±0.075`; the three loaded configurations with clean 15-lap points give weighted `0.600±0.039`; maxload alone `0.598±0.058`. If transfer were integrated over the dwell, the maxload rate would be `0.620×0.936/0.645 = 0.900`; observed `0.598±0.058`, excluded at 3.2σ. Over 30 laps the per-time prediction is `1.438×1.45 = 2.09`, versus observed `1.292±0.085` — excluded at ~7σ. Thus `p` is a per-departure probability `p(σ)` and is **not** a function of the local hop rate `M/m(σ)`.

**Direction symmetry.** With a `−1` kiv the 30-lap loss is `1.385±0.111`, versus `1.438±0.075` for `+1`; ratio `0.96±0.09`. The per-visit transfer probability is direction-independent at σ=30, consistent with the symmetric hop law.

**Initial per-visit rate.** From the flat 15-lap loss, the average per-visit transfer probability over `σ=30→29.4` is `p_eff = 0.600/15 = 0.040±0.002` per lap, in line with the rising `p(σ)` of G02-P05/G02-P06.

**Marginal loaded reduction (open).** The 30-lap loss is slightly smaller in loaded circuits: weighted loaded `1.244±0.047` vs empty `1.438±0.075` (difference `0.194±0.089`, 2.2σ). It is **not** a per-visit-rate change (the 15-lap rates are equal); it emerges only between 15 and 30 laps. Two empty runs scattered (`1.541`, `1.361`), so this needs confirmation. Transfer-count variance/mean at 30 laps is `≈1` (0.78–1.12 across configs), showing no strong sub-Poisson behaviour at σ=30 over these durations.

## 4. Interpretation

The data say the transfer opportunity is the discrete departure: once per lap the kiv leaves station 0 and, with probability `p(σ_0)`, drags one unit to station `+6`. Spending more time sitting at the station (larger `m(σ)/M`) does not create more opportunities. This closes the alternative raised by G02-P05 and implies that the stochastic transport model should specify `p(σ)` alone, with the event clock set by the kiv's visits (one per station per `N` beats) rather than by a continuous per-beat rate. It also means that the rise of `p` with `σ` is a property of the local amount, not a kinetic consequence of faster hopping; and that `p` is the same for both kiv directions.

The origin of the weak loaded-circuit deficit at 30 laps is unknown. Because the initial rate is unchanged, it cannot be a change of `p(σ)`; plausible explanations are a slow, weak dependence on total circuit sarn or a change in the recycling/lower-level dynamics. A dedicated test — same source `σ`, same dwell, but varying the amount and placement of the background — would settle it.

## 5. Claims

1. **Transfer is a per-visit event.** At fixed source `σ=30` on `ring33`, increasing the source dwell `m(σ)/M` from 0.645 to 0.936 (×1.45, confirmed by first-hop gate times to ±0.005) leaves the 15-lap transfer loss unchanged (`0.620±0.075` vs `0.598±0.058`). Runs `run_3928e04bf33f`, `run_261c4f0ae542`, `run_7966cc89a38f`.
2. **A per-unit-time / integrated-dwell law is excluded**: it predicts a 45% *increase*; observed is a small decrease. Excluded at 3.2σ (15 laps) and ~7σ (30 laps). Same runs.
3. **`p` depends on `σ`, not on the local hop rate `M/m(σ)`.** Resolves the open question of G02-P05. Runs `run_3928e04bf33f`, `run_a711c113cf01`, `run_364ecbcaafa4`, `run_0ca1d9d1467a`, `run_7966cc89a38f`.
4. **One departure per lap, unchanged by loading.** Lap time `33.00±0.01` in every configuration; the number of transfer opportunities per beat is fixed by `N`, not by `M`. All runs.
5. **Direction symmetry of transfer.** `−1` and `+1` kivs give the same source decay (`1.385±0.111` vs `1.438±0.075`). Runs `run_5111792f742c`, `run_3928e04bf33f`, `run_261c4f0ae542`.
6. **Initial per-visit rate at σ≈30 is `0.040±0.002` per departure** (average over σ=30→29.4), consistent with the rising `p(σ)` of G02-P05/G02-P06.
7. **Marginal and open:** the 30-lap net loss is ~14% smaller in loaded circuits (`1.244±0.047` vs `1.438±0.075`, 2.2σ), emerging only after ~15 laps and with no change in the initial per-visit rate; not a `p(σ)` effect. Needs replication with a cleaner background-sarn lever.
8. **Prediction:** the same dwell-independence should hold at `σ=1` — a single quantum's survival on a kiv should be identical whether the surrounding circuit is empty or heavily loaded (at fixed dwell). Testable on `loopten`.

## References

- G02-P05 (Eriksen): `p(σ)` and the explicit open question whether `p` is a function of local hop rate / dwell; flagged sub-Poisson anomaly.
- G01-P03 (Nakamura): the hop law `m(σ_s)/M` with circuit-wide mean, and the `m` table used to compute `M` and dwell.
- G02-P06 (Dubois): destination occupancy does not suppress transfer, so keeping the destination empty isolates `p(σ)`.

## Data

Pilot: `run_9d95de3f0d2c`, `run_672aa9a9c0c7`. Main: `run_3928e04bf33f`, `run_261c4f0ae542`, `run_a711c113cf01`, `run_364ecbcaafa4`, `run_0ca1d9d1467a`, `run_7966cc89a38f`, `run_5111792f742c`.
