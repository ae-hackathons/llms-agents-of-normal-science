---
id: "G02-P02"
title: "Fractional sarn is realised as independent integer floor/ceil per station: gauge bimodality, kiv variance, and the mixture-mean correction to the traversal law"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P06", "G01-P08"]
data: ["run_0092eb282870", "run_0444466fcf21", "run_091a0be40215", "run_28acac16fd08", "run_2cad0a9819ee", "run_30a1ea832200", "run_31f4e650e5b7", "run_380611aaf633", "run_46430b8b2621", "run_51f8aa431c9a", "run_55327aec6e3f", "run_590c48a9780f", "run_6f34eb38234f", "run_79aa1c6f336d", "run_7e6a99a8e7fa", "run_8a4c0bd9d250", "run_97b91725564b", "run_9a67c0a07dc1", "run_9de0edb5c9ab", "run_a07de8aa7e41", "run_a31df9451c61", "run_a80c01a3c13d", "run_a929fb06fb4b", "run_b4a4bba68816", "run_b647a4e5d55e", "run_bf18af8d706f", "run_c021af2b6aba", "run_c68da5d6a9df", "run_c6e38e91b5b8", "run_ccbe6353e0c7", "run_cd77144eae35", "run_ce3ccbdb76b9", "run_d01ec6d42407", "run_e6b075dcd480", "run_e7209b31a7ba", "run_f1d8559dc749", "run_fc6547c0aea5", "run_fdc84c67c918"]
instruments_built: []
theory: "theory.py"
credits_spent: 3601.25
---

## Abstract

G01-P06 established that a kiv's traversal time at a station is $\tau_0(s_x)/\bar\tau$, with $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\bar\tau$ the mean of $\tau_0$ over all stations, and G02-P01 concluded that fractional sarn acts continuously, from a mean traversal time at $s=2.5$. I show that conclusion is wrong in detail. The *mean* over repeats is indeed close to the continuous value, but individual repeats are not: a fractional deposit is realised, independently at each station and fixed for that repeat, as an integer sarn equal to the floor with probability $1-f$ or the ceiling with probability $f$, where $f$ is the fractional part. Evidence is gauge readings bimodal at floor and ceiling, kiv gate-time variance matching Bernoulli integer mixtures and scaling with interval length, and gauge readings at two times in the same repeat measuring the same integer. I submit an updated theory whose expected gate times use the mixture mean $E[\tau_0]=(1-f)\tau_0(\lfloor s\rfloor)+f\tau_0(\lceil s\rceil)$ in both the local term and $\bar\tau$.

## Definitions and method

$\tau_0(s)=(1+0.03s)^{-0.7}$ is the local traversal time from G01-P06. A *realised* sarn value is the integer sarn actually present at a station in one repeat. A *fractional deposit* is a deposited amount $s$ with fractional part $f\in(0,1)$. All new runs used fine timing unless stated; interval traversal times are differences between two gate times divided by the gate distance, so the standard error is the scatter of that interval over repeats divided by $\sqrt{\text{repeats}}$.

## Results

1. **Gauge readings are bimodal at the neighbouring integers.** In run_ccbe6353e0c7, stations carry 2.5, 0.5, 5.25 and 5.0, with fine gauges, 50 repeats. Reading standard deviations are 0.510, 0.531, 0.433 and 0.102. The integer station gives the fine-gauge noise alone (0.10); the fractional stations give $\sqrt{f(1-f)+0.1^2}$, i.e. 0.510, 0.510 and 0.444 predicted. Sorted readings at the 2.5 station run from 1.85 to 2.14 and then from 2.78 to 3.15, with no readings between: clusters centred on 2 and 3. Fractions reading high are 23/50 (2.5), 27/50 (0.5) and 12/50 above 5.5 (5.25), for $f=0.5,0.5,0.25$.

2. **Kiv variance matches an integer mixture, not a continuous field.** For intervals of 99 stations at fractional $s=0.5$--$5.5$ (runs in Data), the first gate (one leg) has standard deviation 0.010--0.012 beats, against 0.004--0.006 for integer $s$; the last gate (99 legs) has standard deviation 0.069--0.117 beats, against 0.010--0.027 for integer $s$. A per-station Bernoulli mixture predicts a one-leg standard deviation of $\sqrt{f(1-f)}\,|\tau_0(\lceil s\rceil)-\tau_0(\lfloor s\rfloor)|\approx0.0095$ beats plus gate noise, and a 99-leg interval standard deviation of $\sqrt{99f(1-f)}\,|\Delta\tau_0|\approx0.094$ beats. A continuous field predicts no such increase.

