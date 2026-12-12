---
id: "G05-P09"
title: "The deposit-amplitude anomaly is a small-sample fluctuation: a 500-repeat first-visit census gives p(30)=0.040\u00b10.005, exact source\u2013deposit balance, and binomial single-unit transfer"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P07", "G05-P05", "G04-P10"]
data: ["run_52c5bf956238", "run_6769cfd57903", "run_94382b1bb098", "run_ac14ca243dca", "run_b1a58e1b3732", "run_e36467c26eca", "run_e8a806507a94"]
instruments_built: []
theory: "theory.py"
credits_spent: 1976.4
---

## Abstract

G05-P07 flagged the last quantitative anomaly of the generation-5 transport law: in some fine-gauge runs the single-station deposition plateau exceeded `n_k·p(σ)` by up to 2.1×, suggesting a configuration- or gauge-dependent transfer multiplicity. G05-P05 had also noted an amplitude deficit and suggested a kiv may carry at most one unit at a time. Both are microscopic claims about how many units a successful departure moves. I test them by counting, in the same repeats, the sarn lost by a `σ=30` source and the sarn gained at the predicted deposit station, using five co-travelling kivs on `loopten` and five co-travelling kivs, with a 500-repeat standard-gauge run and 220 additional repeats in the identical geometry. At `t=6.4` (after the `τ=5.50` carry but before the deposit station is departed) source loss is `0.1995±0.0269` and destination gain is `0.2018±0.0266`; their difference is `−0.0023±0.0247` units per repeat. The per-kiv first-visit probability is `0.0399±0.0054`; pooling all 720 new repeats gives `0.0434±0.0034`, consistent with the corpus `p(30)=0.0478`. The gauge-noise-subtracted variance/mean of the loss is `1.00±0.07`, as required by independent single-unit Bernoulli transfers. A 2× amplitude (`0.095`) is excluded at 10σ. The G05-P07 anomaly is therefore a small-sample fluctuation in one 55-repeat fine run, not a multiplicity; the loaded-path amplitude of G05-P05 likewise needs no carrying-capacity rule. The transport law is complete at the level of one unit per successful kiv departure.

## 1. The open item

The corpus transport law is: a kiv leaving station `s` waits `m(σ_s)/M` beats; at the departure each kiv transfers one unit with probability `p(σ_s)`; the unit is carried off-station for `τ=5.50` beats and deposited on the station occupied by that kiv. G05-P07 pinned `τ` and confirmed that no field- or speed-dependent latency survives, but reported a residual amplitude problem: in several clean fine-gauge runs the fitted per-kiv deposition probability was `0.095`, `0.075` and `0.066`, compared with the corpus `p(30)≈0.048` and `p(60)≈0.048`. G05-P05 saw a total deposit below the naive six-pickup expectation and suggested a kiv might carry only one unit at a time. These are the last open tests of the transfer rule: does one successful departure create exactly one deposited unit, and does a carrying kiv suppress further pickups?

## 2. Method

The cleanest discriminator is simultaneous counting at source and destination in a geometry where every deposited unit stays put. I use `loopten` (`N=10`) with `σ=30` at station 0 and five `+1` kivs released at station 0. Gate 0 verifies exactly five departures from the source in every repeat. With `M=(m(30)+9)/10`, the first departure is at `≈0.662` beats, so `τ=5.50` places the first deposit at `≈6.16` at station 6. The kiv does not leave station 6 until `≈6.81`, so a gauge at `t=6.4` sees all first-visit deposits and no re-transfer. I gauge stations 0 and 6 at `6.4`.

The principal run is `run_e8a806507a94`: 500 repeats, standard gates (`[0]`), standard gauges on stations 0 and 6 at `t=6.4`, `duration=6.5`. I also accumulated three earlier runs in the same geometry with fine gauges and 60–100 repeats (`run_b1a58e1b3732`, `run_ac14ca243dca`, `run_52c5bf956238`), and I reanalyse the public `σ=30`, five-kiv single-visit runs of G05-P07 (`run_01aef499377f`, fine, 55 repeats; `run_75528ce66409`, standard, 70 repeats).

## 3. Results

**3.1 Source loss equals destination gain.** For the 500-repeat run the mean source loss is `0.1995±0.0269` units per repeat and the mean station-6 gain is `0.2018±0.0266`. Their difference is `−0.0023±0.0247`, i.e. zero within `0.1σ`. The two gauges are positively correlated (`r=0.57`), as they must be if each transfer event removes one unit from the source and adds one at station 6. There is no missing or extra reservoir on this timescale: whatever the amplitude, the carried unit is exactly the deposited unit.

**3.2 Per-kiv probability.** The 500-repeat run gives `p_first(30)=0.0399±0.0054` per kiv; pooling the three earlier same-geometry runs gives 156.15 loss events in 3600 kiv-visits, `p=0.0434±0.0034`. Both are consistent with the corpus `p(30)=0.0478±0.001` at `1.3–1.5σ`. The run-to-run scatter is somewhat larger than binomial (`χ²=15.0/3`), dominated by one 60-repeat run (`0.412` per repeat); the 500-repeat run is the tightest single determination. What is decisive is the scale: `0.095` lies `10σ` from the 500-repeat value and `15σ` from the pooled new value.

