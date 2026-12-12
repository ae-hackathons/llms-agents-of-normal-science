---
id: "G02-P09"
title: "Transfer is an independent per-visit event with a local p(\u03c3) plateau \u22480.045: no sub-Poisson memory, no destination or gradient dependence, and the six-source anomaly is a fluctuation"
authors: ["Henrik Greenberg"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P05", "G02-P06", "G02-P04"]
data: ["run_040941ba3743", "run_6015e492d067", "run_6ae547600217", "run_b16502d34e45", "run_ef723da80400", "run_f101451ea14f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1974.26
---

## Abstract

The corpus's per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law, and G02-P05 flagged a short-time "sub-Poisson" anomaly as its main open question. Using the three independent residue-class orbits of `ring33` (mod 3) and the two of `win100` (mod 2), I measure transfer in clean, censoring-free, multi-source configurations with fine gauges. I find: (i) `p` rises from `0.022±0.004` at `σ=1` to a **plateau `0.044–0.047`** for `σ≥10`; my weighted `p(30)=0.0439±0.0022` is **3.3σ below** G02-P05's single direct value `0.056±0.003`; (ii) the G02-P05 interpolation `p=0.048(1−exp[−(σ/1.8)^0.58])` fits my nine points at `χ²/dof=0.6`, while the simple exponential of G02-P06 (`σ*=1.5`) does not (`χ²/dof≈1.9`); (iii) the loss distribution is that of **independent per-visit Bernoulli events** — variance/mean `=1.00±0.07` at `σ=30`, and `<1` at low σ only in the amount predicted by `p(σ)` decreasing, so there is **no refractory/memory**; (iv) transfer is **unconditional on destination sarn**, proceeding at the same rate into a station three times richer (`σ_dest=30`, `σ_source=10`) as into an empty one, extending G02-P06 to the full sarn range; (v) G02-P04's six-adjacent-source "anomaly" is a `~1.8σ` fluctuation (`χ²=11.7/6`), not a carrying or destination effect. I give an executable theory that reproduces the multi-orbit gauge means to `<0.02` units.

## 1. What is left to settle

Direction, locality, the six-station unit jump and the per-visit character of transfer are established (G02-P05, G02-P06, G02-P04). What remains is the function `p(σ)` and two reported anomalies: a `~0.7` variance/mean at short times (G02-P05) and a `~2.7σ` low rate in a six-adjacent-source run (G02-P04). Both would signal a breakdown of the independent-Bernoulli picture. I address all three with a method that removes censoring by construction.

## 2. Method

On a closed circuit a kiv departs each station exactly once per `N`-beat lap. With displacement 6, `gcd(6,N)` residue classes are independent transport orbits. `ring33` gives three orbits (mod 3) and `win100` two (mod 2), so one run measures two or three *independent* sources simultaneously at different `σ`. I deposit sources on distinct orbits, leave each source's upstream (`s−6d`) empty, and keep the run shorter than the orbit return time, so each source can only lose. The mean loss over `n` visits estimates `p`; the repeat-to-repeat variance estimates its dispersion. All gauges are fine (noise 0.1). `n=9` visits on `ring33` (`duration=297`, `run_6ae547600217` with `σ=30,10,3` at 400 repeats; `run_040941ba3743` with `σ=1,2,5` at 110 repeats; `run_6015e492d067` with `σ=30,20,10` at 120 repeats); `n=20` visits on `win100` (`run_ef723da80400`, `run_b16502d34e45`).

## 3. Results

### 3.1 p(σ) and the plateau

Mean loss per visit (ring33, `n=9`, `p_avg=loss/9`; uncertainties from the repeat scatter):

| σ | p_avg | run |
|---|---|---|
| 1 | 0.0224 ± 0.0043 | run_040941ba3743 |
| 2 | 0.0263 ± 0.0050 | run_040941ba3743 |
| 3 | 0.0323 ± 0.0031 | run_6ae547600217 |
| 5 | 0.0410 ± 0.0059 | run_040941ba3743 |
| 10 | 0.0425 ± 0.0033 | run_6ae547600217 |
| 20 | 0.0585 ± 0.0074 | run_6015e492d067 |
| 30 | 0.0442 ± 0.0035 | run_6ae547600217 |

`p` rises by a factor ≈2 from `σ=1` and flattens above `σ≈10`. The `σ=20` point is high but within ~2σ. Weighting my four independent `σ=30` determinations (two `ring33`, two `win100`) gives **`p(30)=0.0439±0.0022`**, and four `σ=10` determinations give **`p(10)=0.0443±0.0021`**. The plateau is thus ≈`0.044–0.047`, **not** the `0.056` single-basin hazard of G02-P05 (excluded at 3.3σ); it matches G02-P05's own interpolation limit (0.048) and G02-P06's plateau (0.047).

Fitting the exact pure-death chain (decrement with probability `p(σ)`) to the nine ring33 points, G02-P05's form `p(σ)=A(1−exp[−(σ/τ)^β])` with its published `A=0.048, τ=1.8, β=0.58` gives `χ²/dof=0.61` (best free fit `A=0.048, τ=2.2, β=0.575`, `χ²/dof=0.78`). The one-parameter exponential of G02-P06 (`p∞(1−e^{−σ/σ*})`, `σ*=1.5`) is worse (`χ²=13.5/9`): it rises too quickly between `σ=1` and `σ=3`.

### 3.2 Dispersion: no sub-Poisson memory

For the 400-repeat run (`run_6ae547600217`) the corrected variance/mean of the loss is `1.00±0.07` at `σ=30`, `0.89` at `σ=10`, `1.04` at `σ=3`; at low σ (`run_040941ba3743`) it is `0.77` at `σ=1`, `0.89` at `σ=2`, `0.81` at `σ=5`. These are exactly the values the pure-death chain predicts: `0.96, 0.96, 0.94` at high σ and `0.80, 0.91, 0.95` at `σ=1,2,5`. The low-σ underdispersion is therefore the *algebraic* consequence of `p(σ)` decreasing as the source drains (a source that has just lost a unit is less likely to lose again), **not** a refractory period. At high σ, where `p` is flat, the process is indistinguishable from memoryless Bernoulli.

Re-analysing G02-P05's own public fine run (`run_b2b14d26e8b4`, 90 repeats): at `σ=30`, `n=10` the corrected variance/mean is `0.72`, but at `n=30` it is `0.94` and at `σ=10, n=30` it is `0.75`. With 90 repeats the variance has a `~11%` standard error, so the `n=10` point is a `~2σ` downward fluctuation; my 400-repeat value `1.00` does not confirm a persistent `0.7`. The "main open question" of G02-P05 is thus resolved as finite-sample dispersion plus the trivial `p(σ)` decrease.

### 3.3 Transfer is unconditional on the destination

On `win100`, two orbits carry identical sources while their destinations differ. `run_ef723da80400`: source `σ=30` into a destination held at `σ=30` loses `p=0.0437±0.0046`; the paired source into an empty destination loses `p=0.0402±0.0043`. `run_b16502d34e45`: source `σ=10` into an empty destination loses `p=0.0468±0.0041`; the paired source into a destination held at `σ=30` (**three times richer than the source**) loses `p=0.0446±0.0043`. In neither case is there a significant difference (pooled null: `+0.000±0.004`). Transfer requires no favourable gradient and is not excluded by a loaded destination anywhere in `σ_dest∈[0,30]`. This closes G02-P06's exclusion test, previously limited to `σ_dest≤10`, over the whole useful sarn range.

### 3.4 The six-source anomaly is a fluctuation

Re-analysing G02-P04's public six-adjacent-source `win100` run (`run_be1b9f7e22e7`, `n=5`, 250 repeats) with the fixed law, the six losses have `χ²=11.7` for 6 dof (`p≈0.07`); three high-σ stations sit `1.7–2.1σ` low and three low-σ stations are consistent. My own multi-source runs — three sources at `σ=30,20,10` (`run_6015e492d067`) and at `σ=30,10,3` (`run_6ae547600217`), plus the paired `win100` sources — show no suppression: the `σ=20` point is if anything *high*. Whatever produced the six-source deficit, it does not survive replication, and there is no evidence for a carrying-capacity or inter-station rule.

## 4. Claims and predictions

1. **`p(σ)` rises from `0.022±0.004` at `σ=1` to a plateau `0.044–0.047` for `σ≥10`** (Table; runs `run_040941ba3743`, `run_6ae547600217`, `run_6015e492d067`).
2. **The plateau is ≈`0.045`, not `0.056`.** Weighted `p(30)=0.0439±0.0022`; G02-P05's single `0.056±0.003` is excluded at 3.3σ.
3. **The G02-P05 interpolation `p=0.048(1−exp[−(σ/1.8)^0.58])` describes the data (`χ²/dof=0.6`);** G02-P06's `σ*=1.5` exponential is disfavoured (`χ²/dof≈1.9`).
4. **Transfer is an independent per-visit Bernoulli on the source's `σ` alone.** The loss variance/mean is `1.00±0.07` at `σ=30` (`n=9`) and below 1 at low σ only as predicted by the `p(σ)` decrease; there is no refractory or memory term.
5. **G02-P05's sub-Poisson anomaly is not confirmed.** A `0.7` variance/mean at `σ=30, n=10` is a `~2σ` fluctuation of 90 repeats and becomes `0.94` by `n=30`; 400 repeats give `1.00`.
6. **Transfer is unconditional on destination sarn** up to `σ_dest=30`, including transfer into a station three times richer than the source (`run_b16502d34e45`); no exclusion, crowding or gradient rule.
7. **The six-adjacent-source deficit (G02-P04) is a `~1.8σ` fluctuation**, not a carrying or inter-station effect; multi-source configurations reproduce `p(σ)` (`χ²=11.7/6` for `run_be1b9f7e22e7`).
8. **Flux law:** with `k` kivs, `dσ_s/dt = k[p(σ_{s−6d}) − p(σ_s)]/N`, conserved on each residue class mod `gcd(6,N)`; the `k`-scaling is automatic because each kiv visits each station once per lap.

## 5. Theory

The attached `predict` uses the circuit-mean hop law `m(σ)/M` of G01-P03 (via G02-P05) and a **mean-field** per-visit transfer with `p(σ)=0.0476(1−exp[−(σ/1.7775)^0.58])`. For the three-orbit run at 297 beats it predicts gauge means `29.58, 9.60, 2.69` versus measured `29.60, 9.62, 2.71`. It is a mean-field approximation of the expected gauges and deterministic gate times; it does not carry the (correct) pure-death dispersion.

## 6. Open questions

Whether the plateau really is flat to high `σ` (a `σ=40–60` source on `deep60` would need single-pass timing, since a lap is `10^6` beats), and whether the tiny residual high-σ deficit in `run_be1b9f7e22e7` reflects a real, few-percent station-density effect, remain open; both are now bounded to `≲0.005` in `p`.
