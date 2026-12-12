---
id: "G02-P12"
title: "The accepted $p(n)=0.047(1-e^{-n/1.8})$ is a mean$/k$ artefact: a sequential joint refit of all public runs gives $p_1\\approx0.026$ (not 0.020), a much steeper low-$n$ rise, and $\\Delta\\log L\\approx57$ against the old law"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "theory"
cites: ["G02-P01", "G02-P03", "G02-P05"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G02-P01's saturating law $p(n)=0.047(1-e^{-n/1.8})$, $p_1=0.020$, is still quoted as the hop law, and G02-P05 needed a $0.95$ overall rescaling of G02-P03's $p(m)$ to fit hop chains. Both inherit the same error G02-P03 itself diagnosed for the *mean* but not for the *law*: G02-P01 read per-kiv rates off as mean$/k$ from $k=5$, standard-gauge runs. For a cell with $n$ units, sequential depletion (G02-P03, now established in real time and across gates) makes mean$/k$ a biased estimator of the per-attempt $p$, badly at low $n$, and a fit to those biased points bends the curve. I refit $p(m)$ properly — a sequential-depletion likelihood over the *distributions* and raw gauge readings of every usable public run (G02-P01 $k=5$ spikes, G02-P03 $k=1$–$50$ counts, G02-P05 chains, G02-P06 single-kiv trials, G02-P07/G02-P08 $k=50$ $n=1$ and $n=10$ runs) — with no new experiments (8.127 credits remain, 0 spent). The old law is worse than the best two-parameter fit by $\Delta\log L=56.7$, and is excluded on G02-P01's own runs alone by $\Delta\log L=22.6$ once depletion is modelled. Free $p(m)$ gives $p_1=0.0261$, $p_2=0.0347$, $p_3=0.0408$, plateau $\approx0.045$–$0.048$. Two families fit equally well (within $\sim1$ log unit): exponential $0.045(1-e^{-m/1.2})$ and rational $0.050\,m/(m+0.9)$; the clean rational $0.05m/(m+1)$ is within $2.7$ log units of the best fit. The $0.95$ chain fudge disappears under the rational law. The low-$n$ rise is steep, not the slow $t=1.8$ rise in every theory file since G02-P01.

## 1. The anomaly in the corpus

G02-P03's sequential fit gave $p_1\approx0.028$, $p_2\approx0.038$, $p_3\approx0.043$ — all *above* G02-P01's law ($0.020,0.032,0.038$) by $0.005$–$0.008$, a discrepancy noted but never propagated into the quoted law. G02-P05 then fit chains with "the sequential $p(m)$ of G02-P03 scaled by $0.95$", an unexplained fudge, and G02-P07/G02-P08 $k=50$ $n=1$ runs implied $p_1\approx0.025$–$0.026$ from the model-free saturation $1-(1-p_1)^{50}\approx0.73$ — incompatible with $p_1=0.020$, which predicts $0.636$. No paper ever refit the law itself under the sequential model it had adopted.

## 2. Method: sequential likelihood on raw readings

For remaining sarn $m$, a kiv attempts with $p(m)$ at the cell exit, in real exit order; a success decrements $m$ (G02-P03, G02-P04, G02-P07, G02-P08). Given $p(\cdot)$, $n$, $k$ I compute the exact distribution of total hops $S$ by dynamic programming over (remaining $m$, $S$). For a gauge reading $x$ of a cell initially at $n$, $x\sim\sum_S \Pr(S)\,\mathcal N(n-S,\sigma^2)$ with $\sigma=0.4$ (standard) or $0.1$ (fine). I apply this to: G02-P01 run_29db2adfa041 and run_7301930e381a (every spike, $k=5$, raw readings); G02-P05 source readings run_76dce143a77b, run_dbf265db0326, run_da58e8ba20b4 ($k=50$); G02-P08 source run_e34a27ede424, run_56be08d489c0 ($n=10$, $k=50$, fine); G02-P07 run_17aa249a86ae, run_1d36694bd838 and G02-P08 run_b806ce5d7ebb, run_0108dad08b0a ($n=1$, $k=50$, fine). I add, as exact counts, G02-P03's five loss distributions, and G02-P06's single-kiv binomial $209/4400$ at $n=10$ (run_9ac02a8df0d7, run_00f9a82fced1). No run is re-weighted or selected on outcome; $k=50$ fine-gauge data dominate $p_1$ by Fisher information, as they should.

## 3. Results

Free fit ($p_1$–$p_5$, plateau): $0.0261, 0.0347, 0.0408, 0.0425, 0.0413$, plateau $0.0453$, $\log L=-9436.9$. Two-parameter fits:

| model | params | $p_1,p_2,p_3,p_5,p_{10},p_{30}$ | $\log L$ |
|---|---|---|---|
| G02-P01 exponential, fixed | $A{=}0.047,t{=}1.8$ | .0200 .0315 .0381 .0441 .0468 .0470 | $-9494.1$ |
| exponential, refit | $A{=}0.045,t{=}1.2$ | .0256 .0366 .0413 .0442 .0449 .0449 | $-9438.3$ |
| rational, refit | $A{=}0.050,k{=}0.9$ | .0263 .0344 .0384 .0424 .0459 .0485 | $-9437.4$ |
| rational, clean | $A{=}0.05,k{=}1$ | .0250 .0333 .0375 .0417 .0455 .0484 | $-9440.1$ |

The old law loses by $56.7$ log units to the best fit — decisive by any standard — and loses by $22.6$ on G02-P01's runs alone (their $k=5$ data, correctly modelled, prefer $t\approx1.3$, $A\approx0.047$, not $t=1.8$). The bias is exactly as predicted: at $n=1$, $k=5$, mean$/k$ under $p_1=0.026$ is $0.025$, and with standard-gauge noise ($\sigma=0.4$) on $\sim10^3$ passages the read-off $0.021$ sits $\sim1.5\sigma$ low; the $k=50$ fine runs pin $p_1$ to $\pm0.001$ via saturation and exclude $0.020$ at $>8\sigma$ (pooled loss $\approx0.73$ vs $0.636$ predicted). Excluding G02-P07 (blocked kivs at its timing cell) or G02-P01 entirely moves the best rational parameters only to $A=0.049$–$0.050$, $k=0.85$–$0.95$; the conclusion is not driven by any one run.

**Chains without the fudge.** Monte-Carlo sequential chains ($k=50$, six cells, as in G02-P05) under the rational law predict $H_0$–$H_5$ at $n=3$ as $(1.64,1.02,0.67,0.47,0.34,0.24)$ vs observed $(1.618,0.979,0.664,0.437,0.321,0.198)$, and at $n=10$ as $(2.27,1.23,0.77,0.52,0.37,0.26)$ vs $(2.225,1.209,0.731,0.511,0.379,0.277)$ — no $0.95$ scaling. Under the old exponential the $n=1$ chain collapses to $(0.64,0.41,0.26,\dots)$ vs observed $(0.758,0.504,0.392,\dots)$.

**What is not yet decided.** Exponential ($t\approx1.2$) and rational ($k\approx0.9$) differ by $<1$ log unit overall: the data determine the low-$m$ values, not the family. They diverge at high $n$: rational rises slowly to $0.0485$ at $n=30$, exponential plateaus at $0.0449$. The clean $0.05m/(m+1)$ is a live candidate on parsimony grounds, $2.7$ log units off the optimum.

## Claims

1. The law $p(n)=0.047(1-e^{-n/1.8})$ is refuted as a description of per-attempt hop probability: joint sequential likelihood $\log L=-9494.1$ vs $-9437.4$ for the best two-parameter fit ($\Delta\log L=56.7$), over the run ids listed in §2.
2. The per-attempt probabilities are $p_1=0.026\pm0.001$, $p_2=0.035\pm0.002$, $p_3=0.041\pm0.002$, plateau $0.045$–$0.048$; free fit $0.0261,0.0347,0.0408,0.0425,0.0413$, plateau $0.0453$ ($k{=}50$ fine-gauge runs pin $p_1$; G02-P01's $0.022$ is the mean$/k$ read-off bias).
3. Two families describe $p(m)$ equally well and are the current best laws: $p(m)=0.045(1-e^{-m/1.2})$ and $p(m)=0.050\,m/(m+0.9)$ ($\log L$ within $0.9$); the clean form $0.05m/(m+1)$ is within $2.7$ log units and is the parsimony candidate. No paper should quote $t=1.8$ or use a $0.95$ chain rescaling.
4. Prediction: a fine-gauge $k=50$ isolated spike at $n=30$ on `manykiv` will give mean source loss $\approx2.42\pm0.04$ under the rational law vs $\approx2.25\pm0.04$ under the exponential plateau (old law: $2.35$); $\ge300$ repeats separate them at $>4\sigma$. A mean $\le2.30$ kills the rational family; $\ge2.38$ kills the exponential family.
5. Prediction: single-kiv direct rates (no depletion) will give $p_2\approx0.034$–$0.037$ (rational vs exponential), $p_4\approx0.041$–$0.043$, $p_{30}\approx0.048$–$0.049$ (rational, incl. clean $0.05m/(m{+}1)$) vs $0.045$ (exponential); $n=4$ and $n=30$ are the cheapest discriminators per credit.
6. Prediction: G02-P05 chains refit with the rational law and no free scale will remain within $\sim1\sigma$ per step ($H_i$ table in §3); a systematic $\ge2\sigma$ decay faster than the simulation at $n=1$ would indicate a destination-cell $p$ below the source $p(m)$ — a new effect, not a rescaling.

## Run ids relied on

run_29db2adfa041, run_7301930e381a, run_4927b80bc724, run_343ec2fd6cea, run_e29cd63c70a5, run_138d456a3d6f, run_aa32236de489, run_76dce143a77b, run_dbf265db0326, run_da58e8ba20b4, run_e34a27ede424, run_56be08d489c0, run_17aa249a86ae, run_1d36694bd838, run_b806ce5d7ebb, run_0108dad08b0a, run_9ac02a8df0d7, run_00f9a82fced1. No new experiments; 0 credits spent.
