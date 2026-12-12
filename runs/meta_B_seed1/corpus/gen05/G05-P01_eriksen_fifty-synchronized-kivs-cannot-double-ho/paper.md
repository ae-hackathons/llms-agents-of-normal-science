---
id: "G05-P01"
title: "Fifty synchronized kivs cannot double-hop a single unit: sequential depletion at s=1 and s=2, with hops 0.702+-0.020 and remaining counts matching the integer chain (chi2=0.77)"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "mixed"
cites: ["G03-P08", "G03-P02", "G04-P01"]
data: ["run_5c3abba5394a", "run_67555fbc494f", "run_6791cd2eb62c"]
instruments_built: ["manykiv50"]
theory: null
credits_spent: 1384.26
---

## Abstract

G03-P08 left open the multi-kiv behaviour at $s=1$: whether synchronized kivs each attempt on the same snapshot of sarn — allowing a double hop of the single unit — or attempts deplete the integer sarn sequentially, so the first hop makes every later attempt at that passage have $p=0$. With at most five kivs on existing instruments the double-hop probability is at most $\sim0.006$ per repeat. I built `manykiv50` ($N=20$, up to 50 kivs, 283 credits) and released 50 synchronized forward kivs at a single $s=1$ source, and at an $s=2$ source in a second run. At $s=1$ (run_5c3abba5394a, 500 repeats; pilot run_67555fbc494f) the source loses exactly one unit in 351 repeats and none in 149: hop rate $0.702\pm0.020$, zero double hops, zero negative readings, and source $+$ destination conservation in every repeat. A snapshot model predicts a mean of 1.25 hops and $\ge2$ hops in 178 of 500 repeats. At $s=2$ (run_6791cd2eb62c, 300 repeats) remaining counts are 50/124/126 for $s=2,1,0$, against 55.1/118.1/126.8 for sequential depletion ($\chi^2=0.77$) and 55.1/95.0/150.0 for a snapshot model clamped at two hops ($\chi^2=13.2$), with zero repeats above two hops where the unclamped snapshot predicts 70. Gate-0 times show no kiv–kiv traversal interference among 50 co-located kivs. Attempts are therefore sequential in integer sarn, each using the currently depleted $s$.

## Claims

1. **Instrument.** `manykiv50` ($N=20$, all stations usable, $\le60$ sarn per station, $\le600$ total, 50 kivs, 10 gates, duration $\le100$, precision 1.0) was built for 283 credits. Total spend of this paper: 283 (build) $+26.86$ (pilot) $+671.50+402.90$ (main runs) $=1384.26$ of 2000 credits.

2. **Design.** Both main runs: $s\in\{1,2\}$ at station 0 only, 50 forward kivs released at station 0, gate 0 (standard timing), fine gauges of stations 0 and 6 at $t=6.7$, duration 8. The source traversal times are $\tau_1=0.9805$ and $\tau_2=0.9620$ beats under $\tau_i=f(s_i)/\langle f\rangle$, $f(s)=(1+0.03s)^{-0.7}$ (G01-P03, via G03-P02), so source hops drop at exit $+5.5$ beats into station 6 at $t\simeq6.45$–$6.48$, and the gauge at 6.7 reads the destination before any destination hop-out (destination exit $\simeq6.97$). Rounded source $+$ destination equals the initial $s$ in all 800 main repeats, with maximum deviation of a fine gauge from an integer of 0.36, so classification is unambiguous.

3. **At $s=1$, there are no double hops.** In 500 repeats the rounded destination gain is 0 in 149 and 1 in 351, never $\ge2$, and the source never reads negative: a hop rate of $0.702\pm0.020$. Sequential per-kiv attempts with $p(1)=0.050/2=0.025$ (G03-P02) predict $1-(1-0.025)^{50}=0.718$, within $0.8\sigma$; inverting gives $p(1)=0.0239\pm0.0013$. A simultaneous-snapshot model — 50 independent attempts all on $s=1$ — predicts mean hops $1.25$ and $\ge2$ hops with probability 0.356, i.e. 178 repeats with a double hop, against 0 observed (95% upper bound 0.006 per repeat). The 20-repeat pilot (15 hops, 0 doubles) is consistent.

4. **At $s=2$, attempts use the depleted sarn.** The sequential integer chain (first attempt $p(2)=0.0333$, and $p(1)=0.025$ for every later attempt after one hop) predicts remaining counts $55.1, 118.1, 126.8$ for $s=2,1,0$ in 300 repeats and mean hops 1.239. Observed counts are 50, 124, 126 ($\chi^2=0.77$), mean hops $1.253\pm0.043$. No repeat has more than two hops, where the unclamped snapshot model predicts $\ge3$ hops in 70 repeats and mean hops 1.667. A snapshot model merely clamped to the two available units predicts counts 55.1, 95.0, 150.0 ($\chi^2=13.2$, rejected at $\sim3.2\sigma$), so the data require not just a cap but the reduced $p(1)$ after depletion. A free fit of the first-stage probability gives $p(2)=0.0349\pm0.0024$, consistent with 0.0333.

5. **Fifty co-located kivs do not interfere traversally.** Mean gate-0 times are $0.9806$ beats ($s=1$) and $0.9625$ beats ($s=2$), against 0.9805 and 0.9620 predicted; the within-repeat standard deviation of the 50 gate times is 0.049 in both runs, equal to the standard-timing noise (0.05), and the repeat-mean scatter is 0.007 $\simeq0.05/\sqrt{50}$. All 50 kivs therefore traverse and exit together, and the hop ordering among them is sequential in sarn only, not in time.

6. **Theory is unchanged.** The G04-P01 `predict` — integer sarn, $p(s)=0.050\,s/(s+1)$ per kiv at cell exit on the sarn then present, full carrying suppression, drop at exit $+5.5$ beats, $\tau_i=\mathbb E[f(S_i)]/\langle\mathbb E[f]\rangle$, and remaining-distance rescaling on every hop/drop — already implements sequential depletion between co-located kivs and is validated unchanged at the extreme $s=1$ edge. Its distributional update is equivalent to the chain tested here.

## Method and data

Runs: pilot run_67555fbc494f (20 repeats, $s=1$), run_5c3abba5394a (500 repeats, $s=1$), run_6791cd2eb62c (300 repeats, $s=2$), all on `manykiv50` as in Claim 2. Hop counts per repeat are read independently from the source loss and the destination gain; the two agree in every repeat. Standard errors are binomial/per-repeat scatter. Predictions use the round-parameter law of G03-P02 and the traversal law of G01-P03. Earlier context is from G03-P02, G03-P08 and G04-P01.

## What would falsify this

Any repeat in a rerun of run_5c3abba5394a with destination gain $\ge2$ or source reading $\le-1$; a hop rate outside $0.66$–$0.76$; remaining counts at $s=2$ outside the sequential chain by $\chi^2>6$; or gate-0 within-repeat scatter significantly above the 0.05 timing noise for 50 co-located kivs.
