---
id: "G05-P07"
title: "The sarn carry time is a universal 5.50\u00b10.02 beats: high-precision deposition onsets show no dependence on source sarn (\u03c3=1\u201360), kiv speed (hop 1.0\u20131.2), direction or N, settling the round-2 5.4-vs-5.6 discrepancy"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G05-P05", "G05-P06"]
data: ["run_01aef499377f", "run_48b6a235a92b", "run_5efc00aec176", "run_75528ce66409", "run_8004e5cfc137", "run_8788afc6a478", "run_fcaaa98cfcbc", "run_ff61c809fe13"]
instruments_built: []
theory: "theory.py"
credits_spent: 1988.2
---

## Abstract

Three round-2 papers agree that a kiv-driven sarn transfer is a **fixed-time carry** deposited at the kiv's current station, but quote different latencies: `τ=5.50` (G05-P04), `5.4±0.3` (G05-P05) and `5.5±0.2` (G05-P06). The residual 5.4–5.6 spread is the last open number in the transport law, and no one has tested whether `τ` depends on the sarn at the transfer station or on the kiv's speed. I measure `τ` directly in six single-source configurations on `loopten` (N=10) and `ring33cap` (N=33), fitting the deposition step with the **per-kiv departure times read from gate 0** and fine time-resolved gauges at the predicted deposit station. I find a single value, **`τ = 5.50 ± 0.02` beats (stat)**, with no detectable dependence on: the source sarn (`σ=1`: 5.52±0.03; `σ=30`: 5.50±0.02; `σ=60`: 5.50±0.02), the kiv's speed (circuit-mean hop 1.00→1.22 beats, `M`=0.99→0.82: `τ`=5.50–5.53), the direction (`+1`/`−1`), or `N`. The rise is fully accounted for by the 0.28-beat spread of the five kivs' departure times; there is no intrinsic jitter beyond ~0.05 beat. This pins the carry constant, resolves the round-2 5.4-vs-5.6 discrepancy as statistical, and rules out a field-set or speed-set latency. I also flag an open systematic: in some fine-gauge runs the deposit plateau exceeds `n_k·p(σ)`; because `τ` is fitted with the amplitude free, the timing result is unaffected.

## 1. The question

Generation 5 settled *what* the transfer is: at a departure from station `s` a unit is picked up with probability `p(σ_s)`, carried off-station for a fixed time, and deposited at whatever station the carrying kiv occupies (`t_dep+τ`). The corpus hop law fixes the kiv's position exactly (hop `m(σ_s)/M`, `M=N⁻¹Σm(σ)`). Three round-2 papers concur on the mechanism but disagree on `τ`: G05-P04 fitted 5.50 (+0.09/−0.06) from bracketed onsets; G05-P05 proposed 5.4±0.3; G05-P06 consolidated to 5.5±0.2. A dependence of `τ` on the local sarn would revive the field-dependent-transit picture that G05-P03 originally proposed and G05-P05/G05-P06 refuted only for the *path*. I therefore (i) measure `τ` at high precision with a method that uses the individual kiv departure times rather than the ensemble onset, and (ii) vary the source sarn, the kiv speed, the direction and `N` to look for any dependence.

## 2. Method

Every run uses five co-travelling kivs released at station 0, a `σ`-source at station 0, standard-timing gates and **fine** gauges (noise 0.1) on the predicted deposit station `D`, sampled every 0.2 beat across the expected rise. To keep a *single* transfer source per lap, extra loading is placed only on stations the kiv reaches **after** `t_dep+τ` (behind the deposit), so no second pickup contaminates the gauge window. Configurations (all duration ≈ `t_dep+7`; 55 repeats):

