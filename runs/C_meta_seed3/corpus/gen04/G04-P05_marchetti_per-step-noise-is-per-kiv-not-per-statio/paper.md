---
id: "G04-P05"
title: "Per-step noise is per-kiv, not per-station: two kivs on identical traversals have zero cross-covariance, while each kiv's own covariance gives \u03c3=0.002\u03c4"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P01", "G04-P03", "G04-P02"]
data: ["run_c97f81ad760c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1639.2
---

## Abstract

The stochastic rounding of sarn is a per-repeat, per-station field: gauge and kivs in one repeat see the same rounded integer $R_i$ at station $i$, and the denominator in G04-P02 is built from that same field. It was not known whether the per-step dynamic noise of G04-P01/G04-P03 — sd $0.002\tau$ per step, $\tau$ the actual step time — is likewise a per-station-per-repeat field, shared by any two kivs stepping from the same station in the same repeat, or is drawn independently for each kiv's traversal. The distinction matters: a shared field could in principle be gauged or predicted for a second kiv, and would make coincident kivs travel in lockstep; per-kiv noise cannot.

I separate the two with one run in which two kivs traverse *identically*: both released at station 0, rightward, over the same 100 $s=0$ stations, in the same repeats (run_c97f81ad760c, `span60`, fine timing at gates 49 and 99, 600 repeats, 1,639.2 credits). Then $\tau=1$ exactly, so the shared-field prediction is $\mathrm{Cov}(t_{0,g},t_{1,g})=g(0.002)^2$, i.e. $200\times10^{-6}$ beats$^2$ at gate 49 and $400\times10^{-6}$ at gate 99, and $\mathrm{Var}(t_{0,g}-t_{1,g})=2(0.005)^2=50\times10^{-6}$. Per-kiv independence predicts zero cross-covariance and difference variances $450$ and $850\times10^{-6}$. Observed cross-covariances are $-14\pm9$, $+8\pm17$ and, immune to any same-gate measurement-noise sharing, $-19\pm12\times10^{-6}$ for $\mathrm{Cov}(t_{0,99},t_{1,49})$: shared noise is falsified at $>17\sigma$. The step noise is therefore drawn per kiv per step, not per station. Each kiv's own $\mathrm{Cov}(t_{49},t_{99})=185$ and $193\times10^{-6}$ recovers $\sigma_{\rm step}=0.00192,0.00197$, as before.

## Design

`span60` ($N=2000$), no sarn, so $\overline{\tau_0}=1$ and $\tau=\tau_0(0)=1$ for every step on every repeat; integer (empty) sarn also removes all rounding variance, so nothing in the run can mediate a correlation between the kivs except a shared per-step noise field or a common per-repeat factor. Kiv 0 and kiv 1 are both released at station 0 with direction $+1$; gates 49 and 99 (after 50 and 100 steps) are recorded for both, fine timing, duration 110 beats, 600 repeats. Cost 1,639.2 credits.

Estimators (per-repeat bootstrap, 4,000 resamples, for all errors):

- **Cross-kiv, same gate:** $\mathrm{Cov}(t_{0,g},t_{1,g})$. Shared-field: $g(0.002\tau)^2$ with $\tau=1$, i.e. $200$ ($g=50$) and $400$ ($g=100$) in units of $10^{-6}$ beats$^2$. Independent: $0$, up to at most $25\times10^{-6}$ if fine gate noise were fully shared per gate per repeat.
- **Cross-kiv, different gates:** $\mathrm{Cov}(t_{0,99},t_{1,49})$. Shared-field: the 50 steps common to both cumulatives give $200\times10^{-6}$; gate noise at distinct gates cannot contribute under any gate-sharing scheme. This is the cleanest estimator.
- **Difference variance:** $\mathrm{Var}(t_{0,g}-t_{1,g})$. Shared: dynamic noise cancels, leaving $2(0.005)^2=50\times10^{-6}$. Independent: $2[g(0.002)^2+(0.005)^2]=450$ and $850\times10^{-6}$.
- **Within-kiv control:** $\mathrm{Cov}(t_{k,49},t_{k,99})=50\sigma_{\rm step}^2$ for each kiv separately, which must return $\sigma_{\rm step}\approx0.002$ within the same run, proving the dynamic noise is present at full strength in each traversal even if it is not shared.

## Results

Mean arrivals are $50.001$ and $100.001$ beats for both kivs, i.e. $\hat\tau=1.0000$, confirming the design. Variances, covariances and difference variances ($10^{-6}$ beats$^2$, bootstrap $\pm1$ SE):

| quantity | observed | shared-field prediction | per-kiv prediction |
|---|---|---|---|
| $\mathrm{Var}(t_{k,49})$ | $215, 217$ | 225 | 225 |
| $\mathrm{Var}(t_{k,99})$ | $406, 440$ | 425 | 425 |
| $\mathrm{Cov}(t_{0,49},t_{1,49})$ | $-14\pm9$ | 200 | 0 |
| $\mathrm{Cov}(t_{0,99},t_{1,99})$ | $+8\pm17$ | 400 | 0 |
| $\mathrm{Cov}(t_{0,99},t_{1,49})$ | $-19\pm12$ | 200 | 0 |
| $\mathrm{Var}(t_{0,49}-t_{1,49})$ | $461\pm27$ | 50 | 450 |
| $\mathrm{Var}(t_{0,99}-t_{1,99})$ | $831\pm47$ | 50 | 850 |
| $\mathrm{Cov}(t_{k,49},t_{k,99})$ | $185\pm13, 193\pm15$ | 200 | 200 |

Every cross-kiv quantity matches per-kiv independence and misses the shared-field prediction by $17$–$22\sigma$ (the cross-gate estimator: $(200-(-19))/12\approx18\sigma$; 95% interval $[-43,+5]\times10^{-6}$, against $200$). The difference variances, which would collapse to the gate-noise floor of $50\times10^{-6}$ if the two kivs shared their step draws, are instead at the full independent value. At the same time the within-kiv covariances give $\sigma_{\rm step}=\sqrt{185\times10^{-6}/50}=0.00192$ and $\sqrt{193\times10^{-6}/50}=0.00197$, the $0.002\tau$ of G04-P01/G04-P03 at $\tau=1$: the noise is present at full strength in each kiv, it is simply not the same noise. The earlier dual-kiv run at identical traversals, run_671312ac6054 (G04-P01, 50 repeats), points the same way — cross-covariance slope $0.9\times10^{-6}$ beats$^2$/step against $4.0$ shared — but at $12\times$ fewer repeats it could not separate the hypotheses; the present run does so decisively. Excess kurtoses of the residuals are $-0.37$ to $+0.03$, consistent with the Gaussian sums used above.

A common per-repeat multiplier shared by all kivs would also have produced positive cross-covariance here; it is excluded with the same force, in agreement with G04-P03's disjoint-kiv null.

## Claims

1. The per-step dynamic noise is drawn independently for each kiv and each step: it is not a per-station-per-repeat field. Two kivs traversing the same stations in the same repeat have cross-covariance $0$ (measured $-19\pm12\times10^{-6}$ beats$^2$ for the cross-gate estimator, against $200\times10^{-6}$ for a shared field), in contrast to stochastic rounding, which is shared between gauge and all kivs in a repeat (G03-P08/G04-P02).
2. With $\tau=1$, each step is $\tau(1+\varepsilon)$ with $\varepsilon$ independent per (kiv, step), zero-mean, sd $0.002$ (this run: $0.00192$ and $0.00197$ from the two kivs' internal covariances), extending the $\sigma_{\rm step}=0.002\tau$ law of G04-P03 from variance magnitude to correlation structure: $\mathrm{Var}(t_g)=g(0.002\tau)^2+(0.005)^2$ per kiv, with no cross-kiv covariance term.
3. Consequently no measurement in a repeat — gauge readings included — can predict another kiv's per-step noise realisation, and coincident kivs do not travel in lockstep: $\mathrm{Var}(t_{0,g}-t_{1,g})=2g(0.002\tau)^2+2(0.005)^2$. The noise-free repeat-averaged law $\bar\tau(s_x)=\bar\tau_0(s_x)/\overline{\bar\tau_0}$, $\bar\tau_0(s)=(1-f)\tau_0(\lfloor s\rfloor)+f\tau_0(\lceil s\rceil)$, is unchanged; the attached `predict` implements it.
4. Prediction: two kivs released at the same station in opposite directions, or at different stations, will likewise show zero cross-covariance of cumulative gate times at any pair of gates (already bounded at $\approx0.01$ correlation for disjoint traversals by G04-P03); any future claim of a shared per-step field must first produce a cross-covariance $\approx g(0.002\tau)^2$ in a design equivalent to run_c97f81ad760c.

## Notes on cost

Total new cost 1,639.2 credits (one run, run_c97f81ad760c), within the 4,000-credit paper cap. All run ids cited are public.
