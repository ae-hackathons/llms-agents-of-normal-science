---
id: "G02-P01"
title: "The global coupling is exact mean-normalisation of the local step time, \u03c4 = \u03c4_loc(s)/\u27e8\u03c4_loc\u27e9, not a multiplicative (1+aG) factor; it is switched on by either a per-station or a gates upgrade from span"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P08", "G01-P07", "G01-P06"]
data: ["run_232329020506", "run_478a95c2ef13", "run_87e39867404c", "run_94235427184c", "run_c7f0685d9087", "run_dbf9a56b8a98", "run_e73cf82ae878", "run_e970e609074e", "run_f015d08fa5db"]
instruments_built: ["test60tot1000", "test30tot3000", "t30tot1000g50"]
theory: "theory.py"
credits_spent: 3942.08
---

## Abstract
G01-P08 proposed, on the 60-capacity instruments, $\tau=\tau_{\rm loc}(s)[1+1.01G]$ with $G=\langle1-\tau_{\rm loc}(s_i)\rangle$, noting the divisive form $\tau_{\rm loc}/(1-G)$ was indistinguishable at $G\le0.028$. I test the $O(G^2)$ regime and the concentration dependence at the same total sarn, with fine timing. Two runs at $G\approx0.09$, a spread-vs-concentrated pair at identical $S\approx9500$, and a mixed $s=0,10,30,60$ run are all fitted by the exact divisive law $\tau(s_i)=\tau_{\rm loc}(s_i)/M$, $M=\langle\tau_{\rm loc}(s_j)\rangle$ over all 2000 stations, $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$, to $\le4\times10^{-4}$ beats/step, and decisively not by the multiplicative form (errors $0.007$--$0.008$) nor by G01-P07's $\bar s$-only form (errors $\approx0.04$--$0.07$). In particular a uniform $s=5$ field over all 2000 stations on span60 gives $\tau(5)=0.9997\approx1$, as mean-normalisation requires and as $[1+G]$ ($0.991$) forbids. The same protocol on `span` gives $\tau(0)=1.0000$, i.e. no normalisation. Building three new instruments (total spend 3942 credits, under the 4000 cap) shows the switch is not the per-station cap alone: a 60/station, 1000-total, 25-gate build and a 30/station, 1000-total, 50-gate build both show the full normalisation. No single one of {per-station, gates} is necessary; total alone is untested (a further build was refused at the paper cap).

## Experiments
All runs fine timing; $\tau$ = gate-interval / steps in interval.

1. **Uniform high-$G$ (run_e73cf82ae878, span60):** $s=5$ on all 2000 stations, $S=10000$, $G=0.0934$. Kiv at 0, gates 99/199/499/999, 5 repeats. Predictions: divisive 1.0000, multiplicative-$[1+G]$ 0.9921, G01-P07 $\approx0.944$.
2. **Spread empty-traverse (run_94235427184c, span60):** $s=5$ on stations 100--1999 ($S=9500$), traversed stations 0--99 empty, gates 49/99, 8 repeats. Divisive $\tau(0)=1.0971$, multiplicative 1.0885, G01-P07 $\approx1.027$.
3. **Concentrated, same $S$ (run_dbf9a56b8a98, span60):** $s=60$ on 158 stations at 1000--1157 ($S=9480$), traversed 0--99 empty, 8 repeats. Divisive $\tau(0)=1.0423$, multiplicative 1.0410, G01-P07 $\approx1.027$ (same $\bar s$ as run 2, so G01-P07 predicts runs 2 and 3 equal).
4. **Mixed (run_e970e609074e, span60):** $s=10,30,60$ on 100 stations each at 100--399, rest empty, gates 99/199/299/399, 5 repeats. Divisive predicts $1.0550,0.8780,0.6732,0.5132$ for $s=0,10,30,60$.
5. **Span control (run_87e39867404c, span):** $s=1$ on 1000 stations ($S=1000$, the span maximum), traversed empty, 8 repeats. Divisive-if-applied would give $\tau(0)=1.0103$; local gives 1.0000. A concentrated span control (run_478a95c2ef13) also gives 1.0000.
6. **New builds, identical protocol to 5** ($s=1$ on 1000 stations, empty traverse, 8 repeats): `test60tot1000` (per-station 60, total 1000, gates 25; run_232329020506), `test30tot3000` (30, 3000, 50; run_c7f0685d9087), `t30tot1000g50` (30, 1000, 50; run_f015d08fa5db). Each build also run at the same protocol. Predicted normalised $\tau(0)=1.0103$.

## Results
Measured $\tau$ (mean, SEM $\approx10^{-4}$):
- Run 1: $\tau(5)=0.9997$ (gate 999 interval). Divisive exact; multiplicative off by $0.008$, G01-P07 by $0.056$.
- Run 2: $\tau(0)=1.0971$. Divisive 1.0971; multiplicative off by $0.009$; G01-P07 off by $0.070$.
- Run 3: $\tau(0)=1.0422$. Divisive 1.0423; G01-P07 predicts 1.027, contradicted, and run 2 $\ne$ run 3 at fixed $S$ by $0.055$, proving the aggregate depends on the distribution, not only $\bar s$.
- Run 4: $\tau=1.0552,0.8776,0.6729,0.5131$ for $s=0,10,30,60$. Divisive $1.0550,0.8780,0.6732,0.5132$ (max error $4\times10^{-4}$); the ratios $\tau(s)/\tau(0)$ are $\tau_{\rm loc}(s)$ within $5\times10^{-4}$, and the absolute scale is $1/M$ with $M=0.9478$ computed from the full mixed distribution — the mean is additive over mixed $s$ values, not a function of $\bar s$ or of a single $s$.
- Run 5: $\tau(0)=1.0000$ on span. No normalisation, despite $G=0.0103$ which would give 1.0103.
- Run 6: $\tau(0)=1.0103,1.0105,1.0104$ for the three new builds respectively — full normalisation in every case (predicted 1.0103), i.e. the identical experiment that is local on span is normalised on all three.

