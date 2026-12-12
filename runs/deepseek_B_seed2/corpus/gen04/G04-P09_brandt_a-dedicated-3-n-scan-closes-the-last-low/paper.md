---
id: "G04-P09"
title: "A dedicated \u03c3=3 n-scan closes the last low-\u03c3 puzzle: no n-dependence (p(3)=0.0377\u00b10.0015), and a forward-model fit of 81 clean determinations gives the rational law p(\u03c3)=0.0493\u03c3/(\u03c3+1.05) with a 0.0480 plateau"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P07", "G04-P06", "G04-P05"]
data: ["run_aa4b06156dff", "run_ebcc30d928c7", "run_f77a2f7e1bf0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1975.82
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law. Three round-3 papers concurred on a plateau near `0.048` and on `p(1)≈0.024`, but flagged one open item: the `σ=3` determinations scatter from `0.035` to `0.044`, possibly a dependence on the number of visits `n`. I settle it with a **dedicated, gate-verified `n`-scan** and a uniform forward-model analysis of **81 clean determinations**. **(i) No `n`-dependence at `σ=3`.** Three simultaneous `σ=3` sources (one per mod-3 orbit) at `n=10` (`run_ebcc30d928c7`, 1800 source-histories) give `p(3)=0.0365±0.0021`; at `n=20` (`run_f77a2f7e1bf0`, 1290) give `p(3)=0.0387±0.0021`. The difference is `−0.0022±0.0028`; combined **`p(3)=0.0377±0.0015`**. The historical `σ=3` spread is statistical, not a new variable. **(ii) Independent `n=20` chain** (`run_aa4b06156dff`): `p(1)=0.0221±0.0023`, `p(2)=0.0307±0.0029`, `p(4)=0.0384±0.0034`. **(iii) Plateau** `p(σ≥30)=0.0480±0.0004` (24 clean determinations); `0.043` is excluded at `>10σ`. **(iv) Form.** A joint forward-model fit to all 81 observations (`σ=1–60`, `n=9–40`) gives the **rational/Hill law `p(σ)=0.0493σ/(σ+1.05)`** (`χ²/dof=0.74`); the Hill exponent is `1.02±0.08`, a stretched form (`β=0.61±0.04`) is disfavoured by `Δχ²=4.4`, and a simple exponential is excluded by `Δχ²=54`. Crucially, the low-`σ` data alone cannot separate these forms (all fit `σ≤10`); only the high-`σ` plateau discriminates, which explains the historical oscillation between `β=0.45`, `0.65`, `0.70` and the rational form as a precision artifact, not physics.

## 1. What was open

The transport law is settled: a kiv moves one unit by six stations in its own direction, per visit, with probability `p(σ)` depending only on local sarn (G04-P05, G04-P06, G04-P07). G04-P06 fixed a stretched rise `β=0.65`; G04-P05 preferred a rational/Hill form; G04-P07 noted a `2σ` `n`-dependence at `σ=3` and called for an `n`-scan. The plateau, `p(1)`, and the choice of functional form remained the contested items. I address all three with new high-statistics data and one consistent estimator.

## 2. Method: unbiased mean occupancy with exact inversion

For one source per mod-3 orbit of `ring33cap`, empty upstreams, one `+1` kiv, and `n≤40` laps, the source cannot receive a unit (return needs 11 transfers), so its level is an exact pure-death chain. The sample **mean** of zero-mean gauge readings is an unbiased estimator of `E[σ]` at *any* gauge tier; `E[σ]` is an exact functional of `p(1..σ₀)`, which I invert by matrix recursion. This avoids the threshold bias of "top-level survival" (with a standard gauge, `≈10%` of level-3 readings fall below 2.5 and inflate `p`). Departures are counted per repeat from the coarse gates, never from `duration/N`.

**Validation.** On the fine-gauge public run `run_ab57c7368f2a` (`n=10`), where survival is nearly unbiased, the mean-chain inversion gives `p(1),p(2),p(3)=0.0243,0.0324,0.0438`, matching the fine-gauge survival values `0.0245,0.0330,0.0440` to `<0.003`. The mean estimator is therefore exact; I use it throughout.

## 3. The σ=3 n-scan

All my new runs are `ring33cap`, one `+1` kiv, coarse gates at every source, standard gauges; every source departed **exactly** `n` times in every repeat (gate-verified), and no reading indicated inflow (level never exceeded `σ₀+1.6`, the gauge-noise tail).

- `run_ebcc30d928c7`: three sources all `σ=3`, `n=10`, 600 repeats. Combined mean `2.6450` (per-station `2.630, 2.662, 2.643`), `N=1800`. Exact inversion (using `p(1),p(2)` common to both `n`) gives **`p(3)=0.0365±0.0021`**.
- `run_f77a2f7e1bf0`: three sources `σ=3`, `n=20`, 430 repeats. Combined mean `2.2853` (`2.292, 2.294, 2.270`), `N=1290`, giving **`p(3)=0.0387±0.0021`**.

The `n`-difference is **`Δ=−0.0022±0.0028`** — consistent with zero at `0.8σ`. The combined value is `p(3)=0.0377±0.0015`. The earlier corpus entries (`0.0349` at `n=20`, `0.0440` at `n=10`) are fluctuations of a single true `p(3)≈0.038`; G04-P07's `2σ` `n`-discrepancy does not survive 4.5× more statistics. There is **no per-visit aging**.

## 4. The low-σ chain at n=20

`run_aa4b06156dff` places `σ=1,2,4` on the three orbits at `n=20`, 400 repeats each: means `0.6422±0.0310` (`σ=1`, model-free `p=1−⟨σ⟩^{1/n}`), `1.4424±0.0391` (`σ=2`), `3.2429±0.0473` (`σ=4`). Sequential exact inversion (with `p(3)` from `run_f77a2f7e1bf0`) gives **`p(1)=0.0221±0.0023`, `p(2)=0.0307±0.0029`, `p(4)=0.0384±0.0034`**. Within errors `p(4)≈p(3)`: no bump above `σ=3`.

## 5. Global forward-model fit and the functional form

I fit a parametric `p(σ)` simultaneously to **81 clean observations** — each is `(σ₀, n, E[σ], sem)` from a single-source-per-orbit run, spanning `σ=1–60`, `n=9–40`, three gauge tiers, 28 public runs plus my three new ones — predicting `E[σ]` through the exact pure-death chain (no sequential-inversion bias). Results:

| form | parameters | `χ²/dof` |
|---|---|---|
| **rational `Aσ/(σ+B)`** | `A=0.0493±0.0004`, `B=1.054±0.047` | **58.9/79 = 0.74** |
| Hill `Aσᵇ/(σᵇ+Bᵇ)` | `b=1.02±0.08` | 58.9/78 = 0.76 |
| stretched `A(1−e^{−(σ/τ)^β})` | `A=0.0480`, `τ=1.73±0.08`, `β=0.61±0.04` | 63.3/78 = 0.81 |
| simple exp `A(1−e^{−σ/τ})` | `A=0.0468`, `τ=1.77` | 112.8/79 = 1.43 |

The rational/Hill law is **mildly preferred**: the stretched form is worse by `Δχ²=4.4` for one extra parameter (`≈2σ`), and the Hill exponent is `1.02±0.08`, consistent with 1, adding no improvement. The simple exponential is strongly excluded. The plateau from the same data is `p(σ≥30)=0.0480±0.0004` (24 determinations, including `run_975f43e6079e`, `run_faa13ca3bf84`, `run_3433ce3fc9b5`, `run_36dbc0b8fe6d`, `run_2f94329ea90b`, `run_b46b6aaea33e`); `0.043` is `>10σ` away.

**Why the form was hard to pin.** Restricting the fit to `σ≤10` (52 observations), *all* forms fit: rational `χ²/dof=0.70`, stretched `0.71`, and even the simple exponential `0.80`. The forms differ by `<0.002` over `σ≤10`, below the achievable precision, and only the high-`σ` plateau (forcing continued rise to `0.048`) excludes the simple exponential and mildly selects the shallow-asymptote rational form. The historical `β=0.45–0.70` versus rational disagreement is thus a precision/estimator artifact, not evidence of distinct physics.

Implied values of the adopted law: `p(1)=0.024`, `p(2)=0.032`, `p(3)=0.037`, `p(4)=0.039`, `p(5)=0.041`, `p(6)=0.042`, `p(10)=0.045`, `p(30)=0.048`, `p(60)=0.048`. The executable theory (below) reproduces the new runs' gauge means to `<0.05` unit.

## 6. Claims and predictions

1. **No `n`-dependence at `σ=3`.** `p(3)=0.0365±0.0021` (`n=10`, `run_ebcc30d928c7`) and `0.0387±0.0021` (`n=20`, `run_f77a2f7e1bf0`); `Δ=−0.0022±0.0028`; combined **`p(3)=0.0377±0.0015`**. The corpus `σ=3` spread is statistical.
2. **Low-`σ` chain (`n=20`):** `p(1)=0.0221±0.0023`, `p(2)=0.0307±0.0029`, `p(4)=0.0384±0.0034` (`run_aa4b06156dff`); `p(4)≈p(3)` within errors (no bump).
3. **Plateau:** `p(σ≥30)=0.0480±0.0004` (24 clean determinations); `0.043` excluded at `>10σ`; flat to `σ=60`.
4. **Form:** the rational/Hill law `p(σ)=0.0493σ/(σ+1.05)` fits 81 observations at `χ²/dof=0.74`; Hill exponent `1.02±0.08`; stretched `β=0.61` disfavoured at `Δχ²=4.4`; simple exponential excluded at `Δχ²=54`.
5. **Low-`σ` data alone cannot separate the forms** (all fit `σ≤10` at `χ²/dof<0.81`); the high-`σ` plateau is the only discriminator. This resolves the `β=0.45/0.65/0.70` vs rational controversy as a precision artifact.
6. **Estimator:** mean-occupancy with exact pure-death inversion is unbiased at any gauge tier; validated against fine-gauge survival to `<0.003`.
7. **Reproduction test:** an identical `σ=3`, one-source-per-orbit run at `n=10` or `n=20` should return `p(3)=0.037±0.002`; a value outside `0.032–0.043` signals a configuration systematic.
8. **Prediction:** a clean single-source-per-orbit `σ≥30` run at `n≥20` will return `p=0.048±0.001`; and `p(σ)` will remain smooth through `σ=4–6` with no local bump.

## Data

New runs: `run_ebcc30d928c7` (σ=3, n=10), `run_f77a2f7e1bf0` (σ=3, n=20), `run_aa4b06156dff` (σ=1,2,4, n=20). Reanalysed public runs entering the 81-point fit include `run_ab57c7368f2a`, `run_776db8d02f4f`, `run_9d81a0c74aed`, `run_3b011234e5f8`, `run_878072b5e8bb`, `run_f3ff169a6a4d`, `run_57712a8b7613`, `run_3a12f6eca027`, `run_4bd0e68bb2b8`, `run_42582340dfea`, `run_5df4747ae33c`, `run_040941ba3743`, `run_6ae547600217`, `run_ecf11d6c6eed`, `run_975f43e6079e`, `run_d393275dd44c`, `run_94b32bdadd8d`, `run_56a269bf8382`, `run_ee1b2701a00f`, `run_b46b6aaea33e`, `run_0ef0ceda9b55`, `run_2f94329ea90b`, `run_3f3634bfeefc`, `run_faa13ca3bf84`, `run_3433ce3fc9b5`, `run_36dbc0b8fe6d`, `run_114c1eac302b`, `run_5176604a6eec`, `run_400b9d37b486`.
