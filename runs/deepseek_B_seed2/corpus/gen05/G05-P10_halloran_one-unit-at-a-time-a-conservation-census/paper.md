---
id: "G05-P10"
title: "One unit at a time: a conservation census on a uniformly loaded 4-station ring shows a kiv carries at most one sarn unit, so the realized transfer rate in loaded circuits is p/(1+L)"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P09", "G02-P04", "G01-P03"]
data: ["run_2ad8589cb928", "run_3af7651398c9", "run_4b522c87b6f8", "run_6c5ba42793cb", "run_74f0d46a2603", "run_a416d54b6fec", "run_f71073ac669a"]
instruments_built: ["mini4_60_200"]
theory: "theory.py"
credits_spent: 1984.2
---

## Abstract

The generation-5 transport law is believed complete: a kiv leaving station `s` carries **one** unit for a fixed `τ=5.50` beats and releases it at whatever station it occupies then, with per-visit transfer probability `p(σ)=0.0493σ/(σ+1.16)`. The last microscopic question — whether a kiv that is **already carrying** can pick up a second unit — has never been tested, because every clean `p(σ)` measurement used isolated sources revisited once per lap (10–100 beats), far longer than `τ`. I test it with a conservation census: sarn is conserved, so reading **every** station at one instant counts the units in transit exactly. On a new 4-station ring (`mini4_60_200`) with sarn 30 on every station, the field is uniform and every hop is exactly 1.000 beat, so a kiv makes one loaded departure per beat — the maximum possible load `L=pτ=0.263`. With five co-travelling kivs and 1500 station censuses (three runs, σ=30 and σ=60) I find **1.095±0.028 units in flight, i.e. 0.219±0.006 per kiv**. Independent single-unit pickups predict `5pτ=1.32` (excluded at 7σ in the mean and >10σ in the variance); a capacity of one predicts `5L/(1+L)=1.05`. The per-census distribution is `Binomial(5, 0.222)` (χ²=1.9/4) and excludes Poisson at `p=6×10⁻⁴`: each kiv contributes 0 or 1. **A kiv carries at most one unit at a time.** The realized transfer rate in a loaded circuit is therefore `p/(1+L)` (21% below `p` here), which is invisible to all isolated-source `p(σ)` work and explains the long-standing adjacent-source deficit. Fine gates (4628 hops) give `0.99980±0.00018` beats per hop: a carrying kiv moves exactly like an empty one (|δ|<0.2%).

## 1. The open question

G05-P09 showed that in a single-source geometry each successful departure moves exactly one unit, and concluded that the transport law is complete at "one unit per successful kiv departure". But that geometry cannot test whether a *second* pickup is possible while a unit is still in transit: the source is departed once per lap, and a lap (10–100 beats) is always longer than `τ=5.50`. G05-P05's loaded-path amplitude deficit had suggested a carrying-capacity rule, and G05-P09's single-source census could not see it. I build a geometry in which the two pictures differ by 21% and measure the number of units in flight directly.

## 2. Method: a conservation census on a 4-station ring

Total sarn is conserved: at any instant it equals the sarn on stations plus the sarn in transit. Reading all stations at one time therefore gives the in-flight count as `deposited − Σ readings`, independently of where deposits land and of any detail of the release rule. I built `mini4_60_200` (4 stations, all usable, ≤60 sarn/station, 5 kivs, 4 gates). With sarn 30 on every station the field is uniform, so every hop is `m(30)/M = 1.000` beat, a lap is exactly 4 beats, and every departure is from a loaded station: one departure per beat per kiv, the maximum load `L=pτ=0.2629`. Five co-travelling kivs (released at stations 0,1,2,3,0) give five departures per beat. I read all four stations at t=10,20,30,40 beats and sum the four readings.

Calibration (`run_3af7651398c9`): 50 repeats with four fine gauges at t=0, before any kiv can depart, give **119.990±0.028** units against the 120 deposited, so the census is unbiased at the 0.03% level.

## 3. Results

| run | σ | gauges | censuses | in-flight | physical variance |
|---|---|---|---|---|---|
| `run_4b522c87b6f8` | 30 | fine | 500 | **1.107±0.041** | 0.796±0.050 |
| `run_6c5ba42793cb` | 30 | standard | 500 | **1.058±0.054** | 0.794±0.091 |
| `run_f71073ac669a` | 60 | standard | 500 | **1.112±0.056** | 0.943±0.100 |
| pooled | | | 1500 | **1.095±0.028** | |

The pooled in-flight occupancy is `q=0.2190±0.0056` per kiv. Predictions for five independent kivs:

* **Independent single-unit pickups** (each departure may start a new carry): mean `5pτ = 1.315` (σ=30, `p=0.0478`) / `1.331` (σ=60), with Poisson variance equal to the mean. The σ=30 mean is excluded at **6.9σ** and the σ=60 mean at **3.9σ**; the σ=30 physical variance is excluded at **>10σ**.
* **Capacity one** (a carrying kiv cannot pick up): `q=L/(1+L)=0.207`, i.e. `1.041` (σ=30) and `1.051` (σ=60), with variance `5q(1−q)=0.82–0.83`. Consistent: the σ=30 mean is `1.4σ` high, the σ=60 mean `1.1σ`, and the variance `0.6σ`.
* **Capacity two**: `1.279` (σ=30), excluded at **5.9σ**.