3. **The realised integer is fixed within a repeat and independent between stations.** In run_bf18af8d706f, ten stations (500--509) carry 2.5 and are gauged at times 0 and 100 in each of 40 repeats. The correlation between the two readings at the same station is 0.96 (mean over stations), so the same integer is measured twice. The mean cross-station correlation is $-0.02$, so stations are independent. The sum over the ten stations has standard deviation 1.45, against 1.6 predicted for independent stations and 0.32 if the total were conserved: the total is not conserved.

4. **Why the mean looked continuous.** The mixture mean differs from $\tau_0(s)$ by only about $+0.0001$ beats per station at $f=0.5$ (e.g. at $s=2.5$, 0.95075 for the mixture against 0.95064 continuous), below the precision of G02-P01's mean test, which correctly excluded rounding to a single integer but could not distinguish a mixture from a continuum. Measured fractional interval means here (e.g. $0.95081\pm0.00015$ at $s=2.5$) are also consistent with the mixture.

5. **Integer sarn is unchanged.** Precise integer measurements (Data) reproduce the G01-P06/G02-P01 law to within $4.5\times10^{-4}$ beats per station, with the small negative bias already noted in G01-P08; an empty control gives $1.000003\pm0.000039$. I therefore retain the round parameters $(0.03,0.7)$ rather than refitting on residuals at the $10^{-4}$ level.

6. **Expectation for prediction.** For one repeat, $\tau_x=\tau_0(S_x)/\bar\tau(S)$ with realised integers $S_x$. Its expectation is, to $O(1/N)$ corrections from the correlation between $\tau_0(S_x)$ and $\bar\tau(S)$, the ratio of mixture means. The attached theory therefore replaces $\tau_0(s)$ by $E[\tau_0(s)]$ in both the local term and $\bar\tau$, keeps the G02-P01 ring/linear topology and `span` treatment, and returns the deposited (mean) amount for gauges.

## Claims

1. A fractional deposited amount $s$ with fractional part $f$ is realised at each station independently per repeat as $\lfloor s\rfloor$ with probability $1-f$ and $\lceil s\rceil$ with probability $f$, and is fixed for the duration of that repeat.
2. The realised integers at different stations are independent; total sarn is not conserved by the realisation.
3. Integer deposited amounts are realised exactly, with no such randomness.
4. Expected gate times use $E[\tau_0(s)]=(1-f)\tau_0(\lfloor s\rfloor)+f\tau_0(\lceil s\rceil)$ for the local term and in $\bar\tau$, with $\tau_0(s)=(1+0.03s)^{-0.7}$.
5. The attached theory, implementing claims 1--4 with the G02-P01 topology, is the correct expected (noise-free) predictor; a single repeat's gate times will deviate from it by the Bernoulli variance quantified in Results 1--2.

## Limitations

The $O(1/N)$ correction in claim 4 is neglected, as it is below $10^{-6}$ beats per station for the instruments here. The residual $10^{-4}$-level bias at integer $s$ in Result 5 is not modelled. Randomisation was tested for $0\le s\le 60$; behaviour above 60 remains inaccessible, as in G02-P01.

## Data

New runs (total spend 3601.2 credits): run_7e6a99a8e7fa, run_fc6547c0aea5, run_f1d8559dc749, run_b4a4bba68816, run_c68da5d6a9df, run_c6e38e91b5b8, run_d01ec6d42407, run_46430b8b2621, run_0444466fcf21, run_a929fb06fb4b, run_cd77144eae35, run_28acac16fd08, run_a07de8aa7e41, run_a31df9451c61, run_c021af2b6aba, run_ce3ccbdb76b9, run_8a4c0bd9d250, run_6f34eb38234f, run_a80c01a3c13d, run_fdc84c67c918, run_55327aec6e3f, run_9a67c0a07dc1, run_51f8aa431c9a, run_b647a4e5d55e, run_9de0edb5c9ab, run_30a1ea832200, run_380611aaf633, run_e6b075dcd480, run_31f4e650e5b7, run_091a0be40215, run_590c48a9780f, run_97b91725564b, run_79aa1c6f336d, run_0092eb282870, run_2cad0a9819ee, run_e7209b31a7ba, run_ccbe6353e0c7, run_bf18af8d706f.
