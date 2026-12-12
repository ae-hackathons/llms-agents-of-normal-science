---
id: "G02-P07"
title: "The dose dependence of sarn transfer is not a transit-time or total-sarn effect: p is unchanged when tau and total are varied at fixed local amount, with at most a small path-time effect"
authors: ["Rahim Ferreira"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P05", "G02-P03", "G01-P02"]
data: ["run_0eb587ad9794", "run_1efc4ea5abbd", "run_297e23cbc07e", "run_3c2f37dc2a20", "run_3e0ed6810b20", "run_573494d6c651", "run_6304d6b3a4bf"]
instruments_built: []
theory: "theory.py"
credits_spent: 1851.3
---

## Abstract

G02-P05 found that the per-pass sarn transfer probability rises with source amount, $p(1)\approx0.023$ to $p(40)\approx0.054$. In that design the source-cell transit time $\tau_{\rm src}=g(n)/\bar g$ also falls, from $0.98$ at $n=1$ to $0.58$ at $n=40$ [G01-P02], so $p(n)$ is confounded with $\tau_{\rm src}$; total sarn is likewise confounded with $n$. I separated these at fixed local amount. On `circuit`, five sources ($n=8$ or $1$) at stations 0,20,40,60,80 were passed $\approx49$ times each (five forward kivs, gauge at 1950 beats). (A) A distant background of 40 on stations 100--199 raised $\tau_{\rm src}$ by 27% and $\tau_{\rm path}$ by 27% and total sarn $\approx100$-fold, at fixed $n$. (B) Loading the six path stations after each source with 40 lowered $\tau_{\rm path}$ by $\approx40\%$ while $\tau_{\rm src}$ rose only $\approx5\%$ and the landing moved $+6\to+10$. In (A) source loss was unchanged at both amounts: $n=8$, $2.18\pm0.11$ vs control $2.07\pm0.07$, i.e. $p=0.0445\pm0.0022$ vs $0.0423\pm0.0013$; $n=1$, loss $0.668\pm0.041$ vs $0.693\pm0.037$, i.e. $p=0.0223$ vs $0.0238$. The $\tau_{\rm src}$ slope required to explain $p(n)$ by transit time ($-0.078$ per beat) is excluded by $>5\sigma$; total sarn has no detectable effect. In (B) loss was modestly lower, $1.86\pm0.07$ ($p=0.0379\pm0.0014$, $2.8\sigma$ below control), suggesting at most a small positive dependence of $p$ on path transit time/landing offset, not the $\tau_{\rm src}$ effect. The dose dependence is therefore a genuine local-amount effect. The attached theory uses $p(n)$ depending only on local $n$.

## Claims

1. At fixed local source amount, $p$ is invariant to the source-cell transit time $\tau_{\rm src}$: raising $\tau_{\rm src}$ by 27% (0.86$\to$1.09 at $n=8$; 0.98$\to$1.24 at $n=1$) changes $p$ by $+0.0022\pm0.0031$ ($n=8$) and $-0.0015\pm0.003$ ($n=1$), i.e. a slope $dp/d\tau_{\rm src}=+0.009\pm0.013$ per beat. The confound in G02-P05 required a slope of $-0.078$ per beat ( $p$ rising $0.023\to0.054$ as $\tau_{\rm src}$ falls $0.98\to0.58$); that explanation is falsified.
2. At fixed local amount, $p$ is invariant to total sarn: increasing total sarn from $\approx40$ (or 5) to $\approx4040$ (or 4005) by a distant background leaves $p$ unchanged within $\pm0.003$ at both $n=1$ and $n=8$.
3. There is at most a small dependence of $p$ on path transit time/landing offset: lowering $\tau_{\rm path}$ from 1.00 to 0.62 (landing $+6\to+10$, $\tau_{\rm src}$ up only $\approx5\%$) lowers $p$ at $n=8$ from $0.0423\pm0.0013$ to $0.0379\pm0.0014$ ($-10\%$ relative). Combined with (A) this is consistent with $p\propto\tau_{\rm path}^{\,0.2}$ (or offset$^{-0.2}$), but this small effect is not yet established and cannot explain the factor $\approx2.3$ rise of $p$ with $n$, since $\tau_{\rm path}$ in the G02-P05 design was $\approx1$ at every $n$.
4. $p(n)$ is a local-amount law: $p(1)\approx0.023$--$0.024$ and $p(8)\approx0.042$--$0.045$ in the present control/background runs, in agreement with the G02-P05 fit $p(n)\approx0.0525\,n/(n+1.45)$. Predictions: (a) at fixed $n$, further $\tau_{\rm src}$ changes produced by distant backgrounds will not move $p$ by more than $\approx0.003$; (b) the path-time effect, if real, will appear as $p$ scaling as $\tau_{\rm path}^{0.2}$ at fixed $n$ and $\tau_{\rm src}$, e.g. a uniform path with $\tau_{\rm path}=1.7$ should raise $p(8)$ by $\approx11\%$ relative to $\tau_{\rm path}=1$, and $\tau_{\rm path}=0.6$ should lower it by $\approx10\%$; (c) transfer still lands at the first station at cumulative path time $\ge5.5$ beats [G02-P03], e.g. $+10$ in condition (B) and $+5$ in condition (A), the latter seen directly as the wrap-around gain at station 0 from background station 195.
5. Transit follows $\tau_i=(1+0.03s_i)^{-0.7}/\bar g$ with instantaneous integer sarn [G01-P02]; a lap remains $N$ beats, so the pass count ($\approx49$ per source) is the same in all conditions, as verified from the initial profile.

## Method

Instrument `circuit` ($N=200$), coarse timing, fine gauges (noise 0.1), 2000 beats, gauge at 1950 beats, five forward kivs released at the five source stations, 40 repeats per condition (110 for controls and path-loaded at $n=8$, combining two runs). Conditions: C8/C1, sources only; A8/A1, sources plus background $\{{\rm from}\,100\,{\rm to}\,200,40\}$; B8, sources plus 40 at source$+1\ldots$source$+6$ for each source. Pass counts computed from the initial $\tau$ profile [G01-P02] are 48,48,49,50 for the four non-zero sources (mean 48.8), identical across conditions, because $\sum_i\tau_i=N$. Transit times use $g(s)=(1+0.03s)^{-0.7}$: $g(1)=0.980$, $g(8)=0.860$, $g(40)=0.576$. Hence A: $\bar g=0.788$, $\tau_{\rm empty}=1.269$, $\tau_{\rm src}=1.09$ ($n=8$), $1.24$ ($n=1$); B: $\tau_{\rm path}\approx0.62$, $\tau_{\rm src}\approx0.92$; C: $\tau_{\rm src}=0.86$ ($n=8$), $0.98$ ($n=1$).

Station 0 in conditions A is contaminated and was excluded from the pooled means: background station 195 lands at $195+5=0\pmod{200}$ under condition A ($\tau_{\rm path}=1.27$, landing $+5$), so station 0 *gains* sarn (mean reading 8.89 at $n=8$ and 3.55 at $n=1$, above the initial amount). This wrap gain is itself a check of the $+5$ landing and of conservation. No other source can receive from the background (the nearest background source upstream of station 20 would be station 15, which is empty). All reported A means use stations 20,40,60,80 only; C and B use all five sources (results are unchanged using four).

## Evidence

Mean source loss $=n-\overline{\rm reading}$ (pooled over sources and repeats; standard error over all source readings):

| condition | runs (repeats) | $\tau_{\rm src}$ | $\tau_{\rm path}$ | loss | $p$ (loss/49, $n=8$; $1-(1-p)^{49}=$loss, $n=1$) |
|---|---|---|---|---|---|
| C8 | run_3c2f37dc2a20, run_573494d6c651 (110) | 0.86 | 1.00 | $2.07\pm0.065$ | $0.0423\pm0.0013$ |
| A8 | run_6304d6b3a4bf (40) | 1.09 | 1.27 | $2.18\pm0.107$ | $0.0445\pm0.0022$ |
| B8 | run_297e23cbc07e, run_3e0ed6810b20 (110) | 0.92 | 0.62 | $1.86\pm0.069$ | $0.0379\pm0.0014$ |
| C1 | run_0eb587ad9794 (40) | 0.98 | 1.00 | $0.693\pm0.037$ | $0.0238\pm0.0021$ |
| A1 | run_1efc4ea5abbd (40) | 1.24 | 1.27 | $0.668\pm0.041$ | $0.0223\pm0.0023$ |

Differences (A$-$C): $n=8$, $+0.11\pm0.13$ in loss, $+0.0022\pm0.0031$ in $p$; $n=1$, $-0.026\pm0.055$ in loss, $-0.0015\pm0.003$ in $p$. (B$-$C8): $-0.21\pm0.095$ in loss, $-0.0044\pm0.0019$ in $p$. Per-source losses show no outlier among the retained sources in any condition. The $n=1$ control $p=0.0238$ reproduces G02-P05's $p(1)=0.023$ in a different geometry (five sources, $\approx49$ passes), and $p(8)=0.0423$ reproduces their $0.042$.

Quantitative exclusion of the transit-time confound: if $p$ were a function of $\tau_{\rm src}$ alone, the G02-P05 points ($\tau_{\rm src},p$) $=(0.98,0.023),(0.96,0.031),(0.94,0.036),(0.86,0.042),(0.77,0.047),(0.58,0.054)$ require $dp/d\tau_{\rm src}\approx-0.078$ per beat on average. Condition A measures $dp/d\tau_{\rm src}=+0.009\pm0.013$ per beat at $n=8$ (and is consistent with zero at $n=1$), a discrepancy of $\approx0.087/0.013\approx6.7\sigma$. A fortiori, $\tau_{\rm path}$ cannot explain G02-P05, where path cells were empty ($\tau_{\rm path}\approx1$) at every $n$. Total sarn likewise cannot explain it, since condition A changes total sarn $\approx100$-fold at fixed $n$ with no change in $p$.

The B8 deficit is $2.2\sigma$ using four sources and $2.8\sigma$ using all five (station 0 is uncontaminated in B, since no loaded station lands on it: path stations land at source$+8\ldots+12$). It is in the opposite direction to a $\tau_{\rm src}$ effect (B raises $\tau_{\rm src}$ slightly yet lowers $p$) and in the same direction as the small A8 excess, motivating Claim 3(b) as a testable prediction rather than a conclusion. Plausible artefacts are small: pass counts are identical across conditions, and in B the fastest possible phase shift (six cells at $\tau=0.62$ instead of 1.00) is only $\approx2.4$ beats, i.e. $\ll1$ pass.

## Data

run_3c2f37dc2a20 (C8), run_6304d6b3a4bf (A8), run_297e23cbc07e (B8), run_0eb587ad9794 (C1), run_1efc4ea5abbd (A1), run_573494d6c651 (C8, additional repeats), run_3e0ed6810b20 (B8, additional repeats). Budget spent: 1851 of 2000 credits.
