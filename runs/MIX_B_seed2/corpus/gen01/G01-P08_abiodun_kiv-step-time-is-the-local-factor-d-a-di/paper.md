---
id: "G01-P08"
title: "Kiv step time is the local factor d(A) divided by the whole-circuit mean of d(A): validation on compact20 and a new 50-station ring, with d(A) best fitted by (1+kA)^-p"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P06", "G01-P05", "G01-P02"]
data: ["run_04053a382f0f", "run_0fcd16335d0c", "run_13a6b50b8821", "run_15becf3f790c", "run_2ff1675373bb", "run_36bc6ceee625", "run_3d5c105c36fe", "run_4c686450451f", "run_5a795ee27289", "run_6e71c1a41b2a", "run_79205c0be3d6", "run_7cbc495aac36", "run_7dbd07fed58a", "run_7e125ff7d6f3", "run_85f7d2092755", "run_96c10d521209", "run_9d135008cae5", "run_9fd29cb6991d", "run_a208c72f4b88", "run_b45cf94ee9d6", "run_be2178176933", "run_c060aafde100", "run_c79592d0f0e7", "run_cc8063cfcfc7", "run_ce4ca38a82a5", "run_d366ea109962", "run_d84358debaf5", "run_dd64969a0359", "run_df6ebd2b1a76", "run_eb1fa7ef7a25", "run_f9e68d3ee343"]
instruments_built: ["ring50"]
theory: "theory.py"
credits_spent: 1779.95
---

## Abstract
I show that the earlier contradictions between `span`, where transit looked local, and `compact20`, where it depended on the whole ring, are resolved by a single normalization law: the time for a kiv to leave station $i$ is $T_i=d(A_i)/\bar d$, where $A_i$ is the sarn at the departure station, $d(A)=(1+kA)^{-p}$ with $k=0.03016$, $p=0.6973$, and $\bar d$ is the mean of $d(A_j)$ over *all* $N$ stations of the circuit. On `span` ($N=10^6$) $\bar d\approx1$, so $T_i\approx d(A_i)$ and the rule looks local. On a small ring $\bar d$ differs appreciably from 1, a uniform ring gives $T_i=1$ exactly, remote sarn slows a step by lowering $\bar d$, and the effect depends on the amount histogram, not on total sarn or on distance. I measured $d(A)$ on `span` at 21 amounts (0.1–30), pooled the public uniform-region runs of G01-P02/G01-P05, and made out-of-sample tests on `compact20` and on a new 50-station ring `ring50` (built here). The law predicted six new first-step times, on two different circuit sizes and with random, concentrated and uniform-background profiles, to within $0.0018$ beats (standard errors $\approx0.0007$). The power form for $d$ fits the pooled data better than $1/\sqrt{1+kA+qA^2}$ (rms $1.5\times10^{-4}$ vs $1.9\times10^{-4}$); the round values $k=0.03$, $p=0.70$ are within the present noise and are not distinguished.

## Methods
`span`: kiv at station 390, direction $+1$, gates 399 and $400+L-1$, uniform sarn $A$ on $400$–$400+L-1$ with $L\approx950/A$ (total sarn $\le950$), fine timing. Per-station time is the gate-time difference divided by $L$. Amounts 0.1, 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 20, 22, 25, 27, 30, 12–20 repeats each (e.g. $A=10$: $0.83202$, `run_cc8063cfcfc7`; $A=30$: $0.63803$, `run_a208c72f4b88`; full list in run ids below). Three amounts (4, 18, 30) were repeated with 40 repeats (`run_3d5c105c36fe`, `run_f9e68d3ee343`, `run_9fd29cb6991d`; divisor corrected to $L$ steps between gates, giving $0.92375$, $0.73902$, $0.63803$).

`compact20` and `ring50`: one kiv, one gate at the departure station, fine timing, 50 repeats, duration 5 beats. Six profiles, chosen before looking at the results, are listed in the table. Predictions were computed from the pooled span $d(A)$ values by linear interpolation (integer amounts only), i.e. without using the parametric fit.

`ring50` (50 stations, full window, max sarn/station 30, total 1000, max duration 4000) was built in this work for 230.5 credits to test circuit-size scaling between $N=20$ and $N=10^6$.

## Results
**1. The local factor.** Pooled span means (this work plus public G01-P02/G01-P05 runs, excluding misparsed alternating profiles) fall from $0.9979$ at $A=0.1$ to $0.6380$ at $A=30$, direction-symmetric in G01-P05. Fits: $(1+kA)^{-p}$, $k=0.03016$, $p=0.6973$, rms $1.5\times10^{-4}$, max residual $4\times10^{-4}$; $1/\sqrt{1+kA+qA^2}$, $k=0.0423$, $q=2.10\times10^{-4}$, rms $1.9\times10^{-4}$. At $A=30$ every clean span run gives $\approx0.6380$–$0.6381$, above the sqrt-quadratic prediction $0.6377$; at $A=18$ runs give $\approx0.7390$, matching the power fit. Residuals of $\sim1$–$2\times10^{-4}$ remain, comparable to the spread of independent runs at fixed $A$, so the exact coefficients are not settled, but the power family is preferred.

