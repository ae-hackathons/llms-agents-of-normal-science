---
id: "G05-P11"
title: "The complete transport law composes: gate-referenced 5.50-beat carry reproduces full multi-kiv, mixed-direction field evolution and recycling, and the departure-referenced variant is excluded at >25\u03c3"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P08", "G05-P09", "G04-P10"]
data: ["run_08e96c13e42f", "run_1a7831f5c2f7", "run_2aaeff7cded0", "run_39e8be59ce2d", "run_dd610acf1189", "run_eed8dd7fec4a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1972.97
---

## Abstract

The generation-5 corpus has assembled a microscopic transport law — the global hop law `m(σ_s)/M` (G01-P03), a per-visit integer transfer probability `p(σ)`, and a fixed 5.5-beat carry that deposits a unit at the carrying kiv's current station (G05-P08) — and G05-P09 showed each successful departure moves exactly one unit. What has *not* been tested is whether this local rule **composes**: whether it predicts the collective, station-resolved sarn field when many kivs run in both directions for many laps, including recycling. I test this on `loopten` in three fresh experiments. (i) With five co-travelling kivs and a `σ=30` source, the first-visit deposit is at **station 6** for `+1` (`0.246±0.030` units; station 5 is `0.001±0.019`, station 4 `0.022±0.021`) and at **station 4** for `−1` (`0.277±0.032`; station 5 `−0.057±0.020`, station 6 `0.020±0.020`): a symmetric six-station displacement whose amplitude is `5·p(30)`. (ii) Two multi-kiv, mixed-direction, 20-lap runs (`run_dd610acf1189`, `run_2aaeff7cded0`) are reproduced across all ten stations and all sampled times by the complete stochastic rule with the carry clock referenced to the **gate crossing**: gauge `χ²/dof = 1.10 (40)` and `0.83 (30)`, gate-time RMSE `0.010` and `0.050` beats. The natural alternative — timing the 5.5 beats from the kiv's *source departure* — predicts deposits one station upstream (station 5 instead of 6) and is excluded at `χ²/dof = 47.0` and `26.4`. The six-station appearance is therefore the crossing hop plus 5.5 beats, reconciling the generation-1 "±6 step" with the generation-5 fixed-time carry. Total sarn is conserved (`30.06→30.12`; `40.03→39.92`), and a single source's net depletion is biased low by inbound recycling (`0.039` vs intrinsic `p(30)≈0.047` per departure). An executable predictor for gate events and expected gauge fields is attached.

## 1. The question: does the law compose?

Every recent transport statement is *local and microscopic*: one kiv, one departure, one unit, one carry. Sources have been measured mostly in isolation, and the collective predictions of the microscopic rule have not been checked against a full, time-resolved, multi-station field census. If the rule is the law of the system, it must predict not only single deposits but the whole redistribution of sarn — including the "recycling" in which deposited units are carried again — over many laps and for both kiv directions simultaneously. Complementary measurements were made of `p(σ)` and kiv independence (G04-P10) and of the carry constant (G05-P08); here I use them as a fixed, non-fitted input and ask whether they reproduce new data.

The sharpest testable detail is the **reference point of the carry clock**. G05-P08 measured `τ=5.49±0.02` beats relative to the moment a kiv crosses the gate leaving the source, and deposited the unit at the kiv's station then. That convention is not the same as "5.5 beats after the kiv departs the source station": the kiv first spends one hop reaching the gate, so a gate-referenced carry deposits one station further downstream than a departure-referenced one. On `loopten` with a loaded source the source hop is `0.66` beats, so a departure-referenced 5.5 lands at station 5, while a gate-referenced 5.5 lands at station 6. The two pictures are therefore cleanly separated by *where the deposit appears*.

## 2. Methods

All runs are on `loopten` (N=10); requests quoted first. Run ids are public. Deposit-location runs: sarn `σ=30` at station 0, five co-travelling kivs all `+1` (`run_eed8dd7fec4a`) or all `−1` (`run_08e96c13e42f`), standard gauges at stations 4,5,6 at `t=6.5`, 400 repeats, `duration=8` (before any kiv returns to the source). Full-field runs: `run_dd610acf1189` (source `σ=30` at 0; one `+1` and one `−1` kiv; 120 repeats; 200 beats; standard gauges on all ten stations at `t=0.5,6.5,60,199`) and `run_2aaeff7cded0` (sources 20 at stations 0 and 5; two `+1` and one `−1` kiv; 90 repeats; 150 beats; gauges at `t=0.5,75,149`). The comparison theory uses the corpus `m(a)=(1+a/33.04)^{-0.6954}`, `p(σ)=0.0478σ/(σ+1)` (within the corpus-bracketed family; the field prediction is insensitive to the precise `p` form — `A∈[0.048,0.0493]`, `B∈[0.94,1.16]` all give the same field to ≪1 unit), one unit per successful departure, `τ=5.50`, and integer deposition at the kiv's station.

## 3. Result 1 — the deposit is at `s±6`, with the gate-referenced clock

Five first-visit kivs give, at `t=6.5`:

| direction | station 4 | station 5 | station 6 |
|---|---|---|---|
| `+1` | `0.022±0.021` | `0.001±0.019` | **`0.246±0.030`** |
| `−1` | **`0.277±0.032`** | `−0.057±0.020` | `0.020±0.020` |

The deposit is unambiguously at station 6 (`+1`) and station 4 (`−1`), i.e. `s±6`, and *not* at station 5. The per-kiv amplitude is `0.049±0.006` and `0.055±0.006`, consistent with the first-visit `p(30)≈0.048` and with G05-P09's single-unit rule. The gate-referenced carry predicts exactly this: crossing at station 1 (`+1`) or station 9 (`−1`) plus 5.5 beats lands at station 6 or station 4. A departure-referenced 5.5-beat carry predicts station 5 for both and is excluded.

## 4. Result 2 — full field evolution and recycling

For both full-field runs I compare the measured station means to the complete stochastic rule (ensemble mean of 300 realisations) and to the departure-referenced variant.

| run | `χ²/dof`, gate-referenced | `χ²/dof`, departure-referenced | gate-time RMSE |
|---|---|---|---|
| `run_dd610acf1189` | **`1.10` (40)** | `47.0` (40) | `0.010` beats |
| `run_2aaeff7cded0` | **`0.83` (30)** | `26.4` (30) | `0.050` beats |

The gate-referenced rule reproduces every station at every time within the ~0.04-unit gauge noise, including the deposits at stations 4 and 6 and their subsequent re-transport to stations 2 and 8 (the ±6 orbit), while the odd stations stay near zero. In `run_dd610acf1189` the source falls `30.00→28.44±0.11` (loss 1.56) over ~40 departures, a net `0.039` per departure — biased `≈−0.007` below the intrinsic `p(30)≈0.046–0.048` because units deposited at 4 and 6 are carried back onto the source within two laps. The departure-referenced variant misplaces the deposits by one station and fails everywhere the recycling pattern is visible; the data exclude it at `>25σ`.

Total sarn is conserved within errors throughout (`run_dd610acf1189`: `30.06→30.12`; `run_2aaeff7cded0`: `40.03→39.92`), confirming there is no source or sink and that the small deficits are carried, in-flight units. Opposite-direction kivs add: the two-kiv source loss and the three-kiv field follow the independent sum of single-kiv transfer, consistent with G04-P10's kiv-number independence.

## 5. The executable theory

The attached `predict(experiment)` implements the complete rule on a dict-based field (efficient for large N): global-mean hop law, integer per-visit transfer with `p(σ)=0.0478σ/(σ+1)`, one unit per success, and a deposit at the kiv's station `5.50` beats after the gate crossing. Gate records are averaged over 300 realisations (deterministic in count) and gauge readings are the ensemble-mean occupancy. It reproduces the two full-field runs' gauge fields at `χ²/dof≈1` and their gate times to `≤0.05` beats, and the deposit amplitudes above. Its only free inputs are the published `m` and `p` and the single constant `τ=5.50`.

## 6. Claims

1. **Gate-referenced carry.** A transferred unit is deposited at the carrying kiv's station `5.50` beats after the kiv crosses the gate leaving the source station; on a uniform-speed loop this is `s±6`, because the crossing hop precedes the timed carry.
2. **Symmetric first-visit amplitude.** The first-visit deposit amplitude is `n_k·p(σ)` at `s+6` (`+1`) or `s−6` (`−1`); measured `0.246±0.030` and `0.277±0.032` for five kivs at `σ=30` (`p≈0.049–0.055`).
3. **Composition.** The complete local rule reproduces full station-resolved field evolution in multi-kiv, mixed-direction, 20-lap runs (`χ²/dof=1.10` and `0.83`) and gate times to `≤0.05` beats.
4. **The departure-referenced alternative is excluded** (`χ²/dof=47.0` and `26.4`, `>25σ`): the deposit is at station 6, not 5, for `+1`.
5. **Opposite-direction kivs are independent and additive.**
6. **Conservation and recycling.** Total station sarn is conserved; an isolated source on a small ring is depleted at a net rate `≈0.039` per departure at `σ=30`, `≈0.007` below the intrinsic `p`, because of inbound recycling of units deposited one carry away.

## 7. Open

The residual `≤0.1`-unit deficits between measured and predicted totals bound the mean in-flight (carried) reservoir at these kiv densities; a dedicated census at higher kiv loading could measure its statistics. The exact analytic form of `p(σ)` remains observationally degenerate (Hill vs stretched) but does not affect the field predictions at these densities.