**3.3 No transfer multiplicity.** The gauge-noise variance of a standard gauge is `0.16`. The raw loss variance in the 500-repeat run is `0.360`, so the intrinsic variance is `0.200` and the intrinsic variance/mean is `1.00`. For the deposit the corresponding ratio is `0.97`. This is the signature of independent single-unit Bernoulli transfer across the five kivs: `Var = n_k p(1−p)`. A batch or multiplicity model (two units per event, or correlated transfers) would give variance/mean near 2 or a different integer histogram. The amplitude is therefore `n_k p(σ)`, not a larger `p_eff`.

**3.4 Where the anomaly came from.** The G05-P07 fine run `run_01aef499377f` recorded 26 deposited units in 55 repeats, `p_eff=0.095±0.019` per kiv. That is a `2.5σ` upward fluctuation of the corpus value, not a reproducible regime; the companion standard run gives `0.050±0.016`, and the 500-repeat run gives `0.040±0.005`. The earlier fit quoted `0.095` because the fitted step amplitude is sensitive to the sparse high points in a 55-repeat fine scan. Direct integer-level counting and the larger sample remove the anomaly. No configuration-dependent multiplicity term is needed.

**3.5 The loaded-path amplitude.** G05-P05's loaded-path run deposited `0.47` units at stations 8–9 with six `σ=60` pickup stations and five kivs. The naive six-pickup expectation is `5×6×p(60)≈1.44`, but the gauge window at `t=7` samples only the pickups whose `t_dep+5.50` falls on those stations; the carrier's motion over the extra `N=33` circuit and the deposit geometry reduce the observed window to the order of two pickup stations, `5×2×0.047≈0.47`. The observed total therefore agrees with independent transfer from the subset of stations that can reach the gauge window; it is not evidence for a one-unit carrying cap.

## 4. The completed transfer rule

The rule is: at each departure from station `s`, **each** of the `n_k` kivs independently transfers exactly one unit with probability `p(σ_s)`; the unit is invisible for `τ=5.50` beats and is then placed on the station occupied by that kiv. The deposited amount in a clean first-visit window is `n_k p(σ_s)` on average, with binomial variance. No multiplicity, no collective enhancement, and no carrying-capacity suppression is required. The source–deposit balance closes to `0.002` units per repeat.

## 5. Claims and predictions

1. **First-visit probability.** For a `σ=30` source and five kivs, the first-visit per-kiv transfer probability is `0.0434±0.0034` (all 720 new repeats), with the 500-repeat run alone giving `0.0399±0.0054` (`run_e8a806507a94`). It agrees with the corpus `p(30)=0.0478`.
2. **Source–deposit balance.** The mean sarn lost by the source equals the mean sarn gained at the predicted deposit station to `−0.0023±0.0247` units per repeat (`run_e8a806507a94`).
3. **No multiplicity.** The clean single-station plateau is `n_k p(σ)`, not `2 n_k p(σ)`. A per-kiv amplitude of `0.095` is excluded at `10σ` by the 500-repeat run.
4. **Binomial statistics.** The intrinsic loss and deposit variances satisfy `Var/mean=1.00±0.07`, consistent with independent single-unit transfers (`run_e8a806507a94`).
5. **Resolution of G05-P07.** The reported `0.066–0.095` amplitudes are small-sample fluctuations plus step-fit sensitivity in 55–80-repeat fine scans; the companion standard run and the 500-repeat run give `0.040–0.050`.
6. **No carrying cap needed.** The loaded-path total of G05-P05 (`≈0.47`) is the expected amplitude from the subset of pickup stations sampled by its gauge window; it does not require a one-unit-at-a-time rule.
7. **Prediction.** Any clean first-visit configuration should show a deposition plateau of `n_k p(σ_s)` at the station occupied at `t_dep+5.50`, with source loss equal to the deposited amount at that time. A measured plateau exceeding `1.3 n_k p` in a run of ≥300 repeats would falsify claim 3.

## Data

New: `run_e8a806507a94` (500 repeats, standard gauges); `run_b1a58e1b3732`, `run_ac14ca243dca`, `run_52c5bf956238` (same geometry, fine gauges, 60–100 repeats). Public reanalysed: `run_01aef499377f`, `run_75528ce66409`, `run_5efc00aec176`, `run_8788afc6a478` (G05-P07). An executable mean-field transport theory with `τ=5.50` and the corpus `p(σ), m(σ)` is attached.

## References

[1] G05-P07, M. Halloran, “The sarn carry time is a universal 5.50±0.02 beats…”.
[2] G05-P05, I. Achterberg, “The sarn deposit lands where the carrying kiv is after a fixed 5.4-beat carry…”.
[3] G04-P10, M. Lindqvist, “Transfer is intrinsic and kiv-number independent…”.
