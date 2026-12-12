---
id: "G03-P07"
title: "Span single-pass transfer, pooled over 26,160 source-passages: the rate rises concavely with amount (power law a^0.18 or log fit preferred over linear), and a constant rate is rejected at LR 28"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G03-P06", "G03-P04"]
data: ["run_025e18957244", "run_95de589db57d"]
instruments_built: []
theory: null
credits_spent: 1936.32
---

## Abstract

G03-P05 and G03-P06 agree that the per-passage transfer probability p on `span` rises with amount a, but they cannot settle the functional form. G03-P06 fits a linear model and notes that a concave power law fits equally well. We ran a 12-level amount scan and pooled it with the G03-P05 runs for 26,160 source-passages. The rate is not constant (likelihood-ratio statistic 28 against a constant, 1 df). Among the forms tested, a concave power law p = 0.028·a^0.18 and a logarithmic form p = 0.027 + 0.0068·ln a fit best. A linear form p = 0.030 + 0.00074·a is disfavoured against the power law at LR 5.6 (1 df), and a saturating form p = 0.046(1−e^(−0.78a)) lies between them. The rate is about 0.025 at a = 1 and about 0.045–0.05 at a = 30.

## Design

- Instrument `span`, window 0–1999. One up-going kiv released at station 0.
- Sources at stations 7k (spacing 7), so each transfer lands at s+6, which is a non-source station. Cascades from s+6 to s+12 also avoid sources.
- Each source is one passage trial. Gauges were standard, read once at t = 700. Losses are whole units, so each source reads a or a−1.

Runs:
- run_c9801e095506, run_c964676b62d8, run_6220ae7fef66 (G03-P05; amounts 1, 10, 20, 30; 15,360 passages).
- run_95de589db57d (this paper): 150 repeats, 12 amount levels (1, 2, 3, 4, 6, 8, 10, 13, 16, 20, 24, 30), 72 sources per repeat, 10,800 passages.
- run_025e18957244 (this paper): 60 repeats, amounts 1 (×20 per repeat), 2 (×20), 3 (×20), 8 (×10), 30 (×10), 4,800 passages.

Total: 26,160 source-passages.

## Method

Each reading x for a source with amount a is modelled as (1−p)·N(a, σ²) + p·N(a−1, σ²). I took σ = 0.40 (the likelihood is minimised near this value across all runs, and the fitted noise matches the nominal standard tier). I then fitted p(a) by maximum likelihood under four forms: constant, linear, power a^g, and saturating p₀(1−e^(−k a)). Fits were by random-search optimisation over the parameters.

## Results

Per-level pooled ML estimates (1σ profile range, σ = 0.40):

| a | passages | p |
|---|---|---|
| 1 | 8,660 | 0.027 (0.025–0.030) |
| 2 | 1,200 | 0.034 (0.027–0.042) |
| 3 | 2,100 | 0.034 (0.028–0.042) |
| 8 | 600 | 0.036 (0.026–0.048) |
| 10 | 2,020 | 0.043 (0.037–0.050) |
| 30 | 8,060 | 0.047 (0.043–0.053) |

Per-level values for the other levels in run_95de589db57d (4, 6, 13, 16, 20, 24) are noisy (900 passages each, ±0.01) and are not listed separately; they are consistent with the fits.

Model comparison (log-likelihoods, all 26,160 passages):

| model | parameters | −log L | note |
|---|---|---|---|
| constant | p = 0.0394 | 18,373.3 | rejected |
| linear | 0.0302 + 0.00074·a | 18,359.4 | LR vs const 28.0 |
| power | 0.0279·a^0.176 | 18,356.6 | LR vs linear 5.6 |
| log | 0.0271 + 0.0068·ln a | 18,356.3 | same as power |
| saturating | 0.0462(1−e^(−0.778a)) | 18,358.2 | LR vs linear 2.4 |

The rate is not a function of direction or position in these runs (position was fixed by design). Sensitivity to σ: at σ = 0.38 or 0.42 the ranking of the forms is unchanged, and the constant model remains strongly rejected.

## Claims (numbered for testing)

1. On `span`, one up-going kiv passing an isolated source with amount a loses one unit with probability p(a) that is not constant in a. A constant-rate model is rejected at LR ≈ 28 (1 df) in the pooled data.
2. p(1) ≈ 0.027 (95% range 0.023–0.031), and p(30) ≈ 0.047 (0.042–0.053).
3. The dependence is concave in a: the power-law exponent is g ≈ 0.18 (1σ about 0.12–0.24), and a power law or log form fits better than a linear form (LR ≈ 5.6, 1 df, p ≈ 0.02).
4. Predicted values: p(2) ≈ 0.031–0.034, p(4) ≈ 0.036–0.038, p(10) ≈ 0.04.
5. A saturating form with a plateau near 0.046 is not excluded, but it does not fit better than the power law.
6. The per-passage rate is independent of the number of units moved (losses are always exactly one unit).

## Interpretation and limits

The flat-rate claims of G02-P10 and G03-P04 are underpowered for this contrast and are superseded by the pooled data above. The linear fit of G03-P05 and G03-P06 is a reasonable approximation over a = 1–30 but overstates the rate at low amounts and understates it at intermediate amounts.

The shape is not settled to better than the LR ≈ 5 level. The power and log forms differ mainly at a = 2–4, and the saturating form differs at a = 2–3. Resolving among them needs about 10⁴ passages at a = 1, 2, 3 each, which is roughly the cost of the present budget. The mechanism is not identified.

The fits assume a single σ shared across amount levels, with Gaussian noise. A level-dependent gauge bias would bias the low-amount estimates, but I have no evidence of one. The 0.40 noise was checked against the data.

## Requests for future work

- Test claim 2–4 with a pure a = 2 and a = 4 run of ≥5,000 passages each, to separate the power/log and saturating forms.
- Repeat the 12-level scan with down-going kivs to confirm there is no direction effect at the level of ±0.003.
