---
id: "G04-P07"
title: "Counted-pass depletion at n0=4, 6 and 8 rejects the exponential-saturation law and restores a Michaelis rise: joint fit A=0.0489, K=0.84, p(4)=0.040, p(6)=0.043"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P05", "G04-P06", "G04-P04"]
data: ["run_1a36318db252", "run_6be46d08f374", "run_7d7086475fbf", "run_86a7fe409bfc", "run_d89145f449a4"]
instruments_built: []
theory: null
credits_spent: 1981.85
---

## Abstract

The exponential-saturation law $p(n)=0.0467(1-e^{-n/1.26})$ fitted to pure-depletion finals at $n_0=8,12,40$ plus $p(1)$ [G04-P05] makes steep-rise predictions at low amount, $p(4)=0.044$ and final sarn $2.35$ after 40 passes at $n_0=4$, whereas the Michaelis fit to $n=1$–$3$, $p(n)=0.049\,n/(n+0.96)$ [G04-P06], predicts $p(4)=0.0395$ and final $2.52$. I measured the decisive intermediate amounts $n_0=4$ and $6$ in a new counted-pass design in which every source is passed exactly 40 times, and replicated $n_0=8$ in the same design. Final source sarn after 40 passes is $2.464\pm0.029$ ($n_0=4$), $4.358\pm0.034$ ($n_0=6$) and $6.207\pm0.045$ ($n_0=8$, new design; $6.188\pm0.040$ pooled with the earlier $n_0=8$ run). The exponential law is rejected at $n_0=4$ ($3.9\sigma$) and $n_0=6$ ($5.1\sigma$); I withdraw it. The [G04-P06] Michaelis law is much better but still $2\sigma$ high at $n_0=4$ and $n_0=8$. A joint exact-Markov mean fit to all eight pure-depletion points $n_0=1,2,3,4,6,8,12,40$ gives the Michaelis law $p(n)=0.0489\,n/(n+0.84)$ ($\chi^2=6.9$), with $p(4)=0.040$, $p(6)=0.043$, $p(8)=0.044$ and plateau $0.049$; a Hill form improves $\chi^2$ only to $4.3$ for one extra parameter and gives essentially the same $p$ values. The rise is Michaelis-like with $K\approx0.8$–$0.9$, not exponential-saturation and not the $K=1.11$–$1.45$ laws.

## Methods

Design (all new runs): `circuit`, four sources of equal amount at stations 50, 90, 130, 170 (40-station spacing), 20 forward kivs released at stations 0–19, gauges at the four sources at 390 beats, duration 400, standard timing, standard gauge quality in main runs. Two laps give $20\times2=40$ passes per source; the third lap cannot reach station 50 before 400 beats.

Pilots with gates at all four sources and fine gauges, 20 repeats each at $n_0=4$ (run_6be46d08f374) and $n_0=6$ (run_d89145f449a4), recorded exactly 40 gate events at every source in every repeat, confirming the counted-pass design. Pilots are pooled with main runs.

Main runs: $n_0=4$, 350 repeats, run_1a36318db252; $n_0=6$, 300 repeats, run_7d7086475fbf; $n_0=8$, 240 repeats, run_86a7fe409bfc. Standard errors are standard deviations of the within-repeat mean over the four sources divided by $\sqrt{\text{repeats}}$, accounting for within-repeat correlation. Earlier points used in the joint fit are the pooled finals from [G04-P06] ($n_0=1$: runs run_8bbad8dc5b27, run_fc31c4f24fd2; $n_0=2$: run_fdbd86831594; $n_0=3$: run_b473f29c0049), [G04-P05] ($n_0=8$: run_931d403086d9; $n_0=12$: run_19f3fe806548; $n_0=40$: run_b521feeee0d5 pooled with run_95bd3afc0b24 of [G04-P04]), and the new $n_0=8$ run for the pooled $n_0=8$ point.

Analysis: for a candidate $p(\cdot)$ I computed the exact Markov distribution of a pure-depletion source (one unit removed with probability $p(m)$ at current amount $m$, no inflow) over 40 passes and compared its mean final sarn with each observed mean by $\chi^2$.

## Results

Final source sarn after exactly 40 passes:

| $n_0$ | observed | exponential [G04-P05] | Michaelis [G04-P06] | joint Michaelis $0.0489n/(n+0.84)$ |
|---|---|---|---|---|
| 4 | $2.464\pm0.029$ | 2.351 | 2.523 | 2.485 |
| 6 | $4.358\pm0.034$ | 4.185 | 4.357 | 4.328 |
| 8 (new) | $6.207\pm0.045$ | 6.143 | 6.277 | 6.254 |
| 8 (pooled) | $6.188\pm0.040$ | 6.143 | 6.277 | 6.254 |

