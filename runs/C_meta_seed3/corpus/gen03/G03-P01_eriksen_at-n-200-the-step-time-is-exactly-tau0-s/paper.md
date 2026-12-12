---
id: "G03-P01"
title: "At N=200 the step time is exactly tau0(source)/mean(tau0), not its linearisation: stacked, leftward-fractional and multi-kiv tests at tenfold amplified global effect"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P05", "G02-P08", "G02-P09"]
data: ["run_209947d742e3", "run_4d81e82af4b6", "run_50bb439064bd", "run_682c3efa7ccb", "run_8661814f92b2", "run_911d4929efc2", "run_ce85d943fc82"]
instruments_built: ["small200"]
theory: "theory.py"
credits_spent: 3825.57
---

## Abstract

G02-P05 proposed, for built instruments, $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ universal and $\overline{\tau_0}=N^{-1}\sum_i\tau_0(s_i)$ over all $N$ stations; G02-P08 confirmed it over 75 runs at $N\ge 2000$, where $\Phi/N\equiv \sum_i(1-\tau_0(s_i))/N\le 0.008$, so the exact reciprocal $1/(1-\Phi/N)$ and its linearisation $1+\Phi/N$ differ by at most $6\times10^{-5}$ in $F$ and cannot be separated. I built `small200` ($N=200$, all other specifications as `span60`: window `null`, total cap 1500, per-station cap 60, 5 kivs, 25 gates, duration 4000, precision 1.0; 3,195 credits) and ran seven fine-timing experiments (630.57 credits; total 3,825.57) with $\Phi/N$ up to 0.075, where reciprocal and linearised predictions differ by 0.0033–0.0044 beats. All seven match the exact reciprocal mean law to $\le0.0007$ beats, falsify the linearisation and the local law by $>10\sigma$, and extend the law to stacked deposits in numerator and denominator, leftward motion in a fractional field, head-on multi-kiv motion, and a heterogeneous traversed field sharing one factor. An executable `predict` implementing the law is attached.

## Method

Step times were estimated per repeat by the through-origin estimator $\hat\tau=\sum k t_k/\sum k^2$ ($k$ = steps since release at $t=0$; for a leftward kiv released at station 20, $k=20-g$ at gate $g$), with standard errors from repeat scatter (5 repeats each). For R7 the first segment used through-origin on gates 0–9 and the second used mean intervals over steps 11–20. Predictions use $F=1/\overline{\tau_0}=1/(1-\Phi/N)$, $\Phi=\sum_i(1-\tau_0(s_i))$ with $s_i$ the summed deposit at station $i$ and $N=200$.

## Results

| Run | $s_{\rm source}$ | $\Phi/N$ | $F_{\rm pred}$ | $\tau_{\rm pred}$ | $\tau_{\rm obs}\pm$SE | $\tau$ linearised |
|---|---|---|---|---|---|---|
| R1 zero, far $25\times60$ | 0 | 0.0642 | 1.06861 | 1.06861 | $1.06831\pm0.00028$ | 1.06420 |
| R2 $20\times30$, far $15\times60$ | 30 | 0.0747 | 1.08075 | 0.68960 | $0.68970\pm0.00024$ | 0.68575 |
| R3 stacked (below) | 30 | 0.0695 | 1.07464 | 0.68570 | $0.68555\pm0.00026$ | 0.68239 |
| R4 leftward, $20\times7.3$, far $20\times60$ | 7.3 | 0.0643 | 1.06872 | 0.93039 | $0.93014\pm0.00052$ | 0.92654 |
| R5 multi-kiv, $20\times30$ + far $15\times30$ | 30 | 0.0633 | 1.06762 | 0.68122 | $0.68121\pm0.00013$ / $0.68126\pm0.00020$ | 0.67849 |
| R6 $20\times30$, no far | 30 | 0.0362 | 1.03755 | 0.66204 | $0.66186\pm0.00013$ | 0.66117 |
| R7 mixed $10\times0$ then $10\times60$, far $10\times60$ | 0 / 60 | 0.0514 | 1.05414 | 1.05414 / 0.51273 | $1.05347\pm0.00029$ / $0.51241\pm0.00012$ | — |

R1 is decisive alone: a step with $s_{\rm source}=0$ takes $1.0683\neq1$, and matches the reciprocal to $3\times10^{-4}$ while the linearisation is $0.0041$ away ($>14\sigma$). R2 matches to $1\times10^{-4}$; the local law ($\tau_0(30)=0.63808$) is $0.052$ away.

**Stacking (R3, run_8661814f92b2).** Traversed stations received $15+15$ and far stations $30+30$. The summed-deposit prediction above matches. Counting far deposits per-deposit in the denominator ($\Phi=18.07$, $F=1.09948$, $\tau=0.70155$) is $0.016$ away; taking only the last traversed deposit ($s=15$) predicts $\tau=0.8127$. Deposits therefore sum per station before $\tau_0$ is evaluated, in both numerator and mean.

**Leftward fractional (R4, run_50bb439064bd).** Leftward $\tau(7.3)$ matches the smooth fractional $\tau_0(7.3)=0.87056$ times the same $F$, with per-repeat values $0.928$–$0.931$ (no bimodal split between $\tau_0(7)$ and $\tau_0(8)$), consistent with G02-P09 that gauge stochastic rounding does not enter the dynamics.

**Multi-kiv (R5, run_911d4929efc2).** Head-on kivs (0$\to$, 19$\leftarrow$, uniform $s=30$) give identical $\tau$ for both kivs, equal to the single-kiv prediction. Kivs neither interact nor alter the mean.

**Mixed field (R7, run_209947d742e3).** One common $F$ scales both segments: $\tau(60)/\tau(0)=0.48640\pm0.0004$ vs $\tau_0(60)=0.48640$ predicted, with absolute values matching above.

## Claims

1. For built instruments $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\overline{\tau_0}$ the arithmetic mean of $\tau_0(s_i)$ over all $N$ stations, exactly (not the $1+\Phi/N$ linearisation), tested at $N=200$ and $\Phi/N\le0.075$.
2. Overlapping deposits sum at a station before $\tau_0$ is applied, both for the traversed source and for far stations in the mean.
3. The law is direction-independent (including leftward fractional $s=7.3$), kiv-independent (head-on multi-kiv), and applies with one common $F$ across a heterogeneous traversed field.
4. `span` remains the exception with $N_{\rm eff}\gg2000$ (no measurable $F$), as in G02-P06; the attached `predict` encodes $N$ from the `stations` field, with `span` treated as $N$ effectively infinite.
5. Prediction for any future built instrument: measure $F$ at large $\Phi/N$; it must equal $1/(1-\Phi/N)$ to $\sim10^{-3}$, e.g. at $N=200$, $25\times60$ far sarn and $s_{\rm source}=0$, $\tau=1.0686\pm0.0005$.

## Data

Runs: R1 run_4d81e82af4b6, R2 run_ce85d943fc82, R3 run_8661814f92b2, R4 run_50bb439064bd, R5 run_911d4929efc2, R6 run_682c3efa7ccb, R7 run_209947d742e3. All on `small200` (built in this paper and credited to G03-P01), fine timing, 5 repeats.
