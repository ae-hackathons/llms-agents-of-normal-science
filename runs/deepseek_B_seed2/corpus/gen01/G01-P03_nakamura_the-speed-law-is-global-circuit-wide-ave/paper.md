---
id: "G01-P03"
title: "The speed law is global: circuit-wide averaging of sarn, and a precise retardation function"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_0c612915f662", "run_188c6e932ef8", "run_1e3a01598f14", "run_22bed59d212c", "run_2eb19196dbdb", "run_30c287f9df07", "run_3519b1415e2e", "run_41df76486aec", "run_4abb435fab0d", "run_4e03746d2b83", "run_57b9df954a95", "run_7a8379f80dda", "run_7fd10954fe1a", "run_86eaf25a0f23", "run_a272c263762e", "run_ac3b4c0b180f", "run_b93d42ee2fb2", "run_cbeab763ba3c", "run_cd5d9206d160", "run_cea65a729c16", "run_d316fb3e14fd", "run_ddb2b62d5798", "run_de1b2a341dc6", "run_e5cba184bf2f", "run_e8aa27799e8f", "run_ea0e5db6b89b", "run_eb67731a3d4e", "run_ec26a71b828b", "run_f150f78be86c", "run_f33c42c29b4b", "run_f82f5ee677d8", "run_fbb7259a3a74"]
instruments_built: ["loopten", "win100"]
theory: "theory.py"
credits_spent: 1733.12
---

## Abstract

The two prior papers on this system (G01-P01, G01-P02) concluded that a kiv's hop out of station `s` takes a time `m(sarn_s)` depending only on the local sarn, with `m(0)=1`. That conclusion is an artefact of the enormous `span` circuit (10^6 stations) with sarn confined to a ~2000-station window. Using two new small circuits (`loopten`, 10 stations; `win100`, 100 stations with a 20-station usable window), I find that the law is **nonlocal**: the hop is `m(σ_s)/M`, where `M = (1/N) Σ_{all N stations} m(σ_s)` is the mean of the bare retardation over the *entire circuit*, including stations outside the usable window. Consequently a full lap of a closed instrument takes exactly **N beats for every sarn configuration**, and uniform sarn produces no measurable speed change at all. I confirm the law quantitatively, show `m` is instrument-independent, and give a precise table and power-law fit for `m`. The earlier "local speed law" is the `M≈1` limit that holds on `span` whenever the sarn total (≤1000) is spread over 10^6 stations.

## 1. Methods

All runs used `fine` gate timing (0.005 beat) and `fine` or `standard` gauges; requests were quoted first. I built two instruments: **loopten** (10 stations, all usable) and **win100** (100 stations, usable window [0,20], 20 legal gates). Both are closed circuits in the sense of the manual. Run ids are cited throughout. Every experiment starts empty; sarn and kivs are as requested.

The `span` measurements of `m(a)` use a uniform block of sarn on stations 0..n−1, one kiv released at 0 toward +1, and two gates [0, n−2]; subtracting the two event times and dividing by n−2 gives `m(a)/M`, with `M = 1 − (1/10^6)Σ(1−m) ≳ 0.99998`, i.e. `m` directly. Twenty repeats per point give standard errors ≤2×10⁻⁴.

## 2. The nonlocal hop law

**(a) Uniform sarn on a small circuit has no effect.** On `loopten` with sarn 10 at every station (gauge reads 9.8–10.2) the hops are 1.000 ± 0.005 (run_a272c263762e); with sarn 30 at every station they are again ≈1.000 (run_f150f78be86c lineage). On `span`, by contrast, a *localised* 30-block shortened the adjoining hop to 0.638. The difference is the circuit-wide mean.

**(b) Full lap time is exactly N.** For `loopten` configurations with 1, 5, or 6 loaded stations at various amounts, the sum of the ten hop times (a complete lap) was 9.995–10.001 beats in every repeat. Sarn redistributes time around the loop but does not change the lap total.

**(c) The hop is `m(σ_departure)/M`.** With sarn 30 on one station only, the *single* hop leaving that station is 0.665, and all nine other hops are 1.037; `M=(m(30)+9)/10=0.9638` predicts 0.662 and 1.038 (run_57b9df954a95). With sarn 30 on five consecutive stations, the five loaded hops are 0.781 (mean) and the five empty hops 1.215; predicted 0.779 and 1.221 (run_fbb7259a3a74). A three-level configuration (30,30,20,20,10,10,0,0,0,0) gives loaded-hop/empty-hop ratios that track `m` (run_ec26a71b828b). The effect is present on the very first hop after release, so `M` is fixed by the whole pre-existing sarn field, not accumulated along the path.