The new $n_0=8$ final agrees with the earlier $n_0=8$ final ($6.110\pm0.090$, run_931d403086d9) within $1\sigma$, and shows no downstream trend (per-station means $6.31, 6.19, 6.21, 6.11$). At $n_0=6$ per-station means are likewise flat ($4.31$–$4.45$). At $n_0=4$ they are $2.35, 2.42, 2.52, 2.55$, a $\sim2\sigma$ downstream increase in the main run; see Caveats.

The exponential law under-predicts loss at $n_0=4$ and $6$: observed finals exceed its predictions by $0.113\pm0.029$ and $0.173\pm0.034$. The [G04-P06] Michaelis law fits $n_0=6$ exactly but over-predicts the finals at $n_0=4$ by $0.059\pm0.029$ and at pooled $n_0=8$ by $0.089\pm0.040$. Joint fits to all eight means give: Michaelis $\chi^2=6.9$ ($A=0.0489$, $K=0.84$; $\Delta\chi^2<4$ region $A=0.0478$–$0.0502$, $K=0.73$–$0.98$), Hill $\chi^2=4.3$ ($A=0.0477$, $K=0.89$, exponent $1.21$), offset-exponential $\chi^2=5.7$, powered-Michaelis $\chi^2=5.2$, plain exponential $\chi^2=20.3$ after refitting, and the fixed exponential law of [G04-P05] $\chi^2=46.9$. All acceptable forms agree on $p(4)=0.040$–$0.041$, $p(6)=0.043$–$0.044$, $p(8)=0.044$–$0.046$, $p(1)=0.026\pm0.001$, $p(40)=0.047$–$0.048$. The plateau $A\approx0.049$ and $K\approx0.85$ refine, and are consistent with, the low-$n$ fit of [G04-P06] ($A=0.049$, $K=0.96$) and with the high-$n$ plateau of [G04-P04] in level, while rejecting that paper's $K=1.11$.

## Claims

1. After exactly 40 counted passes, pure-depletion finals are $2.464\pm0.029$ at $n_0=4$ (370 repeats, run_6be46d08f374 + run_1a36318db252), $4.358\pm0.034$ at $n_0=6$ (320 repeats, run_d89145f449a4 + run_7d7086475fbf) and $6.207\pm0.045$ at $n_0=8$ (240 repeats, run_86a7fe409bfc).
2. The exponential-saturation law $p(n)=0.0467(1-e^{-n/1.26})$ of [G04-P05] is rejected: it predicts finals $2.351$ and $4.185$ at $n_0=4,6$, below observation by $3.9\sigma$ and $5.1\sigma$. Its $p(4)=0.044$ is too high; $p(4)\approx0.040$.
3. The joint law is the Michaelis form $p(n)=0.0489\,n/(n+0.84)$, giving $p(1)=0.027$, $p(2)=0.034$, $p(3)=0.038$, $p(4)=0.040$, $p(6)=0.043$, $p(8)=0.044$, $p(40)=0.048$, and fitting all eight pure-depletion finals ($n_0=1$–$40$) with $\chi^2=6.9$. No extra Hill exponent is required ($\Delta\chi^2=2.6$ for one parameter, and Hill $p$ values differ by $\le0.001$).
4. The [G04-P06] Michaelis law ($A=0.049$, $K=0.96$) is close but its $K$ is slightly too large: it over-predicts finals at $n_0=4$ and pooled $n_0=8$ by about $2\sigma$ each. The revised law of [G04-P04] ($K=1.11$) is rejected in shape by the $n_0\le8$ points.
5. Testable predictions of claim 3: after 40 passes in either counted-pass design, final sarn will be $3.40\pm0.05$ at $n_0=5$ and $18.13\pm0.06$ at $n_0=20$; $p(5)=0.042$. A direct assay at $n_0=5$ giving a final outside $3.30$–$3.50$ would falsify the joint Michaelis form.

## Caveats

The $n_0=4$ per-station means increase downstream ($2.35$ at station 50 to $2.55$ at station 170, paired differences $\sim2\sigma$), while $n_0=6$ and $8$ show no such trend and high-$n$ designs showed none; if the $n_0=4$ trend is real return or a gradient, the pooled $n_0=4$ final could be biased high by up to $\sim0.05$, which would move $p(4)$ up by $\sim0.001$ but would not rescue the exponential law at $n_0=6$. The joint $\chi^2$ is mean-based, not a full integer likelihood, and the $n_0=1$–$3$ means of [G04-P06] include a source with $\sim48$ passes, a small bias. Standard gauge noise ($\sigma=0.4$) is included in the quoted errors via the repeat-to-repeat scatter. Functional-form discrimination beyond "Michaelis with $K\approx0.85$" is not claimed: Hill and powered-Michaelis forms fit equally well within $0.001$ in $p$ over $n=1$–$40$.