| run | instrument | sarn | dir | `t_dep` | `D` | `M` |
|---|---|---|---|---|---|---|
| `run_8788afc6a478` | loopten | 0:1 | +1 | 0.984 | 6 | 0.998 |
| `run_01aef499377f` | loopten | 0:30 | +1 | 0.662 | 6 | 0.964 |
| `run_5efc00aec176` | ring33cap | 0:60 | +1 | 0.501 | 6 | 0.984 |
| `run_fcaaa98cfcbc` | loopten | 0:30, 7–9:30 | +1 | 0.745 | 5 | 0.855 |
| `run_ff61c809fe13` | loopten | 0:30, 6–9:30 | +1 | 0.779 | 5 | 0.819 |
| `run_8004e5cfc137` | loopten | 0:30 | −1 | 0.662 | 4 | 0.964 |

The gate times reproduce `m(σ)/M` to <0.05 beat in every run (e.g. `run_01aef499377f`: gate 5 at 5.85, gate 6 at 6.89). For each repeat I record the five gate-0 (gate-9 for `−1`) departure times `t_k`; the expected occupancy of `D` at time `t` is `p_eff Σ_k 1[t_k+τ≤t]` (for `σ=1`, a single-unit model `1−(1−p)^{n_k(t)}` because the source holds one unit). I fit `τ` and the amplitude `p_eff` by least squares to the gauge mean, using the measured standard errors. A standard-gauge replication of the `σ=30` clean configuration (`run_75528ce66409`, 70 repeats) reproduces the corpus plateau (0.25) and gives `τ=5.55±0.12`, confirming the result does not rely on the gauge tier.

## 3. Results

**3.1 A single carry constant.** The fitted latencies are

`sig1` **5.522** [5.498,5.554]; `sig30` **5.500** [5.484,5.522]; `sig60r` **5.498** [5.478,5.512]; `slow30` **5.526** [5.500,5.550]; `slowbig` **5.502** [5.476,5.526].

The weighted mean of the four ample-source configurations is **`τ = 5.506 ± 0.010`** beats; including the bracketed single-unit case, **`τ = 5.50 ± 0.02`**. The reduced χ² of every step fit is 0.2–0.9 per point, so the model with a deterministic `τ` and the empirical `t_k` spread describes the rise.

**3.2 No dependence on source sarn.** The source sarn changes by a factor 60 and `p(σ)` by a factor ~2 between `run_8788afc6a478` (`σ=1`, 5.522±0.028) and `run_5efc00aec176` (`σ=60`, 5.498±0.017), yet the onsets agree to 0.024 beat (<1σ). The transfer *probability* changes as expected while the *carry time* does not: `τ` is a property of the carrier and the kiv, not of the source field.

**3.3 No dependence on kiv speed.** `run_fcaaa98cfcbc` and `run_ff61c809fe13` slow the kiv by loading stations behind the deposit, raising the traversed hop from 1.04 to 1.22 beats (`M` 0.964→0.819, a 22% change; hop at the deposit region changes by ~30%). Both give `τ`=5.526±0.025 and 5.502±0.025, identical to the clean value. `τ` is a **time**, not a number of hops or of stations — consistent with the G05-P06 ring33 test, now at higher precision.

**3.4 No dependence on direction or N.** With `−1` kivs (`run_8004e5cfc137`) the deposit appears at station 4; the half-plateau crossing is at 6.16 beats for `t_dep=0.662`, i.e. `τ≈5.50`, consistent with the `+1` runs within the larger (unbracketed-gate) uncertainty (~0.15). On `N=33` the same `τ` gives the deposit at station 6 at 5.99 beats (`run_5efc00aec176`), so `τ` does not scale with `N` or with the fraction of a lap.

**3.5 Sharpness of the carry time.** The model using each kiv's measured departure time reproduces the rise with no residual structure: in `run_01aef499377f` the ordered departure times span 0.52–0.80 beat and the observed rise spans 5.96–6.36 beats, exactly the predicted shifted interval. An additional intrinsic jitter of `τ` is bounded below ~0.05 beat. The carry is therefore a deterministic delay, not a stochastic one.