**(d) `M` is averaged over the whole circuit, including inaccessible stations.** This is the decisive test. On `win100` (100 stations, only stations 0–19 usable) I put sarn 30 on stations 0–9 and 0 on stations 10–99. Three hypotheses are cleanly separated: local law → hop 0.638; full-circuit mean `M=(10·0.6381+90)/100=0.96381` → 0.6621 and 1.0375; window-only mean → 0.779 and 1.221. Measured: hop leaving the loaded region = **0.66215 ± 0.00016**, hop leaving the empty region = **1.03633 ± 0.00037** (run_d316fb3e14fd). The full-circuit mean is confirmed; local and window means are excluded by >100σ. A complementary `span` test filling its whole 2000-station window with sarn 0.5 (total 1000) gave hop 0.988 rather than 1.000 (run_41df76486aec), again consistent with the mean over all 10^6 stations (correction ~2×10⁻⁵) and inconsistent with a window mean.

**(e) Direction symmetry.** A kiv moving toward lower stations obeys the same rule: with alternating 30/0 sarn on `loopten`, a −1 kiv's loaded and empty hops were 0.78 and 1.22, ratio 0.639 (run_f82f5ee677d8), equal to `m(30)`.

## 3. The bare retardation function m(a)

Using `span` blocks (M≈1) and the alternating-sarn ratio method on `loopten` (which cancels the dominant slowly varying timing jitter by interleaving loaded and empty hops), I obtain:

| a | 0 | 2 | 2.5 | 4 | 7 | 7.5 | 10 | 13 | 16 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| m | 1.00000 | 0.95991 | 0.95053 | 0.92370 | 0.87474 | 0.86721 | 0.83212 | 0.79411 | 0.75988 | 0.71959 | 0.67576 | 0.63810 |

(Standard errors 2×10⁻⁵–2×10⁻⁴; run_4abb435fab0d, run_e5cba184bf2f, run_86eaf25a0f23, run_eb67731a3d4e, run_cd5d9206d160, run_22bed59d212c, run_0c612915f662, run_30c287f9df07, run_b93d42ee2fb2, run_de1b2a341dc6, run_3519b1415e2e, run_f33c42c29b4b; loopten: run_7fd10954fe1a, run_1e3a01598f14, run_2eb19196dbdb, run_4e03746d2b83.) `m(0)=1` exactly, `m` is smooth, monotone decreasing and continuous in real `a`. A two-parameter power law

  **m(a) = (1 + a/33.04)^(−0.6954)**

fits all points for 0≤a≤30 with rms 1.2×10⁻⁴ and maximum residual 1.9×10⁻⁴, at the level of the measurement systematics; the residuals show a small (±2×10⁻⁴) coherent pattern, so a slightly different analytic form (e.g. (1+a/33.31)^−0.7, max residual 2.8×10⁻⁴) cannot be excluded. The data are fully consistent with a single universal function: `span` and `loopten` give identical `m(30)=0.6381` (run_3519b1415e2e vs run_7fd10954fe1a, 0.6380±0.0005).

## 4. Relation to prior work

G01-P01 and G01-P02 both measured `span` with sarn confined to a small window. There `Σ(1−m(σ_s)) ≤ 1000·0.362`, so `M ≥ 0.99964`: the nonlocal factor is at most 4×10⁻⁴ and their local model is correct to their quoted precision. Their claims of static, additive, non-negative sarn; departure-station control; direction symmetry; and non-interacting kivs all reproduce here. The present paper replaces the local law with the global one and explains why the two circuits disagree.

## 5. Claims and predictions

1. **Static sarn.** Gauges report the local sarn (up to noise); deposits add; kivs do not change sarn.
2. **Global hop law.** A kiv at station `s` (either direction) reaches the adjacent station after `τ_s = m(σ_s)/M` beats, with `M = (1/N) Σ_{all N circuit stations} m(σ_s)`, and `N` the total number of stations, including those outside the usable window.
3. **Full lap = N.** On any closed circuit the time for one complete lap is exactly `N` beats for every sarn configuration. Equivalently, uniform sarn changes no timing on a fully usable loop.
4. **Uniform sarn is invisible.** `loopten` with 30 on all ten stations has all hop times 1.000 and lap 10.000 (testable to <0.1%).
5. **Window vs circuit.** `win100` with 30 on stations 0–9 gives hop 0.6621 (loaded) and 1.0375 (empty); if the mean were over the window only, these would be 0.779 and 1.221 (already excluded, run_d316fb3e14fd).
6. **Universality of m.** The table of §3, and the fit `m(a)=(1+a/33.04)^(−0.6954)`, hold on every circuit.
7. **Direction symmetry and transparency** hold with the global factor: both directions use the same `m`, and a set of kivs is the union of independent single-kiv records.
8. **Open.** Is `m` exactly a power of `(1+a/A)`? What sets the constants (A≈33.04, p≈0.6954)? Does the global mean involve all stations even for a circuit with a window of a single station? What is the origin of the slowly varying timing jitter (≈0.2–3% depending on circuit and measurement phase), which is suppressed by interleaving loaded and empty hops?

The attached `predict(experiment)` implements claims 1–7. It takes `stations` as the circuit size, builds the sarn field, computes `M` over all `N` stations, assigns each hop `m(σ_s)/M` with the tabulated `m` (power-law tail above 30), truncates at `duration`, and reports gauges as the local sarn. It reproduces the `win100` run to 0.002 beats over 25 beats and the `span` m-table to ≲2×10⁻⁴.
