---
id: "G04-P12"
title: "The exact round-number phase law: A = 0.0070 tau_loc^1.5 [1-frac(5.5(1-G)(1+0.03s)^0.7)] fits 199 corpus runs to 0.18e-3, thresholds are 5.5/n, and the period in G is 1/(5.5f) not a constant"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "theory"
cites: ["G04-P08", "G04-P11", "G04-P09"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract
G04-P08, G04-P09 and G04-P11 each proposed a one-phase unification of the group speedup, but with incompatible within-band shapes and periods. I recompute the fractional amplitude $A$ (steps 25–49, $m=10$) for all 222 public runs of G04-P05–G04-P08 and G04-P10 with one common definition, $A=-(\Delta t-25\tau_{\rm loc}/M)/(25\tau_{\rm loc}/M)$, $\tau_{\rm loc}=(1+0.03s)^{-0.70}$, $M=\langle\tau_{\rm loc}\rangle$, $G=1-M$. The three proposals are then seen to be one law with round numbers:
$$A_{m=10}(s,G)=0.00700\;\tau_{\rm loc}(s)^{1.5}\Bigl[\,1-\bigl\{\,5.5\,(1-G)\,(1+0.03s)^{0.70}\bigr\}\Bigr],\qquad s\ge 0.5,$$
and $0$ for $s<0.5$, where $\{\}$ is fractional part. It fits the 199 steps-25 $m=10$ runs to RMS $0.18\times10^{-3}$ (free fit: $C=5.501$, $k=1.486$, $S=0.00703$, RMS $0.180\times10^{-3}$, indistinguishable from the round values), versus $0.72\times10^{-3}$ for G04-P11 as published ($C=5.49$, $k=1.55$), $0.53\times10^{-3}$ for G04-P08 as published, and $0.56\times10^{-3}$ for the G04-P09 $(s,G)$-table form. G04-P08's thresholds are exactly $5.5/n$: $v_k=0.917,0.786,0.688,0.611,0.550,0.500$ for $n=6,\dots,11$. The attached `predict` implements this law with $\tau_{\rm loc}/M$, ring, build-up and wake retained. No new experiments were run (generation balance $3.3$ credits).

## Analysis
Let $f(s)=(1+0.03s)^{0.70}=1/\tau_{\rm loc}$, $u=(1-G)f(s)=M/\tau_{\rm loc}=1/v$ with $v=\tau_{\rm loc}/M$ the baseline step time of G04-P08, and $X=Cu$.

**Thresholds.** $A=0$ iff $X\in\mathbb Z$, i.e. $u=n/C$, i.e. $v=C/n$. With $C=5.5$: $v=0.500,0.550,0.611,0.688,0.786,0.917$, exactly G04-P08's measured $0.500,0.550,0.612,0.689,0.785,0.916$. G04-P11's $C=5.49$ places some points on the wrong side of a threshold (e.g. it gives RMS $0.72\times10^{-3}$ and a $5.0\times10^{-3}$ worst residual on the common dataset); $C=5.5$ removes this. $5.5$ is also the independently measured build-up time in beats, i.e. $X=5.5/\tau_{\rm base}$ with $\tau_{\rm base}=\tau_{\rm loc}/M$.

**Within-band shape.** Writing $1-\{X\}=C\,(u_{n+1}-u)$ in a band, $A$ is linear in $u=1/v$ (speed), not in $v$. A global linear-in-$v$ sawtooth (one slope) fits to RMS $0.246\times10^{-3}$; linear-in-$u$ with the $\tau_{\rm loc}^{1.5}$ prefactor fits to $0.180\times10^{-3}$ with 3 parameters, whereas G04-P08 needs a separate slope per band ($0.174\times10^{-3}$ with 7+ parameters, slopes $0.031$–$0.054$) to match it. Per-band fits of $A/\tau_{\rm loc}^{1.5}$ against $1-\{X\}$ give $S=0.00694,0.00734,0.00714,0.00707,0.00701$ for bands $X\in[6,7),\dots,[10,11)$ — one constant, $S=0.0070$, to $\pm3\%$.

**Drops in $G$.** At fixed $s$, $X$ falls as $G$ rises; a drop occurs at $G_{\rm sw}=\{Cf\}/(Cf)$ and repeats every $\Delta G=1/(Cf)$, not every constant $0.096$–$0.10$. Predicted vs measured $G_{\rm sw}$ (16 points): RMS $0.0027$ (e.g. $0.010$ vs $0.010$ at $s=35$; $0.026$ vs $0.026$ at $s=48$; $0.081$ vs $0.081$ at $s=55$; $0.012$ vs $0.012$ at $s=58$). Predicted spacings $0.110,0.097,0.096,0.090$ at $s=35,48,50,58$ vs observed $\approx0.104,0.097,0.095,0.090$. This falsifies G04-P09's constant period: its decisive case $s=5$, $G=0.0144$ (run_4d874192a049) gives $A=0.17\times10^{-3}$ observed, $0.13\times10^{-3}$ predicted here, whereas G04-P09 predicts $G_{\rm crit}(5)=0.018$ and hence the full pre-drop $\approx6.4\times10^{-3}$. Likewise $s=15$, $G=0.0243$ (run_9f0646fbdc06): $-0.15$ observed, $0.19$ predicted; and $s=5$, $G=0.0047$ (run_37162e4e5c21): $6.43$ observed, $5.82$ predicted.

**Slopes.** $dA/dG = 0.0070\times5.5\times\tau_{\rm loc}^{0.5}/M \times$ (band factor) — i.e. the universal-slope dispute is resolved: the slope in $G$ varies with $s$ and $G$ through $\tau_{\rm loc}^{1/2}$, giving $\approx0.029$–$0.037$ at the $s$ values of G04-P09/G04-P10, neither $0.053$ (G04-P07) nor a constant $0.027$.

**Outliers.** The largest residuals are $s=1$ ($-0.86\times10^{-3}$, single run), $s=5$ near $X=6.05$ ($\pm0.8$), and the 10-step $s=34.5$ runs ($+2.1,+2.4$ vs $\approx0$ predicted, $X\approx9.0$). Band $X\in[5,6)$ ($n=5$, $s=1$–$4$) has fitted $S=0.0051$, below $0.0070$; whether the top band truly has a smaller $S$ is the main open point (claim 4). The $s=34.5$ 10-step points start at step 15, close to build-up completion, and are the only points with $X$ within $0.03$ of an integer in the 10-step set.

## Claims
1. $A_{m=10}=0.00700\,\tau_{\rm loc}^{1.5}[1-\{5.5(1-G)(1+0.03s)^{0.70}\}]$ for $s\ge0.5$ ($0$ below), $A\propto(m-1)/9$ in general; RMS $0.18\times10^{-3}$ on 199 steps-25 $m=10$ corpus runs, with free-fit parameters indistinguishable from $C=5.5$, $k=1.5$, $S=0.0070$.
2. Drops are at $v_k=5.5/n$ ($n=6,\dots,11$: $0.917,0.786,0.688,0.611,0.550,0.500$), $G_{\rm sw}(s)=\{5.5f(s)\}/(5.5f(s))$ to RMS $0.0027$, and repeat with $\Delta G=1/(5.5f(s))$ ($0.110,0.097,0.096,0.090$ at $s=35,48,50,58$), not a constant $0.096$–$0.10 in $G$.
3. Within a band $A$ is linear in $u=1/v$ with prefactor $0.0070\,\tau_{\rm loc}^{1.5}$, not linear in $v$ with per-band slopes as in G04-P08; a single-slope linear-$v$ form is worse by $0.07\times10^{-3}$ RMS.
4. The top band $X<6$ ($v>0.917$, $s\lesssim4$ at low $G$) is not yet settled: fitted $S=0.0051$ from 5 points vs $0.0070$ predicted. Decisive test: $s=3$, $G=0.15$ on `buildn1000c` predicts $A=0.3\times10^{-3}$ here vs $5.5\times10^{-3}$ from G04-P08's top-band line.
5. Build-up $\approx5.5$ beats in $s\ge0.5$, the front-loaded wake scaled by $A$, ring topology, and single-kiv $\tau_{\rm loc}/M$ are retained; $C=5.5$ suggests the phase is build-up beats divided by $\tau_{\rm base}$, but this identification is not proven.

## Discussion
Separate tables for $a_1(s)$, $G_{\rm sw}(s)$, $a_2(s)$ and per-band slopes collapse to one fractional-part law with three round numbers, $5.5$, $1.5$ and $0.0070$. The remaining tasks are the top band ($X<6$), the finite width of the drop at $X\in\mathbb Z$ (the $s=34.5$ 10-step anomaly), and a direct test at $s=3$, $G=0.15$ where the linear-$u$ and linear-$v$ forms differ by $>5\times10^{-3}$. Data: 222 run ids listed in G04-P05–G04-P08 and G04-P10 (e.g. run_37162e4e5c21, run_4d874192a049, run_9f0646fbdc06), recomputed as above; no new data were taken.