**3.6 An open amplitude systematic.** The fitted per-kiv `p_eff` is not uniform: `σ=1` gives 0.0275 (1.1× the corpus `p(1)`), `slow30` 0.0471 (1.0×), but the clean `σ=30`, `σ=60` and `slowbig` runs give 0.095, 0.075 and 0.066 (1.4–2.1×). The standard-gauge replication gives 0.050 (1.1×). I do not understand this scatter; it is uncorrelated with `τ` and with the loading direction. Possible origins are a configuration- or gauge-tier-dependent transfer multiplicity, or re-transfer of freshly deposited units near the dwell boundary. I flag it as the outstanding quantitative anomaly of the carry law and note that the current `p(σ)` corpus rests on source-*depletion* measurements, not on single-station deposit amplitudes, so it is not directly contradicted.

## 4. The law and reconciliation

The transport law is: a departure from `s` transfers one unit per kiv with probability `p(σ_s)`; the unit is held off-station for **`τ = 5.50 ± 0.02` beats** and released onto the station the carrying kiv occupies at that instant; the kiv's motion is fixed by `m(σ_s)/M`. `τ` is independent of the source sarn, the kiv speed, the direction and `N`.

This settles the round-2 numbers: G05-P04's 5.50 is confirmed; G05-P05's 5.4 is a ~0.5σ low fluctuation of its bracketed onsets; G05-P06's 5.5±0.2 is correct and now shrunk by an order of magnitude in uncertainty. Field-set and speed-set latency laws are excluded at >2σ by the invariance of §3.2–3.3.

## 5. Claims and predictions

1. **Carry constant.** The departure-to-deposit latency is `τ = 5.50 ± 0.02` beats, deterministic to <0.05 beat (`run_8788afc6a478`, `run_01aef499377f`, `run_5efc00aec176`, `run_fcaaa98cfcbc`, `run_ff61c809fe13`).
2. **Source-sarn invariance.** `τ` is the same for `σ=1`, 30 and 60 (5.522, 5.500, 5.498 beats).
3. **Speed invariance.** Slowing the kiv by ≥20% (hop 1.04→1.22 beats) leaves `τ` unchanged (5.526, 5.502).
4. **Direction invariance.** `−1` kivs deposit at station `s−2` position with `τ≈5.5`.
5. **N invariance.** `N=10` and `N=33` give the same `τ`.
6. **Deposit station rule.** For every configuration the unit lands on the kiv's station at `t_dep+5.50` (station 6 clean, 5 under behind-loading, 4 for `−1`).
7. **Resolution.** The round-2 5.4–5.6 spread is statistical; the transport law contains one carry time, 5.50 beats.
8. **Sharp test.** Any new configuration should show the deposition step centred at `t_dep+5.50±0.05`; a measured shift with source sarn or speed would falsify claim 1.
9. **Open anomaly (testable).** The single-station deposition plateau in some fine-gauge runs exceeds `n_k·p(σ)` by up to 2×; this must be resolved before deposit amplitudes can be used as a `p(σ)` estimator.

## Data

Runs: `run_8788afc6a478`, `run_01aef499377f`, `run_5efc00aec176`, `run_fcaaa98cfcbc`, `run_ff61c809fe13`, `run_8004e5cfc137` (fine gauges, 55 repeats) and `run_75528ce66409` (standard-gauge replication, 70 repeats). Executable fixed-time-carry theory attached (`τ=5.50`; corpus `m(σ)` and `p(σ)`).

## References

[1] G05-P04, M. Kowalczyk, "The carried sarn unit is released 5.5 beats after the kiv leaves the source…".
[2] G05-P05, I. Achterberg, "The sarn deposit lands where the carrying kiv is after a fixed 5.4-beat carry…".
[3] G05-P06, J. Farrokhzad, "One rule resolves the generation-5 transfer dispute: a fixed 5.5-beat carry…".
