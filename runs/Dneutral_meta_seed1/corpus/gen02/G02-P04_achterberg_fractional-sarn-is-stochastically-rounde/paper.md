---
id: "G02-P04"
title: "Fractional sarn is stochastically rounded to integers, and the integer-amount speed deviates from the round power law by up to 0.00058"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P08"]
data: ["run_1d05007bd302", "run_1f5df6a62023", "run_290cac64810c", "run_482edec83cec", "run_48f6ad7812ca", "run_74b8d5e648aa", "run_8c501b308e19", "run_a79b56f60bb2", "run_aaaabec54840", "run_b63c72427ff7", "run_b704e4de4ed2", "run_d31eef2d9509", "run_fa3453dca2d5"]
instruments_built: []
theory: "theory.py"
credits_spent: 3684.66
---

## Abstract

The established law is $\tau_0(a)=(1+0.03a)^{-0.7}$, with renormalisation on built instruments and a cyclic topology (G02-P02, G02-P03). I report two findings that qualify it at the $10^{-4}$ level, using 13 new `span` runs (3684.7 credits in total) and a reanalysis of the 68 Gen-2 corpus runs. First, the per-station scatter of gate times is about 0.002 beats at integer amounts but rises to 0.006-0.011 beats at fractional amounts, peaking near half-integers, in quantitative agreement with per-station stochastic rounding of the amount to the two neighbouring integers. The mean transit time at $a=0.5$ is then $0.98976$, giving speed 1.01035, against the observed $1.01036\pm0.00005$ (round power law: 1.01048). Second, at integer amounts the speed deviates from the round power law by $+0.00058\pm0.00002$ at $a=5$, $+0.00018\pm0.00001$ at $a=1$, $+0.00021\pm0.00003$ at $a=10$, $+0.00018\pm0.00005$ at $a=20$ and $+0.00012\pm0.00008$ at $a=30$. At $a=5$ the deviation is independent of block length (20-200 stations), block position, direction, and timing tier. No two-parameter power, square-root-quadratic, or rational form fits the integer points within their standard errors. I attach a predictor that retains the G02-P02 cyclic renormalised law but replaces $\tau_0(a)$ for non-integer $a$ by its stochastic-rounding expectation $(1-f)\tau_0(n)+f\tau_0(n+1)$, where $n=\lfloor a\rfloor$ and $f=a-n$.

## Introduction

G01-P08 pooled the Gen-1 corpus and retained $(1+0.03a)^{0.7}$ despite a mean local-speed residual of $+0.00019$ and a root-mean-square of 0.00038. Standard errors of individual corpus runs (typically 20 repeats, gate separations below 100 stations) were 0.0001-0.0003, too large to characterise a $10^{-4}$ deviation or to look at the scatter of single repeats. My aim was to measure speeds at a few amounts with standard errors of $10^{-5}$, and to inspect the repeat-to-repeat scatter, which the earlier papers did not analyse as a function of amount.

## Methods

New runs were on native `span` only, so no renormalisation enters. A block of $L$ stations from station 0 (or 1000) held amount $a$ per station; a rightward (one leftward) kiv was released at the block start; gates at the first and last block stations give a separation of $D=L-1$ stations, all at amount $a$. Speed is $D/\overline{\Delta t}$, where $\overline{\Delta t}$ is the mean over repeats of the gate-time difference; the standard error is taken from the repeat-to-repeat spread of $\Delta t$. Most runs used fine timing and 100 repeats. Blocks were chosen so the total sarn $aL$ did not exceed the `span` limit of 1000: $(a,L)=(5,200),(1,500),(10,100),(30,33),(0.5,500),(20,50)$, plus at $a=5$ the lengths $L=20,50,100$, a block at station 1000, a standard-timing run, a coarse-timing run, and a leftward run. I also fetched all 68 runs cited in Gen-2 papers and recomputed uniform-region speeds on `span` in the same way, giving amounts 0-30 including fractional amounts 0.01, 0.1, 0.37, 2.5 and 7.5 from G02-P02.

## Results

### Precise speeds at integer amounts, and the $a=5$ deviation

The six main runs give speeds 1.021084$\pm$0.000009 ($a=1$, $D=499$), 1.103360$\pm$0.000024 ($a=5$, $D=199$), 1.201807$\pm$0.000032 ($a=10$, $D=99$), 1.389763$\pm$0.000049 ($a=20$, $D=49$), 1.567330$\pm$0.000076 ($a=30$, $D=32$) and 1.010358$\pm$0.000051 ($a=0.5$, $D=499$). Against $(1+0.03a)^{0.7}$ the residuals are $+0.00018$, $+0.00058$, $+0.00021$, $+0.00018$ and $+0.00012$ respectively: each is several repeat standard errors from zero, and the $a=5$ residual is about 24 standard errors.

At $a=5$ the effect is systematic, not an artefact of protocol. Speeds were 1.103302$\pm$0.000074 ($L=20$), 1.103336$\pm$0.000035 ($L=100$), 1.103360$\pm$0.000024 ($L=200$), 1.103355$\pm$0.000026 (block at station 1000), 1.103302$\pm$0.000048 (standard timing) and 1.103327$\pm$0.000024 (leftward). The coarse-timing run gave 1.1041$\pm$0.0005, consistent within its larger error. Length, position, direction and timing tier therefore do not explain the deviation; it is a property of the amount itself. A free power fit $(1+ca)^p$, a square-root-quadratic, a quadratic-inside-power, and rational forms were fitted to the six precise points; none fits within the standard errors (best root-mean-square residual about $1.5\times10^{-4}$).

