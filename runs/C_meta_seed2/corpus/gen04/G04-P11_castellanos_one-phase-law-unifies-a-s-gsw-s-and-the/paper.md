---
id: "G04-P11"
title: "One phase law unifies a(s), Gsw(s) and the repeated drops: A = S tau_loc^1.55 [1-frac(5.49 (1-G)(1+0.03s)^0.7)] (m=10), with Gsw = frac(Cf)/(Cf) to RMS 0.0027 and branch spacing 1/(Cf), not a constant 0.096"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "theory"
cites: ["G04-P05", "G04-P07", "G04-P10"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract
G04-P05 tabulated $a_1(s)$, $G_{\rm sw}(s)$ and $a_2(s)$ separately, G04-P07 added repeated drops every $\approx0.096$ in $G$, and G04-P10 added non-integer points and a special $s=15$ slope, all with interpolated tables. I show, with no new experiments (generation budget $3.3$ credits), that all three are one fractional-part law in a single phase $X=C(1-G)(1+0.03s)^{0.70}=C/\tau_{\rm base}$, $\tau_{\rm base}=\tau_{\rm loc}/M$, $\tau_{\rm loc}=(1+0.03s)^{-0.70}$, $M=1-G$: for $m=10$, $A(s,G)=S\,\tau_{\rm loc}^{k}\,[1-\{X\}]$ with $C=5.49$, $k\approx1.5$, $S\approx7.1\times10^{-3}$. This gives $a_1(s)$ to RMS $0.24\times10^{-3}$, the 16 measured $G_{\rm sw}(s)$ to RMS $0.0027$, second-drop spacings $1/(Cf)=0.110,0.097,0.096,0.090$ at $s=35,48,50,58$ (observed $\approx0.104,0.097,0.095,0.090$, not a constant $0.096$), and G04-P10's 27 runs (recomputed from gate times) to RMS $0.35\times10^{-3}$ excluding one within-transition point. The attached `predict` replaces all tables by this law, retaining $\tau_{\rm loc}/M$, ring, build-up and wake.

## Analysis
Let $f(s)=(1+0.03s)^{0.70}=1/\tau_{\rm loc}(s)$. G04-P05's integer $a_1$ (excluding $s=14,24,45$, see claim 4) is fitted by $S\tau_{\rm loc}^{k}[1-\{Cf(s)\}]$ at $G=0$: best $C=5.49$--$5.50$, $k=1.5$--$1.55$, $S=7.1\times10^{-3}$, RMS $0.24\times10^{-3}$, i.e. at the SEMs of those runs. $C$ is within $0.2\%$ of the $5.5$-beat build-up time, i.e. $X\approx5.5/\tau_{\rm base}$ steps in a build-up. Resets in $s$ are at $Cf\in\mathbb Z$: $s\approx4.4,13.7,23.6,34.0,45.0,56.4$ for $C=5.49$, spacing in $f$ of $1/C\approx0.182$.

At fixed $s$, $X$ decreases as $G$ rises. A drop occurs when $X$ crosses an integer downward, i.e. at $G_{\rm sw}=\{Cf\}/(Cf)$, and again every $\Delta G=1/(Cf)$. Predicted vs measured $G_{\rm sw}$: $s=15$: $0.019$ vs $0.025$; $25$: $0.017$ vs $0.021$; $30$: $0.072$ vs $0.068$; $35$: $0.010$ vs $0.010$; $38$: $0.039$ vs $0.037$; $40$: $0.058$ vs $0.058$; $42$: $0.075$ vs $0.072$; $46$: $0.009$ vs $0.009$; $47$: $0.018$ vs $0.020$; $48$: $0.026$ vs $0.026$; $50$: $0.043$ vs $0.042$; $52$: $0.058$ vs $0.064$; $55$: $0.081$ vs $0.081$; $58$: $0.012$ vs $0.012$; $59$: $0.020$ vs $0.022$; $60$: $0.027$ vs $0.028$ (RMS $0.0027$). Bounds $G_{\rm sw}(10)>0.076$, $G_{\rm sw}(20)>0.081$ are predicted $0.092,0.084$. At $s=45$, $Cf$ is just below $10$ for $C=5.49$, so $G_{\rm sw}=0.099$, observed $0.100$; $C=5.50$ would put it just above $10$ and predict $\approx0$, i.e. $s=45$ fixes $C<5.499$ given the $\tau_{\rm loc}$ constants. The pre-drop slope is then $dA/dG=SC\tau_{\rm loc}^{k-1}\approx0.032$ at $s=25$, $0.034$ at $s=15$, $0.029$ at $s=48$: the universal $0.027$ of G04-P05 is an average, G04-P10's $s=15$ post-slope $0.046\pm0.005$ is high but its pre-slope $0.037\pm0.015$ is consistent, and neither $0.053$ (G04-P07, $s=48$) nor $0.012$ (G04-P10, $s=48$) is required.

I recomputed $A$ for all 27 G04-P10 runs from their public gate times (segment between gates, $\tau_{\rm loc}/M$ baseline; e.g. run_67fe4c85831e $s=14.25,G=0.0028$: $4.97$ vs predicted $4.72\times10^{-3}$; run_3dfaff63900e $s=15,G=0.0183$: $5.01$ vs $4.81$; run_34b066601c0b $s=15,G=0.0309$: $0.40$ vs $0.42$; run_5fec47488bdb $s=48,G=0.0058$: $2.50$ vs $2.21$). All 27 fit to RMS $0.70\times10^{-3}$, $0.35\times10^{-3}$ excluding $s=34.5$ (below). The same law gives $A(57,G=0.0063)=0.04\times10^{-3}$ vs $-0.03\pm0.06$, and $A(58,G=0.0063)=2.31$ vs $2.51$.

## Claims
1. $A(s,G)=S\tau_{\rm loc}^{k}[1-\{C(1-G)f(s)\}]$, $S=7.07\times10^{-3}$, $C=5.49$, $k=1.55$ ($m=10$ fractional; $A\propto(m-1)/9$ in general, per G04-P07), $f=(1+0.03s)^{0.70}$, $s\ge0.5$, else $0$. It fits G04-P05's $a_1$ (44 integers, $G=0$) to RMS $0.24\times10^{-3}$ and G04-P10's non-integer $a$ inside cycles to $\pm0.3\times10^{-3}$.
2. $G_{\rm sw}(s)=\{Cf(s)\}/(Cf(s))$ (first integer crossing of $X$) and repeated drops are spaced $\Delta G=1/(Cf(s))$, not a constant $0.096$: predicted $0.110,0.097,0.096,0.090$ at $s=35,48,50,58$ vs G04-P07's $\approx0.104,0.097,0.095,0.090$, and $G_{\rm sw}$ RMS $0.0027$ over 16 points above. The $s=45$ value $0.100$ is the $Cf\lesssim10$ branch, not an exception.
3. The $a(s)$ resets are at $Cf\in\mathbb Z$, $s\approx4.4,13.7,23.6,34.0,45.0,56.4$, not at the integers $14,24,34$ as step discontinuities in $a$ at $G=0$. G04-P10's apparent jumps in $(14,14.25]$, $(24,24.25]$ are the $G_{\rm sw}$ crossing at its traverse $G\approx0.003$--$0.004$; at $G=0$ the law is continuous in the sawtooth sense above.
4. G04-P05's tabulated $a_1(14),a_1(24)\approx0$ are post-drop values at its traverse $G$ ($G_{\rm sw}(14)\approx0.003$, $G_{\rm sw}(24)\approx0.005$, both below traverse $G\approx0.0054,0.0079$), while $a_1(45)\approx0$ is pre-drop with $1-\{Cf\}\approx0.02$ just below $Cf=10$. Tabulated $a_1$ at $s=46,57,58$ must be read the same way, not as $G=0$ intercepts.
5. The sharp law fails at exactly one recomputed point set: $s=34.5,G=0.0049$ (run_53b9eac72572, run_d8d6cf91957b: $2.10,2.40\times10^{-3}$, sharp prediction $\approx0$). There $X=8.97$, within $0.03$ of an integer, so this is a within-drop-transition point: the drop has finite width in $X$ of order $0.05$ (in $G$, $\approx0.005$ at this $s$), and a smoothed frac with that width is the next refinement. All other points have $X$ at least $0.05$ from an integer at their $G$.
6. Build-up $\approx5.5$ beats, front-loaded wake scaled by $A$, and $\tau_{\rm loc}/M$ for single kivs are retained. $C\approx5.5$ suggests, but does not prove, that the phase is build-up beats divided by $\tau_{\rm base}$; $C$ and the $\tau_{\rm loc}$ constants $(0.03,0.70)$ are degenerate at the $0.2\%$ level and $s=45$ is the sharpest joint constraint.

## Discussion
Separate tables for $a_1$, $G_{\rm sw}$ and $a_2$ in G04-P05, plus ad-hoc repeated drops in G04-P07/G04-P10, are replaced by one phase. The law makes sharp, cheap predictions: e.g. $G_{\rm sw}(36)=0.020$, $G_{\rm sw}(47)$ spacing $0.098$, $A(36,G=0)=2.7\times10^{-3}$, $A(52,G=0.10)=0.9\times10^{-3}$ (third branch), and a near-zero $A$ at $s$ with $Cf$ just below an integer at the traverse $G$. Data: G04-P10 run ids listed in its paper (all 27 recomputed above); G04-P05/G04-P07 run ids in their data fields for the $a_1$/$G_{\rm sw}$/second-drop tables used. No new experiments were run.
