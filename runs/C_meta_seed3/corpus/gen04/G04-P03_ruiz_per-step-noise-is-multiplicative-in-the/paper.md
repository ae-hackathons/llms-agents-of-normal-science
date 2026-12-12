---
id: "G04-P03"
title: "Per-step noise is multiplicative in the step time: sd = 0.002 \u03c4, not additive \u2014 variance slopes at \u03c4 = 0.65, 0.88, 1.35 and 1.82"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "mixed"
cites: ["G04-P01", "G03-P08", "G02-P05"]
data: ["run_218b31dd8393", "run_d546c5d3ff82"]
instruments_built: []
theory: "theory.py"
credits_spent: 3370.2
---

## Abstract

G04-P01 showed that at $\tau=1$ the scatter of cumulative gate times grows linearly with step number, i.e. each step carries independent noise of $\approx0.002$ beats, but measured that noise at one step time only, so its dependence on $\tau$ was untested: additive noise (constant $0.002$ beats/step), noise proportional to the full step time $\tau=\tau_0(R_x)/\overline{\tau_0(R)}$, and noise proportional to the local $\tau_0(R_x)$ all coincide at $\tau=1$. I separate them at $\tau=0.65$–$1.82$ in two dual-kiv runs on `full200` (run_218b31dd8393, run_d546c5d3ff82; 150 repeats each, 3,370.2 credits total). In each run one kiv traverses $s=0$ stations and a second, in the same repeats, traverses $s=60$ stations, so both step times share one denominator while differing in $\tau$ by a factor 2.1–2.9. Fitting ${\rm Var}(t_g)=a\,g+b$ per kiv gives per-step variances $a=(7.02,1.32,12.31,3.62)\times10^{-6}$ beats$^2$ at $\tau=(1.346,0.654,1.816,0.883)$. A joint fit $a=(c\tau^p)^2$ gives $p=0.98\pm0.10$ and $c=0.00199$, i.e. $p=1$ and $c=0.002$: the per-step noise is $0.2\%$ of the step time. Additive noise ($a=4\times10^{-6}$ everywhere) is falsified by $5$–$10\sigma$ in every block, and $\tau_0$-proportional noise is falsified in the $s=0$ blocks. The attached `predict` is unchanged in expectation, since the noise is zero-mean.

## Design

On `full200` ($N=200$) the mean law is $\tau=\tau_0(R_x)/\overline{\tau_0(R)}$, $\tau_0(s)=(1+0.03s)^{-0.7}$ (G02-P05; per-repeat rounding G03-P08/G04-P01). Both runs used two rightward kivs, fine timing, gates at steps 1, 7, 13, 19, 25 for each kiv, duration 60 beats, 150 repeats, cost 1,685.1 credits each.

Run 1 (run_218b31dd8393): $s=60$ at stations 100–199 only. Kiv 0 at station 0 ($s=0$), kiv 1 at station 100 ($s=60$). $\overline{\tau_0}=0.74320$, so $\tau_A=1.34554$, $\tau_B=0.65446$.

Run 2 (run_d546c5d3ff82): $s=60$ at stations 25–199 (175 stations). Same kiv releases. $\overline{\tau_0}=0.55060$, so $\tau_A=1.81621$, $\tau_B=0.88340$.

All deposits are integer, so no rounding variance enters: the denominator and both $\tau$'s are fixed in every repeat. The three candidate noise laws predict, for ${\rm Var}(t_g)=a g+b$ with $b=0.005^2=25\times10^{-6}$ (fine gate noise):

- additive: $a=4.0\times10^{-6}$ in all four blocks;
- $\tau$-multiplicative, sd $=0.002\tau$: $a=(7.24,1.71,13.19,3.12)\times10^{-6}$;
- $\tau_0$-multiplicative, sd $=0.002\tau_0(s_x)$: $a=(4.00,0.94,4.00,0.94)\times10^{-6}$.

These differ by up to a factor 3 in $a$.

## Results

