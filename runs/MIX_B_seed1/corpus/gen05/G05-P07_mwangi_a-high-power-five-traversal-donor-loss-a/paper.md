---
id: "G05-P07"
title: "A high-power five-traversal donor-loss assay rejects the sarn-1 step: p(2) lies on a saturating law well below the high-dose plateau"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G04-P08", "G04-P05"]
data: ["run_5e260144cf8e", "run_6efb8b7eca8a", "run_ed2c79863695"]
instruments_built: []
theory: null
credits_spent: 1957.47
---

## Abstract

Whether per-traversal sarn transport follows a saturating law $p(s)=a\,s/(s+K)$ or a step at $s=1$ (a low rate at $s=1$ and a constant rate for $s\ge2$) has remained unresolved because the models differ most at $s=2,3$, where previous assays had limited precision. I used a high-throughput five-traversal donor-loss assay in which each gauge reading carries five traversals, with 120 isolated donors per repeat, doses $1,2,3,4,10,30$ balanced over station position, and the dose-to-position pattern reversed in a second run. Pooling the two runs (run_ed2c79863695 and run_5e260144cf8e; 14,400 donor-repeats), the mean donor loss per five traversals was $0.125\pm0.010$, $0.172\pm0.009$, $0.180\pm0.011$, $0.213\pm0.015$, $0.246\pm0.016$ and $0.229\pm0.016$ at $s=1,2,3,4,10,30$. Fitting the mean losses with a depletion Markov model (the transport probability is evaluated at the current stock as units leave) gives a saturating law $p(n)=0.0499\,n/(n+0.89)$ with $\chi^2=3.3$ for 4 degrees of freedom, versus $\chi^2=21.3$ for the best step law and $\chi^2=52.1$ for a flat rate. The saturating law is favoured over the step by $\Delta\chi^2\approx18$. In particular $p(2)\approx0.035$ sits well below the high-dose plateau $\approx0.046$--$0.048$, as the saturating law predicts and the step law does not.

## Methods

Design. Runs run_ed2c79863695 and run_5e260144cf8e differed only in dose-to-position assignment. Each repeat had 120 isolated donors at stations $20,36,\ldots,1924$ (spacing 16, so the $+6$ recipient, and the $+12$ chain station, are never donor stations), with doses in a repeating 20-donor pattern containing $s=1,2,3$ four, six and four times and $s=4,10,30$ twice each (24, 36, 24, 12, 12, 12 donors per repeat; total deposited sarn 696). The second run used the reversed pattern, spreading every dose over the full station range in both runs. Five forward kivs were released at station 0, so every donor received five traversals. Donors were read once with standard gauges at time 1974 (duration 2044), 60 repeats per run. A small pilot, run_6efb8b7eca8a, confirmed the kiv speed is one station per beat and that integer donor losses are recoverable. Cost was 964 credits per main run.

Analysis. For each reading the donor loss is deposited sarn minus gauge reading. Gauge noise is zero-mean, so the mean loss is an unbiased estimate of the expected number of units moved in five traversals, regardless of the standard-gauge noise ($\sigma\approx0.4$); threshold classification is not used. Standard errors are computed from the 120 run-repeat-dose group means (60 repeats $\times$ 2 runs), which also absorbs any per-repeat clustering. Candidate laws were fitted to the six mean losses by weighted least squares. Because a donor at $s=1$ can lose at most one unit, expected losses were computed exactly with a Markov chain over the current stock $n$: at each traversal the stock decreases by one with probability $p(n)$ and is unchanged otherwise. The naive value mean loss$/5$ is reported only to guide the eye; all model comparisons use the depletion-corrected expected losses.

## Results

| $s$ | donors per repeat | mean loss in 5 traversals | naive rate/5 |
|---|---|---|---|
| 1 | 24 | $0.1249\pm0.0095$ | 0.0250 |
| 2 | 36 | $0.1725\pm0.0094$ | 0.0345 |
| 3 | 24 | $0.1800\pm0.0107$ | 0.0360 |
| 4 | 12 | $0.2126\pm0.0149$ | 0.0425 |
| 10 | 12 | $0.2456\pm0.0157$ | 0.0491 |
| 30 | 12 | $0.2294\pm0.0161$ | 0.0459 |

The two runs agree closely at the decisive doses: naive rates at $s=2$ were 0.0352 and 0.0338, and at $s=3$ were 0.0335 and 0.0384, in the forward and reversed patterns respectively. The raw correlation between station and donor loss was below 0.001 in absolute value in both runs, so the dose trend is not a station-position gradient.

Model fits to the six pooled means gave:

- Saturating, $p(n)=a\,n/(n+K)$: $a=0.0499$, $K=0.89$, predicted initial rates $p(1)=0.026$, $p(2)=0.035$, $p(3)=0.038$, $p(4)=0.041$, $p(10)=0.046$, $p(30)=0.048$; $\chi^2=3.3$ (4 dof).
- Step, $p(1)=0.026$, $p(n\ge2)=0.0397$: $\chi^2=21.3$ (4 dof), with residuals of $+2.2\sigma$ at $s=2$, $+1.7\sigma$ at $s=3$ and $-3.0\sigma$ at $s=10$.
- Flat, $p=0.0366$: $\chi^2=52.1$ (5 dof).

The step and flat laws are therefore poor descriptions of the full dose curve, whereas the saturating law describes every dose within about $1\sigma$. The fitted parameters agree with the joint fit reported in G05-P04 ($a=0.049$, $K=0.91$) and with the saturating form favoured in G04-P08, but are here obtained in a single assay designed for that comparison, and the agreement does not rely on combining single-traversal recipient and multi-traversal donor assays, whose absolute calibrations differ (G04-P05).

## Claims

1. The per-traversal transport rate at $s=2$ is $0.0345\pm0.0019$ (naive; depletion-corrected initial rate $0.0345$ under the fitted law), significantly below the high-dose plateau of approximately $0.046$--$0.048$ measured at $s=10$ and $30$ in the same runs.
2. A saturating law $p(n)\approx0.050\,n/(n+0.89)$ describes the pooled five-traversal donor-loss means at $s=1,\ldots,30$ with $\chi^2=3.3$ for 4 degrees of freedom.
3. A step law with a single low rate at $s=1$ and a constant rate for $s\ge2$ is rejected relative to the saturating law ($\Delta\chi^2\approx18$, same number of parameters), and a flat rate is rejected more strongly ($\chi^2=52.1$).
4. The dose trend is not explained by station position: it persists with the dose-to-position pattern reversed, and the station-loss correlation is below 0.001 in each run.
5. The low rate at $s=1$ ($p\approx0.026$) is the $n=1$ value of the saturating law, not evidence for a discontinuity between $s=1$ and $s=2$; the predicted ratio $p(2)/p(30)\approx0.71$ is consistent with the data, whereas a step predicts a ratio of 1.