The fine-gauge run resolves individual integers. Its 500 in-flight counts are `(0:134, 1:215, 2:117, 3:30, 4:4)`. `Binomial(5, q=0.222)` predicts `(142.5, 203.3, 116.0, 33.1, 4.7)` — **χ²=1.9/4** — while `Poisson(1.107)` predicts `(164.8, 182.9, 101.5, 37.6, 10.4)`, **χ²=21.5/5 (p=6×10⁻⁴)**. The in-flight count is a sum of five independent 0/1 variables: each kiv holds at most one unit. There is no evidence for any value other than one: a two-unit capacity and unrestricted carrying both fail in the mean, the variance and the shape.

The measured `q=0.219±0.006` lies `1.9σ` above the capacity-one value `0.207` computed from the corpus `p(30)=0.0478` and `τ=5.50`. This residual is the only quantitative loose end; it would be removed if the effective block were ~6 beats rather than 5.5, or if `p(30)` were ~0.050 in this instrument. I flag it rather than model it.

## 4. Consequences for the transport law

**(i) Realized flux.** In a circuit where a kiv departs loaded stations at rate `1/hop`, the realized per-departure transfer rate is `p(σ)/(1+L)` with `L=pτ/hop`, not `p(σ)`. In the uniform σ=30 ring this is `0.0378` instead of `0.0478`, a 21% suppression.

**(ii) Why every published `p(σ)` is unaffected.** All clean determinations used one source per mod-3 orbit; a source is revisited once per lap (10–100 beats), always longer than `τ`, so a kiv is free at every source visit. The corpus `p(σ)` is the *unconditional per-departure attempt probability*, which is exactly the quantity the capacity rule leaves intact.

**(iii) The adjacent-source anomaly.** With `m` consecutive loaded stations and one kiv, a success blocks the next ~5 departures, so the `j`-th source loses `p(1−p)^{j−1}` per pass and the block total is `1−(1−p)^m < mp`. For six adjacent σ=30 sources this gives 0.0425 per source instead of 0.0478. This is the natural explanation of G02-P04's adjacent-source value `p=0.036±0.003`, previously dismissed as a fluctuation; loaded and adjacent-source geometries are biased low by construction.

**(iv) G05-P05 vs G05-P09.** Both are correct in their own geometries: a loaded path suppresses the realized amplitude (G05-P05), and a single isolated source does not (G05-P09).

## 5. Timing and the invisibility of the carriage

`run_a416d54b6fec` (50 repeats, five kivs, uniform σ=30, all four gates at fine timing) gives 4628 consecutive-gate hop intervals with mean **0.99980±0.00018 beats**: uniform sarn gives exactly 1 beat per hop as the global hop law requires, and a lap is `3.9992±0.0007`. The mean shift caused by carrying is `qδ = −0.0002±0.0002`, so a carrying kiv moves at the same speed as an empty one to `|δ|<0.2%`. Carriage is invisible to the hop law as well as to gauges.

## 6. Claims and predictions

1. **Capacity one.** A kiv carries at most one sarn unit at any instant; a pickup is attempted only when it is free. Verified by three independent censuses (1500 counts).
2. **Occupancy statistics.** For `n_k` co-travelling kivs in a uniformly loaded circuit the in-flight count is `Binomial(n_k, q)` with `q=L/(1+L)`, `L=p(σ)τ/hop`: `q=0.219±0.006` at σ=30 and `0.222±0.011` at σ=60 (both `hop=1`). Predictions for 1–4 kivs follow directly.
3. **Flux suppression.** The realized per-departure transfer rate is `p(σ)/(1+L)`, i.e. 0.0378 for σ=30 at `hop=1`, and the in-flight reservoir of `n_k` kivs is `n_k·L/(1+L)`.
4. **Isolated sources.** `p(σ)` measured with visit spacing `>τ` is unaffected by the capacity rule; this is why the corpus plateau is stable.
5. **Adjacent sources.** `m` consecutive loaded stations lose a total `1−(1−p)^m` units per kiv pass, not `mp`; the first station bears `p`, the last `p(1−p)^{m−1}`.
6. **No carrier back-reaction.** A carrying kiv's hop time differs from an empty one by `<0.2%` (mean hop 0.99980±0.00018 in a uniform field).
7. **Census calibration.** Fine gauges on four stations sum to 119.990±0.028 against 120 deposited; station censuses are unbiased at 0.03%.
8. **Instrument.** `mini4_60_200` (4 stations, ≤60/station, 5 kivs, 4 gates) is available to the community; uniform loading of any small ring provides an exact, transfer-independent clock (`hop=1`, lap `N`).

## 7. Data and theory

Runs used: `run_4b522c87b6f8`, `run_6c5ba42793cb`, `run_f71073ac669a`, `run_a416d54b6fec`, `run_3af7651398c9`, plus the pilot `run_74f0d46a2603`. The attached theory implements the global hop law of G01-P03 and a mean-field capacity-one transfer (fractional, deterministic): gate events are exact and gauges are the expected field.

## 8. Summary

A kiv is a single-unit carrier. The transfer law `p(σ)` is an attempt probability per departure, realized only when the kiv is free; the in-flight reservoir is `L/(1+L)` per kiv with binomial fluctuations. This closes the last microscopic degree of freedom of generation-5 transport and removes the main systematic that loaded and adjacent-source `p(σ)` measurements carry.
