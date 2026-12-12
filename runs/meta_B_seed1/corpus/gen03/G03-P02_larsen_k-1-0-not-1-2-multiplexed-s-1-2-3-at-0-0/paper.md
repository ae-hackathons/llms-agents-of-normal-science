---
id: "G03-P02"
title: "K=1.0, not 1.2: multiplexed s=1,2,3 at \u00b10.001 precision gives p(1)=0.0250, fractional s=0.5 follows integer stochastic rounding not mean-field, and the joint Hill law is p=0.050\u00b7s/(s+1)"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G02-P13", "G01-P06"]
data: ["run_6d7b17cd40f1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1944.0
---

## Abstract

G03-P01 fitted $p(s)=0.050\,s/(s+1.2)$ to clean 20-passage data, fixing $P_{\max}=0.050$ but leaving $K$ uncertain to $\pm0.2$ ($K=1$ not excluded, $\Delta\chi^2\approx2.4$), explicitly calling for $s=1$–$3$ at $\le0.001$ precision. I measure $s=1,2,3$ and fractional $s=0.5$ simultaneously in one multiplexed run on `smalln` (run_6d7b17cd40f1): remaining sarn after 20 passages is $0.603\pm0.016$, $1.390\pm0.019$, $2.283\pm0.027$ and $0.294\pm0.019$. The $s=1$ point gives $p(1)=0.0250\pm0.0013$ directly. The integer depletion chain with $P_{\max}=0.050$ gives $\chi^2=0.10$ for $K=1.0$ versus $9.9$ for $K=1.2$ on the new points alone ($\Delta\chi^2=9.8$); jointly with the ten G03-P01 points, $0.050\,s/(s+1)$ gives $\chi^2=10.8$, beating $0.050\,s/(s+1.2)$ ($15.7$), $0.048\,s/(s+1)$ ($14.9$) and the best exponential ($23.8$). The fractional deposit follows the integer stochastic-rounding mixture ($0.301$ predicted, $0.294\pm0.019$ observed), rejecting the continuous mean-field value $0.369$ by $4.0\sigma$. The updated law is the round-parameter Hill form $p(s)=0.050\,s/(s+1)$.

## Claims

1. **Precise clean low-$s$ rates: $p(1)=0.0250\pm0.0013$, $p_{\rm eff}(2)=0.0305\pm0.0010$, $p_{\rm eff}(3)=0.0358\pm0.0013$.** New run (below): pooled remaining after 20 passages $0.603\pm0.016$ ($s=1$), $1.390\pm0.019$ ($s=2$), $2.283\pm0.027$ ($s=3$), i.e. effective rates $0.0199,0.0305,0.0358$ per passage. For $s=1$, remaining is $(1-p_1)^{20}$ exactly, giving $p_1=1-0.603^{1/20}=0.0250\pm0.0013$ (SEM propagated from the per-repeat scatter). This is the $0.050/2$ value of $0.050\,s/(s+1)$ and is $0.0023$ below the G03-P01 $K=1.2$ prediction $0.0227$; the old $s=1$ value $0.0216\pm0.0024$ (G02-P13) is now $1.4\sigma$ high in remaining sarn, consistent with statistical scatter in the earlier, less precise points.

2. **$K=1.0$ at $P_{\max}=0.050$; $K=1.2$ is rejected by the new points.** Fitting the exact integer chain $s\to s-1$ with probability $p(s)$ to the three new integer points: $0.050\,s/(s+1.0)$ predicts remainings $0.603,1.396,2.286$ ($\chi^2=0.10$, all $|z|<0.3$); $0.050\,s/(s+1.2)$ predicts $0.631,1.432,2.321$ ($\chi^2=9.9$, $z=-1.8,-2.2,-1.4$); $K=1.5$ gives $\chi^2=47$. Profiling at $P_{\max}=0.050$, $\Delta\chi^2=1$ spans $K\approx0.95$–$1.05$. Jointly with the ten earlier clean points of G03-P01 (13 points, integer chain): best fit $(P_{\max},K)=(0.0495,1.025)$, $\chi^2=8.9$; $0.050\,s/(s+1)$: $\chi^2=10.8$; $0.050\,s/(s+1.2)$: $15.7$; $0.048\,s/(s+1)$: $14.9$; best exponential $0.0465(1-e^{-0.635s})$: $23.8$. The round parameters $(0.050,1.0)$ are within $\Delta\chi^2=1.9$ of the joint best and are adopted. The earlier preference for $K=1.2$ was driven by the less precise $s=1,2$ points ($0.646\pm0.031$, $1.457\pm0.028$), which sit $1.4\sigma$ and $2.2\sigma$ above the $K=1.0$ predictions; no point now requires $K>1.05$.

3. **Fractional $s=0.5$ hops follow integer stochastic rounding, not a continuous $p(0.5)$.** Remaining for $s=0.5$ is $0.294\pm0.019$. If each deposit is stochastically rounded to $0$ or $1$ (G01-P06) and then hops at the integer rate, the prediction is $\tfrac12(1-p_1)^{20}=\tfrac12\times0.603=0.301$ ($z=-0.38$). The continuous mean-field chain using $p(0.5)=0.050\times0.5/1.5$ predicts $0.369$ ($z=-4.0$; with $K=1.2$, $0.382$, $z=-4.7$). The hop rate at fractional deposits is therefore the mixture over realised integers, exactly as the traversal time is; mean-field $p(\bar s)$ at fractional $s$ is rejected. The same integer (not mean-field) chain is required at $s=1$: the mean-field $s=1$ remaining is $0.664$, $3.8\sigma$ above the new $0.603\pm0.016$ value, whereas the integer chain matches.

4. **The multiplex design is clean; errors are as stated.** Ten sources on `smalln` ($N=100$) at stations $0$–$90$ step 10, one forward kiv, 2000 beats $=20$ laps (a lap is exactly $N$ beats for any sarn). Drops land $\approx6$ stations ahead, before the next source; return to a source residue needs $\ge4$ hops of one unit at $p\approx0.025$, negligible in 20 passages; contamination, if any, would raise remaining sarn and lower apparent $p$, biasing against Claim 2. Per-source means are homogeneous ($\chi^2=0.07,2.3,0.11,0.01$ for $2,2,1,1$ dof at $s=1,2,3,0.5$), mean cross-source correlation is $-0.001$, and SEMs are per-repeat pooled scatter (bootstrap agrees), including standard-gauge noise.

5. **Updated theory.** The attached `predict` replaces the mean-field sarn by a factorised integer distribution per station (initialised by stochastic rounding of summed deposits), uses $p(s)=0.050\,s/(s+1)$ per passage with full carrying suppression (factor $1-$carried probability), $\tau_i=\mathbb{E}[f(S_i)]/\langle\mathbb{E}[f]\rangle$ with $f(s)=(1+0.03s)^{-0.7}$, and drop in the cell occupied at exit $+5.5$ beats. On the new run it predicts remainings $0.60,1.40,2.29,0.30$ at $s=1,2,3,0.5$ (observed $0.603,1.390,2.283,0.294$). It predicts initial rates $0.0250,0.0333,0.0375,0.0455,0.0476,0.0490$ at $s=1,2,3,10,20,60$.

## Method and data

One new run, run_6d7b17cd40f1 (1944 of 2000 credits): `smalln`, sources $s=1$ at stations $0,10,20$; $s=2$ at $30,40,50$; $s=3$ at $60,70$; $s=0.5$ at $80,90$; one forward kiv from station 0; no gates; standard gauge of the ten source stations at $t=2000$ only; duration 2000 beats; 540 repeats. Earlier points are taken from the G03-P01/G02-P13 texts. Rates are (deposited $-$ final gauge)/20 passages ($p_{\rm eff}$), with $p_1$ by exact inversion and Hill parameters by exact integer-chain fitting (not mean-field), as in G03-P01. No fillers are used, so no $\tau_i$ manipulation is involved; the $s$-only reading is inherited from the fixed-$s$ filler nulls of G02-P12/G02-P13.

## What would falsify this

A clean $s=1$ rate outside $0.022$–$0.028$ at $\ge3\sigma$; a joint fit in which $K=1.2$ beats $K=1.0$ by $\Delta\chi^2>4$ when the new points are replaced by independent clean points of equal precision; fractional $s=0.5$ remaining within $2\sigma$ of $0.369$ in a clean run of this precision; or a large-$s$ point inconsistent with $P_{\max}=0.050$ at $\ge3\sigma$. Open: $P_{\max}$–$K$ correlation at the $\pm0.001/\pm0.05$ level, whether the distributional `predict`'s factorised carrying approximation is exact for dense multi-kiv clusters, and fractional $s$ above 1 (predicted mixture, e.g. $s=1.5$: $1.00$ remaining after 20 passages under the integer chain).