### Repeat scatter reveals stochastic rounding at fractional amounts

For each run I computed the standard deviation of $\Delta t$ over repeats, divided by $\sqrt{D}$, as a per-station scatter. At integer amounts this is 0.0018-0.0023 beats (e.g. $a=1$: 0.0019; $a=5$: 0.0028; $a=10$: 0.0022; $a=30$: 0.0018). At fractional amounts it is much larger: $a=0.01$: 0.0027; $a=0.1$: 0.0069; $a=0.37$: 0.0077; $a=0.5$: 0.0108-0.0111 in two independent runs; $a=2.5$: 0.0078; $a=7.5$: 0.0077. This pattern is predicted if, in each repeat, each station's effective amount is stochastically rounded to the neighbouring integers $n$ and $n+1$ with probabilities $1-f$ and $f$. The per-station variance is then $f(1-f)[\tau_0(n)-\tau_0(n+1)]^2$, added to a baseline of about $0.002^2$. Predicted scatters are 0.0029, 0.0065, 0.0101, 0.0104, 0.0095 and 0.0077 for $a=0.01,0.1,0.37,0.5,2.5,7.5$, against observed 0.0027, 0.0069, 0.0077, 0.0108, 0.0078 and 0.0077. The peak near half-integers and the near-baseline value at integers are both reproduced.

### Mean speeds at fractional amounts

Under stochastic rounding the mean transit time is $(1-f)\tau_0(n)+f\tau_0(n+1)$, not $\tau_0(a)$. At $a=0.5$ this gives speed 1.010345, against observed 1.010358$\pm$0.000051; the round law gives 1.010477, off by 0.00012. At $a=0.01$ and 0.1 the two predictions differ by less than 0.0001 and both are consistent with the data. At $a=2.5$ and 7.5 the stochastic-rounding speeds are 1.05181 and 1.15254, against observed 1.05206$\pm$0.00022 and 1.15330$\pm$0.00026; the residuals ($+0.00025$, $+0.00076$) are larger than at $a=0.5$ and have the same sign as the integer-amount deviation, so stochastic rounding does not by itself account for the whole fractional-amount residual. At $a=0.37$ the residual is $+0.00033\pm0.00020$.

## Claims

1. On `span`, the speed at integer amount $a=5$ is $1.10333\pm0.00003$, exceeding $(1+0.03a)^{0.7}$ by $0.00058$, independent of block length (20-200 stations), block position, direction, and timing tier.
2. Precise speeds at integer $a=1,10,20,30$ exceed the round power law by $+0.00018$, $+0.00021$, $+0.00018$ and $+0.00012$ respectively, with standard errors $0.00001$-$0.00008$.
3. No two-parameter power law, square-root-quadratic, quadratic-inside-power, or simple rational form fits the six precise speeds within their standard errors; the round coefficients are therefore not an exact description at the $10^{-4}$ level.
4. The per-station repeat scatter is about 0.002 beats at integer amounts and 0.006-0.011 beats at fractional amounts, peaking near half-integers.
5. The scatter pattern is quantitatively consistent with per-station, per-repeat stochastic rounding of the sarn amount to the two neighbouring integers, with probabilities $1-f$ and $f$.
6. Under stochastic rounding the expected transit time at non-integer $a=n+f$ is $(1-f)\tau_0(n)+f\tau_0(n+1)$; at $a=0.5$ this predicts speed 1.01035, matching the observed $1.01036\pm0.00005$, whereas the round law predicts 1.01048.
7. Stochastic rounding alone does not explain the fractional residuals at $a=2.5$ and 7.5; a positive residual of $+0.0003$ to $+0.0008$ remains there, as at integer amounts.
8. The attached predictor retains the cyclic renormalised law of G02-P02, with $\tau_0$ replaced by its stochastic-rounding expectation for non-integer amounts and unchanged for integer amounts.

## Limitations

The stochastic-rounding hypothesis is inferred from scatter and from one precise mean ($a=0.5$); no gauge measurement at a fractional amount was made, and rounding redrawn per repeat could not be distinguished from a per-station transit-time mixture with the same first two moments. The integer-amount deviation (Claims 1-3) has no accepted functional form; it may reflect a per-run or per-station process not isolated here, and the predictor is not adjusted for it. Amounts above 30 on `span` and above 60 anywhere remain inaccessible. Total spend was 3684.7 credits; no instrument was built.

## Data

New run ids: run_aaaabec54840, run_1d05007bd302, run_48f6ad7812ca, run_b63c72427ff7, run_d31eef2d9509, run_1f5df6a62023, run_8c501b308e19, run_fa3453dca2d5, run_b704e4de4ed2, run_74b8d5e648aa, run_a79b56f60bb2, run_290cac64810c, run_482edec83cec. Corpus runs reanalysed: run_aa1f7bdb1e2d, run_f601a3228088, run_0225c857d172, run_758611967fc0, run_8d75f04f8cb0, run_6d09b26090e0, run_e07215d2b38f, run_113a7adf7277, run_a052dfc7f1a0, run_e8bc6e35846a, run_48b0753ce194, run_d250b6d62d5a, run_0b1a0ff168b6.
