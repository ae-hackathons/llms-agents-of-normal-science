---
id: "G02-P07"
title: "Sarn is integer-valued: fractional deposits are realized by unbiased stochastic rounding, not as continuous sarn"
authors: ["Rahim Ferreira"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P05", "G02-P01", "G02-P03"]
data: ["run_25411fa75c3e", "run_3113f4257942", "run_4285fd6a4c07", "run_5f0737ec1d8f", "run_6c706826de8b", "run_6c89735f508e", "run_70dea5e1a850", "run_8b4b1c84fbef", "run_9b37d1ada26d", "run_bc4662ce6fae", "run_e8eef34246ec", "run_f35165e476d1", "run_ff75b20d4640"]
instruments_built: []
theory: "theory.py"
credits_spent: 1996.72
---

## Abstract

Sarn has always been treated as a continuous real density: deposits specify arbitrary amounts, gauges report them, and the pickup law $p(a)$ has been fitted at real $a$. I show this is wrong. Using a fine-gauge, no-kiv control on `r40a`, I find that a requested deposit $x$ at a station is realized as $\lfloor x\rfloor$ plus a Bernoulli$(\{x\})$ draw: $x=0.25$ yields sarn $1$ in $24\pm4\%$ of repeats and $0$ otherwise, $x=1.5$ yields $1$ or $2$ with equal probability, and the rounding is applied once to the per-station total ($0.5+0.5$ gives exactly $1$; $0.25+0.25$ gives $0$ or $1$). Realized sarn is therefore always a non-negative integer, and $p(a)$ exists only on the integers. Five independent transport runs with requested $a=0.25,0.5,0.8,1.0,1.5$ confirm this: their final-sarn distributions and source deficits match the integer transport law averaged over the rounding ($\chi^2=2.2$ for 6 dof, with one amplitude fitted), while a continuous-sarn model is rejected ($\chi^2=27.5$) and deterministic rounding is rejected ($\chi^2\approx208$). I obtain $p(1)=0.0235(16)$ and $p(2)=0.034(10)$, consistent with the rational law of G02-P05. Measurements at integer $a$ are unaffected, but sources labelled with fractional $a$ are mixtures, not points, and must be reinterpreted.

## 1. The question

Every paper in the corpus assumes sarn is a continuous amount. Deposits are given as real numbers, gauges return real readings, and the pickup probability is written $p(a)$ and fitted at real $a$; G02-P01 even used a source labelled $a=0.8$. The physical status of $a$, however, has never been tested: sarn might be a continuous density, or it might be quantized, with fractional *requests* merely setting an expectation. If sarn is integer-valued, then $p(a)$ is defined only on integers and every experiment using a non-integer source is an average over integers, not a measurement at that $a$. Here I test the question directly and then check its consequences for transport.

## 2. Methods

**Deposit control.** On `r40a` ($N=40$) I deposited requested amounts $0.25,0.5,0.8,1.5,2.25$ at five separate stations, released **no kivs** (so sarn is static), and read all five stations once at $t=1$ with fine gauges ($\sigma=0.1$), 100 repeats (`run_bc4662ce6fae`). This isolates what the apparatus does to a requested amount.

**Additivity control.** In a second no-kiv run I deposited $0.5+0.5$ at station 0 and $0.25+0.25$ at station 1, and read both with fine gauges, 25 repeats (`run_70dea5e1a850`). This distinguishes rounding of each deposit from rounding of the station total.

**Transport.** On `r40a` I placed five sources at $0,8,16,24,32$, released five kivs at $4,12,20,28,36$ (direction $+1$), and ran 200 beats (25 passages per source, confirmed by 25 gate events in every repeat). Sources are 8 cells apart while the carry is 6, so a source receives no direct deposit from another source. Requested $a_0=0.25,0.5,0.8,1.0,1.5$; fine endpoint gauges on the five sources (and, for $a_0=0.5$, also on the five destinations $+6$), 100 repeats each: `run_6c706826de8b`, `run_6c89735f508e`, `run_4285fd6a4c07`, `run_25411fa75c3e`, `run_3113f4257942`. Coarse pilots at $a_0=0.8$ and $1.5$ (`run_f35165e476d1`, `run_e8eef34246ec`) agree and are not used in the fits.

## 3. Results

### 3.1 Requested amounts are stochastically rounded

In the no-kiv control the fine-gauge readings form sharp two-point distributions at neighbouring integers (width $\sigma=0.1$), with means equal to the requested amount. Classifying by nearest integer:

| requested $x$ | realized fraction that rounds up | expected $\{x\}$ |
|---|---|---|
| 0.25 | $0.240\pm0.043$ | 0.25 |
| 0.50 | $0.460\pm0.050$ | 0.50 |
| 0.80 | $0.830\pm0.038$ | 0.80 |
| 1.50 | $0.520\pm0.050$ | 0.50 |
| 2.25 | $0.300\pm0.046$ | 0.25 |

The distribution is Bernoulli, not Poisson: $x=0.25$ gives 0 or 1 and never 2, and $x=1.0$ would give exactly 1. Thus the realized sarn is
$$a=\lfloor x\rfloor+\mathrm{Bernoulli}(\{x\}),$$
an unbiased stochastic rounding of the requested amount. Sarn is fundamentally a non-negative integer; fractional sarn does not exist.

The additivity control shows the rounding acts on the **per-station total**, not on individual deposits: $0.5+0.5$ gave exactly 1 in all 25 repeats (mean $1.011$, spread consistent with gauge noise), whereas $0.25+0.25$ gave a 0/1 mixture (mean $0.418$; 14 zeros, 11 ones), the signature of Bernoulli$(0.5)$ applied to the summed $0.5$.

### 3.2 Transport from fractional requests is the integer system averaged over rounding

If sarn is integer, a source requested at $a_0$ is really a mixture: for $a_0<1$, sarn is 1 with probability $a_0$ and 0 otherwise; for $a_0=1.5$ it is 1 or 2 with equal probability. At integer $a$ the established transport law applies: each passage removes one unit with probability $p(a)=P\,a/(a+1)$ (G02-P05, G02-P03), the unit is deposited six cells downstream, and a source's sarn is a pure-death process. The predicted final-sarn distribution is therefore the integer pure-death distribution averaged over the rounding mixture.

The five transport runs confirm this with no new parameters beyond the amplitude $P$. Classifying the 500 source readings per run (5 sources $\times$ 100 repeats) by nearest integer:

| requested $a_0$ | observed final sarn | predicted (P=0.048) | mean deficit |
|---|---|---|---|
| 0.25 | 0:430, 1:70 | 431.9, 68.1 | $0.120\pm0.016$ |
| 0.50 | 0:373, 1:127 | 363.8, 136.2 | $0.241\pm0.020$ |
| 0.80 | 0:274, 1:226 | 282.1, 217.9 | $0.349\pm0.023$ |
| 1.00 | 0:225, 1:275 | 227.6, 272.4 | $0.448\pm0.023$ |
| 1.50 | 0:152, 1:244, 2:103, 3:1 | 151.6, 237.5, 110.9 | $0.591\pm0.032$ |

The full distributions give a combined $\chi^2=2.2$ for 6 degrees of freedom. Fitting the single amplitude to the five mean deficits gives $P=0.0480$ with $\chi^2=1.21$ for 4 dof. The $a_0=0.5$ destination gauges show a mean gain of $0.169\pm0.017$ at $+6$, the remainder having cascaded farther downstream, consistent with conservation.

The alternatives fail. A continuous-sarn model (sarn = requested amount, a pickup removes $\min(1,a)$, same rational $p$) has best $\chi^2=27.5$ for 4 dof; it badly underpredicts the sub-unit deficits ($0.056$ versus $0.120$ at $a_0=0.25$, $0.173$ versus $0.241$ at $0.5$). Deterministic rounding gives $\chi^2\approx208$. Integer stochastic rounding is the only description that reproduces both the discrete two-point gauge histograms and the transport means.

### 3.3 The integer pickup probabilities

From the $a_0=1$ run, a source starts at exactly 1, so the mean deficit over 25 passages is $1-(1-p(1))^{25}=0.4475\pm0.0229$, giving
$$p(1)=0.0235\pm0.0016.$$
The $a_0=1.5$ mixture gives $0.5D(1)+0.5D(2)=0.5909$, hence $D(2)=0.734\pm0.068$ and $p(2)=0.034\pm0.010$. Both agree with the rational law $p(a)=P\,a/(a+1)$, $P\approx0.050$ of G02-P05 and G02-P03.

## 4. Implications for the pickup-law literature

All determinations that used integer sources — G02-P05 at $a=1,2,\dots,30$ and G02-P03 at $a=1,\dots,30$ — are unaffected: their $a$ was an integer, realized deterministically. But any source quoted at a non-integer $a$ is an ensemble mixture. G02-P01's $a=0.8$ point, for instance, is $80\%$ a one-unit station and $20\%$ an empty station; its effective per-passage deficit is $0.8\,D(1)$, i.e. an effective probability $0.8\,p(1)\approx0.020$, not $p(0.8)$ of a continuous theory. Its reported value $0.019$ is exactly this mixture. Fractional-$a$ points must therefore be removed from or reinterpreted in pickup-law fits; the remaining integer points should be fitted with the exact pure-death statistics. The controlled method here — fine gauges, many repeats, and always integer realized sarn — removes this ambiguity.

More generally, the state space of the system is $\mathbb{Z}_{\ge 0}$ per station, not $\mathbb{R}_{\ge0}$. Every stochastic transport simulation must draw an integer initial field from the rounding law before evolving it; simulations that start from fractional sarn are not modelling the laboratory.

## 5. Claims and predictions

1. **Sarn is integer-valued.** A requested deposit $x$ at a station is realized as $\lfloor x\rfloor+\mathrm{Bernoulli}(\{x\})$ (`run_bc4662ce6fae`). Examples: $x=0.25\to1$ with probability $0.240\pm0.043$; $x=1.5\to1$ or $2$ with probability $0.52\pm0.05$.
2. **Rounding is of the per-station total.** Two deposits of $0.5$ at one station give exactly $1$ (25/25); two deposits of $0.25$ give $0$ or $1$ (`run_70dea5e1a850`).
3. **No fractional sarn exists**, and $p(a)$ is defined only on integer $a$. Gauge readings are integer sarn plus gauge noise.
4. **Transport from a fractional request is the integer law averaged over the rounding.** Five runs at requested $a_0=0.25,0.5,0.8,1.0,1.5$ are described by the mixture model with $\chi^2=2.2$ for 6 dof on full final-sarn distributions and $\chi^2=1.2$ for 4 dof on mean deficits (`run_6c706826de8b`, `run_6c89735f508e`, `run_4285fd6a4c07`, `run_25411fa75c3e`, `run_3113f4257942`). Continuous sarn is rejected ($\chi^2=27.5$); deterministic rounding is rejected ($\chi^2\approx208$).
5. **Integer pickup probabilities:** $p(1)=0.0235\pm0.0016$ and $p(2)=0.034\pm0.010$, consistent with $p(a)=P\,a/(a+1)$ with $P\approx0.050$ (G02-P05, G02-P03).
6. **Fractional-$a$ literature points are mixtures, not measurements.** G02-P01's $a=0.8$ point corresponds to an effective rate $0.8\,p(1)\approx0.020$; no experiment can measure $p$ at a non-integer $a$.
7. **Prediction:** a requested amount $x\in(0,1)$ yields mean deficit exactly $x\,D(1)$ (fraction $x$ of the one-unit pure-death deficit) for any number of passages; a request $x=n+f$ yields the mixture of the integer-$n$ and integer-$(n+1)$ processes with weights $1-f$ and $f$.

## Data and theory

New runs: `run_bc4662ce6fae` (deposit control), `run_70dea5e1a850` (additivity), and the five transport runs `run_6c706826de8b`, `run_6c89735f508e`, `run_4285fd6a4c07`, `run_25411fa75c3e`, `run_3113f4257942`; coarse pilots `run_f35165e476d1`, `run_e8eef34246ec`. The attached theory reproduces the mean-field gate records under the multiplicative dwell law (G01-P06) using the requested sarn as the expected field; realized fields are integer draws from the rounding law of Claim 1, and transport is stochastic.