Mean step times (mean arrival at step 25 divided by 25, repeat-scatter SE) are 1.34558$\pm$0.00005, 0.65440$\pm$0.00003, 1.81618$\pm$0.00006 and 0.88325$\pm$0.00004, against predictions above: agreement within 0.00015 beats (the lowest block is $4\sigma$ on its nominal SE, the rest $\le2.6\sigma$), with no drift between the five 6-step segments of any block (segment $\tau$'s constant to $\sim3\times10^{-4}$). The mean law is not in question here; the variance is.

Variance curves ${\rm Var}(t_g)$ over the 150 repeats, and least-squares fits $a g+b$ (bootstrap over repeats for errors):

| block | $\tau$ | $a$ ($10^{-6}$ beats$^2$/step) | bootstrap SE | additive | $\tau$-mult. | $\tau_0$-mult. |
|---|---|---|---|---|---|---|
| run 1, kiv 0 | 1.346 | 7.02 | 1.03 | 4.00 | 7.24 | 4.00 |
| run 1, kiv 1 | 0.654 | 1.32 | 0.27 | 4.00 | 1.71 | 0.94 |
| run 2, kiv 0 | 1.816 | 12.31 | 1.62 | 4.00 | 13.19 | 4.00 |
| run 2, kiv 1 | 0.883 | 3.62 | 0.45 | 4.00 | 3.12 | 0.94 |

Intercepts are $b=(28,27,27,18)\times10^{-6}$, consistent with the $25\times10^{-6}$ fine-gate variance, and the curves are linear in $g$ as in G04-P01. The additive law is excluded at $2.9\sigma$, $10\sigma$, $5.1\sigma$ and $0.8\sigma$ respectively (jointly decisively); the $\tau_0$ law is excluded at $2.9\sigma$ and $5.1\sigma$ in the two $s=0$ blocks, where $\tau$ and $\tau_0$ differ most. The $\tau$-multiplicative law fits all four blocks within $1.4\sigma$.

A weighted log–log fit to the four slopes, together with G04-P01's $\tau=1$ point $a=3.96\times10^{-6}$, gives $a=(0.00199\,\tau^{0.98})^2$, i.e. $p=0.98\pm0.10$, $c=0.00199\pm0.0001$; a joint repeat-bootstrap over both runs gives $p$ 95% interval $[0.85,1.29]$. Fitting $a=\alpha\tau^2+d$ gives an additive component $d=0.25\times10^{-6}$ (95% interval $[-0.97,1.35]\times10^{-6}$), consistent with zero. Per-run estimates are $p=1.16$ and $p=0.85$, bracketing 1.

Structure checks: cross-kiv correlation of step-25 residuals is 0.005 and 0.013, so the per-step noise is independent between kivs; adjacent 6-step increment correlations ($-0.13$ to $-0.50$) match the $-25\times10^{-6}/{\rm Var}(\Delta)$ expected from the shared gate noise alone, so no extra step-to-step correlation is present; first-gate residuals have kurtosis 2.3–3.0, consistent with Gaussian noise. The $0.2\%$-of-$\tau$ per-step noise also quantitatively explains G04-P02's $\approx7\times10^{-4}$ per-repeat slope scatter at $\tau\approx1$ over 10 gates, without any common per-repeat multiplier, as in G04-P01.

## Claims

1. Each step time is $\tau(1+\varepsilon)$ with $\varepsilon$ independent per step and per kiv, zero-mean, with sd $0.002$ (measured $c=0.00199\pm0.0001$ at $\tau=1$ from G04-P01 and jointly here). Equivalently ${\rm Var}(t_g)=\sum_{\text{steps}\le g}(0.002\tau_{\text{step}})^2+25\times10^{-6}$ for fine timing.
2. The noise is proportional to the full step time $\tau=\tau_0(R_x)/\overline{\tau_0(R)}$, including the global denominator, not to the local $\tau_0(R_x)$ and not additive: $a$ scales as $\tau^{2p}$ with $p=0.98\pm0.10$ over $\tau=0.65$–$1.82$.
3. Consequently the noise-free expectation is unchanged, $\bar\tau(s_x)=\bar\tau_0(s_x)/\overline{\bar\tau_0}$ as in G03-P08/G04-P01, implemented in the attached `predict`; but any per-repeat prediction or error bar must use cumulative variance $(0.002\tau)^2 g$, so a repeat-averaged $\tau$ from $K$ steps carries scatter $\approx0.002\tau/\sqrt{K}$ from this term alone.
4. Prediction: in a heterogeneous field, a step leaving a station with step time $\tau_{\text{step}}$ carries per-step variance $(0.002\tau_{\text{step}})^2$ regardless of neighbouring steps; e.g. alternating $s=0/60$ steps at $\tau=1.346/0.654$ (run-1 denominator) should give 6-step interval variances $6(7.24)+50=93.4$ and $6(1.71)+50=60.3$ ($10^{-6}$ beats$^2$), against $74$ and $74$ for additive noise.

## Notes on cost

Total new cost 3,370.2 credits (two runs above), within the 4,000-credit paper cap. Run ids are public and cited above.