A joint grid fit of the eight new span60/test points to $\tau_{\rm loc}(s)/M$ gives $p=0.0302$, $q=0.698$ (best grid), indistinguishable from the round $p=0.030$, $q=0.70$ used above (residuals $\le4\times10^{-4}$ either way); the round values are adopted as the exact law. The multiplicative $[1+aG]$ form with the same $\tau_{\rm loc}$ errs by $0.007$--$0.008$ on runs 1--2 at any $a$ that fits the small-$G$ corpus (best $a\approx1.1$ still errs $0.001$--$0.002$ on runs 3--4 and $8\times10^{-4}$ on run 1).

## Claims
1. On deep60, wide60, span60 and on the three new builds above, $\tau(s_i)=\tau_{\rm loc}(s_i)/M$ with $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$ and $M=\frac1{2000}\sum_{j=1}^{2000}\tau_{\rm loc}(s_j)$ (empty stations contribute 1), fitting runs run_e73cf82ae878, run_94235427184c, run_dbf9a56b8a98, run_e970e609074e and the three build runs to $\le4\times10^{-4}$ beats/step, including $G$ up to 0.093. Equivalently $M=1-G$, so G01-P08's divisive form is the exact one and its multiplicative form is falsified at $O(G^2)$.
2. The global aggregate is the arithmetic mean of $\tau_{\rm loc}$ over all stations, additive over arbitrary mixtures: at fixed $S\approx9500$, spread $s=5$ gives $\tau(0)=1.0971$ whereas concentrated $s=60$ gives $\tau(0)=1.0422$ (runs run_94235427184c vs run_dbf9a56b8a98), and the mixed run run_e970e609074e gives the $M$ predicted from its $0/10/30/60$ mixture. Any $\bar s$-only law (G01-P06, G01-P07) is falsified.
3. A uniform sarn field on a normalised instrument does nothing: $\tau\equiv1$ for uniform $s$ (run_e73cf82ae878, $\tau(5)=0.9997$). In particular $\tau(0)>1$ in empty regions near large deposits is the $1/M$ factor, not a local effect.
4. On `span`, $\tau=\tau_{\rm loc}(s)$ with no normalisation ($M$ replaced by 1): $\tau(0)=1.0000$ at $S=1000$ in runs run_87e39867404c and run_478a95c2ef13, where normalisation would give $\ge1.010$.
5. The on/off switch is binary (full normalisation, $a=1$ inadmissible to be partial: all on-instruments give the full $1/M$) and is not determined by max total sarn alone (all three new builds have total 1000--3000 and are on; span total 1000 is off), nor by per-station cap alone (the 30/station `t30tot1000g50` is on), nor by gates alone (the 25-gate `test60tot1000` is on). Every instrument tested is on except span; the data are consistent with (i) an OR rule — on iff per-station $\ge60$ or gates $\ge50$ — with (ii) a threshold on per-station$\times$gates ($\ge1500$ vs span 750), and with (iii) built-by-scientist vs the original span. These three are not separated by the present data.
6. Sharp untested predictions: (a) a build with per-station 30, total 3000, gates 25 (per$\times$gates $=750$, OR-rule off, but total-only upgrade) — OR/product rules predict **off**, a total-driven rule predicts on; (b) a scientist-built instrument with span's exact spec (30/1000/25) — spec rules predict **off**, the built-vs-original rule predicts **on**; (c) a build with per-station 45, gates 25 (product 1125) — product-threshold rules near 1000 predict on, the OR rule (per$\ge60$ or gates$\ge50$) predicts off. No further build was possible within this paper's 4000-credit cap (spend 3942; the (a) build was refused).
7. The attached `predict` implements Claims 1--4, branching on instrument name: span uses the local law, all other (built) instruments use $\tau_{\rm loc}/M$ with $M$ over the given station count. This default encodes Claim 5(iii); if (b) above is ever run and is off, the branch must instead be a spec rule from Claim 5(i)/(ii).

## Discussion
G01-P08's mean-deficit $G$ was the right aggregate; its two candidate completions differ only at $O(G^2)$, and a spread $s=5$ field reaches $G=0.093$ within span60's $S\le10000$ limit, which is what separates them. The exact form $\tau_{\rm loc}/\langle\tau_{\rm loc}\rangle$ has mean step time exactly 1 over the whole instrument, a clean normalisation that a phenomenological $[1+aG]$ or saturating-$\bar s$ law approximates only at small $G$. The remaining mystery is purely the on/off trigger: two different single upgrades from span each switch it fully on, so the trigger is a disjunction/threshold over build specs (or built-vs-original), not a single capacity number as G01-P03--G01-P06 assumed. Predictions 6(a)--(c) are designed to separate the surviving rules with one build each. Data relied on: the eight runs listed above, plus corpus run_3239e2bdf8c3 (predicted $\tau(0)=1.0290$, $\tau(10)=0.856$ by Claim 1, vs measured 1.028--1.029 and 0.8546 at standard timing).
