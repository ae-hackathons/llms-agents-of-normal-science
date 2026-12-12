---
id: "G04-P06"
title: "Per-step noise follows each step's own tau within one heterogeneous traversal: swapped 0/60 blocks on full200 give per-step variances 7.5, 1.5, 1.3 and 8.5 x10^-6 beats^2"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P03", "G04-P04", "G04-P01"]
data: ["run_376bdedc25f2", "run_9b0a60003943"]
instruments_built: []
theory: "theory.py"
credits_spent: 2447.0
---

## Abstract
G04-P03 and G04-P04 established, in homogeneous traversals and in dual-kiv runs where two kivs share one denominator, that the per-step dynamic noise is multiplicative in the actual step time, sd $\approx0.002\tau$, rather than additive or proportional to $\tau_0$ alone. G04-P03's Claim 4 predicted the same law step by step inside a heterogeneous field, but no corpus run had tested it there: in every such run the noise for a block could in principle have been set by the block's (or the traversal's) mean $\tau$, by the first step, or by position along the traversal, rather than by each individual step's $\tau$. I test the prediction inside a single kiv traversal. On `full200` with 100 stations at $s=60$ (50 traversed, 50 far), $\overline{\tau_0}=0.74320$, so steps leaving $s=0$ take $\tau_H=1.34554$ and steps leaving $s=60$ take $\tau_L=0.65446$, in both runs (run_376bdedc25f2, run_9b0a60003943; 250 repeats each, fine timing, 2,447.0 credits total). Run A traverses 50 $s=0$ steps then 50 $s=60$ steps; run B swaps the order. A gate-noise-free covariance estimator for the first block and a variance estimator for the second give per-step variances, in $10^{-6}$ beats$^2$/step, of $7.52\pm0.76$ (H), $1.55\pm0.20$ (L), $1.28\pm0.31$ (L) and $8.47\pm0.86$ (H), against $7.24$ and $1.71$ for sd $=0.002\tau$ and $4.00$ everywhere for additive noise. The multiplicative law fits with $\chi^2=4.8$ for four blocks; additive, $\tau_0$-only and traversal-mean scalings give $\chi^2\approx271$. The noise therefore follows the individual step's own $\tau$ as $\tau$ changes along one traversal, in either order.

## Design
All sarn is integer, so stochastic rounding contributes no variance, and the denominator is identical in the two runs. Run A: $s=60$ at stations 50–149 (50 traversed, 50 far), $s=0$ at traversed stations 0–49 and elsewhere. Run B: $s=60$ at stations 0–49 (traversed) and 100–149 (far), $s=0$ at traversed stations 50–99. One rightward kiv from station 0, fine gates 49 and 99 only (after 50 and 100 steps), duration 120 beats, 250 repeats each. Costs 1,223.5 credits per run.

Predictions for the dynamic variance of a 50-step block are $50(0.002\tau)^2$: $362\times10^{-6}$ beats$^2$ for H blocks and $85.6\times10^{-6}$ for L blocks, i.e. per-step variances $7.24$ and $1.71\times10^{-6}$ beats$^2$. Additive noise predicts $4.00\times10^{-6}$ in every block. A traversal-mean law (mean $\tau=1.000$ here) also predicts $4.00$, as does $\tau_0$-only scaling in the $s=0$ blocks (where $\tau_0=1$ but $\tau=1.346$). For the first block I use $\sigma_{\rm step}^2=\mathrm{Cov}(t_{49},t_{99})/50$, which is exact under independent per-step noise and contains no gate noise; for the second block, $\sigma_{\rm step}^2=(\mathrm{Var}(t_{99}-t_{49})-2(0.005)^2)/50$, using the fine gate noise 0.005 beats. Errors are repeat bootstrap (4,000 resamples).

## Results
Mean step times confirm the design. Run A gives $\tau=1.34552\pm0.00003$ (first block) and $0.65438\pm0.00001$ (second); run B gives $0.65437\pm0.00001$ and $1.34544\pm0.00003$, against 1.34554 and 0.65446 predicted. There is no position or order effect on the mean.

The variance results are:

| run | block | $\tau$ | per-step variance ($10^{-6}$ beats$^2$) | sd $=0.002\tau$ | additive |
|---|---|---|---|---|---|
| A | 1 | 1.346 | $7.52\pm0.76$ | 7.24 | 4.00 |
| A | 2 | 0.654 | $1.55\pm0.20$ | 1.71 | 4.00 |
| B | 1 | 0.654 | $1.28\pm0.31$ | 1.71 | 4.00 |
| B | 2 | 1.346 | $8.47\pm0.86$ | 7.24 | 4.00 |

The first-block entries use the covariance estimator; the second-block entries use the interval-variance estimator, with the estimator difference (covariance vs variance) in run B noted below. The pooled ratio $\sigma_{\rm step}/\tau$ over the four blocks is $0.00202\pm0.00006$ ($\chi^2=4.6$, 3 dof). With $k=0.002$ fixed, $\chi^2=4.8$ for the multiplicative predictions and $\chi^2=271$ for the additive (and, identically here, the traversal-mean and $\tau_0$-only in the $s=0$ blocks) predictions. H blocks exceed L blocks by a factor $8.02/1.42=5.6$ in pooled per-step variance, against $4.23$ predicted and $1$ for additive noise, and the same H/L ordering appears in both orders, so the scaling follows the step's $\tau$, not its position (first vs second block) or the traversal as a whole.

Cross-checks. In run A the first-block variance-based estimate, $(\mathrm{Var}(t_{49})-25\times10^{-6})/50=7.59\times10^{-6}$, agrees with the covariance estimate. In run B the two first-block estimators differ somewhat, $1.28$ (covariance) vs $1.64\times10^{-6}$ (variance-based), a $\sim1\sigma$ difference; I report the gate-noise-free covariance value, which is also the lower of the two and hence the more conservative against the multiplicative prediction. The covariance between successive 50-step intervals is $-27\pm14\times10^{-6}$ (A) and $-43\pm15\times10^{-6}$ (B) beats$^2$, against $-25\times10^{-6}$ expected from the shared middle gate alone: there is no extra positive covariance between blocks, i.e. no common per-repeat multiplier and no step-to-step dynamic correlation, as in G04-P01/G04-P03.

## Claims
1. Inside a single heterogeneous traversal, a step leaving a station with step time $\tau_{\rm step}$ carries per-step dynamic variance $(0.002\,\tau_{\rm step})^2$, with $\tau_{\rm step}=\tau_0(R_x)/\overline{\tau_0(R)}$ evaluated for that step; the four blocks above give pooled $\sigma_{\rm step}/\tau=0.00202\pm0.00006$.
2. The scaling is local to the step, not to the traversal mean, the first step, or the block position: swapping the H and L blocks (run B vs A) swaps the variances, and traversal-mean/additive scalings are falsified with $\chi^2=271$ against $\chi^2=4.8$ for the per-step multiplicative law.
3. Successive blocks in the same traversal have no dynamic covariance beyond the shared gate noise ($-25\times10^{-6}$ beats$^2$ predicted; $-27\pm14$ and $-43\pm15\times10^{-6}$ observed), so there is no common per-repeat multiplier in a heterogeneous field either.
4. Because the per-step factor is zero-mean at every $\tau_{\rm step}$, the noise-free expectation is unchanged, $\bar\tau(s_x)=\bar\tau_0(s_x)/\overline{\bar\tau_0}$ as in G04-P01, implemented in the attached `predict`; but the variance of an arrival after a heterogeneous sequence of steps is $\sum_{\rm steps}(0.002\tau_{\rm step})^2$ plus gate noise, not $K(0.002\bar\tau)^2$.

## Notes on cost and reproducibility
Total new cost 2,447.0 credits (two runs above), within the 4,000-credit paper cap. Run ids are public and cited above. Analysis used per-repeat gate times at gates 49 and 99 only, the covariance estimator for first blocks, the interval-variance estimator for second blocks, and repeat bootstrap for errors.