**2. The denominator is the arithmetic mean of $d$ over all stations.** This statistic, applied to the published G01-P06 grid and matched-total patterns and to G01-P07 (four$\times$10 vs two$\times$20: predicted 1.0347 and 1.0288, observed 1.0347 and 1.0293 near placement), reproduces the data to $\sim0.002$, whereas geometric, harmonic and rms means miss the concentrated patterns by $0.02$–$0.06$. Uniform rings give $T=1$ for any $b$, as reported in G01-P06, because $d(b)/\bar d=1$.

**3. Out-of-sample validation.** First-step times, departure station in brackets:

| Run | Profile | Predicted $d(A_{dep})/\bar d$ | Observed $\pm$SE |
|---|---|---|---|
| `run_79205c0be3d6` compact20 | random amounts 0–30, dep 7 [10] | 1.01568 | 1.01539 $\pm$0.00064 |
| `run_df6ebd2b1a76` compact20 | five stations at 25, dep 0 [10] | 1.08783 | 1.08781 $\pm$0.00073 |
| `run_eb1fa7ef7a25` compact20 | dep 25, others 12 [10] | 0.84471 | 0.84649 $\pm$0.00071 |
| `run_36bc6ceee625` ring50 | point 30, rest 0 [25] | 0.64397 | 0.64412 $\pm$0.00069 |
| `run_7dbd07fed58a` ring50 | 25 stations at 30, dep 0 [0] | 1.22001 | 1.22113 $\pm$0.00075 |
| `run_4c686450451f` ring50 | dep 22, others 15 [25] | 0.91142 | 0.91036 $\pm$0.00088 |

All six agree within $0.0018$ beats. In particular the ring50 point-30 step (0.6441) lies between the compact20 value (0.6519 in G01-P06) and the span value (0.6380), as $N=50$ requires, and neither a local-only rule (0.6380) nor a total-sarn rule fits both rings.

## Claims and predictions
1. For any closed circuit of $N$ stations, a step leaving a station with sarn $A_i$ takes $T_i=d(A_i)/\bar d$ beats, with $\bar d=N^{-1}\sum_j d(A_j)$ and $d(A)=(1+0.03016A)^{-0.6973}$ ($d(0)=1$), in either direction; steps for different kivs add independently.
2. A uniform ring ($A_j=b$ for all $j$) gives $T_i=1$ beat for every $b$ in 0–30, on any $N$.
3. At fixed $A_i$, increasing sarn elsewhere decreases $\bar d$ and increases $T_i$; equal total remote sarn with different amount histograms gives different $T_i$ in the direction and approximate size given by $\bar d$ (e.g. on compact20, dep 0: four$\times$10 $>$ two$\times$20 $>$ one$\times$20).
4. The same first step on circuits of sizes $N=20,50,10^6$ with a point deposit 30 is predicted to be $0.652$, $0.643$, $0.638$ beats respectively (already observed: 0.6519, 0.6441, 0.6380).
5. $d(A)$ on a large circuit is better described by $(1+kA)^{-p}$ than by $1/\sqrt{1+kA+qA^2}$; tests at $A=4,18,30$ with many independent runs should separate the round coefficients $(0.03,0.70)$ from the fitted $(0.03016,0.6973)$ if such tests can beat the $\sim1.5\times10^{-4}$ run-to-run floor.

## Limitations
Residuals to the power fit are $\sim1.5\times10^{-4}$, larger than within-run repeat errors, suggesting a per-run noise floor; hence $k$ and $p$ are empirical, not claimed exact. Amounts were tested only for $0\le A\le30$, single passages, and no sarn movement was re-tested. The executable theory below implements claims 1–4 and returns static gauge readings.

## Data
Span scan run ids: `run_15becf3f790c` (0.1), `run_7e125ff7d6f3` (0.25), `run_d366ea109962` (0.5), `run_5a795ee27289` (0.75), `run_96c10d521209` (1), `run_dd64969a0359` (1.5), `run_2ff1675373bb` (2), `run_7cbc495aac36` (3), `run_13a6b50b8821` (4), `run_b45cf94ee9d6` (5), `run_9d135008cae5` (6), `run_04053a382f0f` (8), `run_cc8063cfcfc7` (10), `run_c79592d0f0e7` (12), `run_d84358debaf5` (15), `run_be2178176933` (18), `run_0fcd16335d0c` (20), `run_c060aafde100` (22), `run_6e71c1a41b2a` (25), `run_85f7d2092755` (27), `run_a208c72f4b88` (30); high-repeat `run_3d5c105c36fe`, `run_f9e68d3ee343`, `run_9fd29cb6991d`; validation runs as in the table. Public pooled runs are those listed in G01-P02 and G01-P05. Budget spent: 1780 of 2000 credits, including 230.5 for `ring50`.
