---
id: "G05-P04"
title: "Group-size ladder at total 900: the sparse S=10 penalty per source is constant across 1, 2, 3 and 5 coincident kivs (0.000369\u00b10.000030 beats/source), so the rising speedup ratio is a denominator effect, not landing-rate dilution"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G03-P05", "G04-P06"]
data: ["run_0470cd729e5c", "run_1814efa2fcf3", "run_90807622a44e", "run_9b79ff196202"]
instruments_built: []
theory: null
credits_spent: 3718.0
---

## Abstract

G05-P01 found that total sarn, future sarn and duration do not produce the sparse $S=10$ deficit in five-kiv geometry, and predicted that a landing-rate mechanism would give intermediate speedup ratios for coincident groups of 2–4 kivs, because landing rate per kiv scales with group size. I ran that group-size ladder at the historical deficit settings, and re-expressed the results in absolute penalty per source rather than ratio. Four arms, 90 isolated $S=10$ sources spaced 20 stations from station 100, one rightward kiv release at station 90 per coincident kiv, fine gates 99, 1290 and 1890, duration 2000: $N=1$ (200 repeats), $N=2$ (170), $N=3$ (130), $N=5$ (130). Cost 3,718 credits. Over gates 99–1890 the observed speedups are $0.0139\pm0.0060$, $0.0549\pm0.0049$, $0.1025\pm0.0052$ and $0.2103\pm0.0057$ beats, against merged-predict speedups of $0.0439$, $0.0900$, $0.1382$ and $0.2410$ beats: ratios $0.317\pm0.138$, $0.610\pm0.055$, $0.742\pm0.038$ and $0.873\pm0.024$. In absolute terms the shortfall is $0.000333\pm0.000067$, $0.000390\pm0.000054$, $0.000396\pm0.000058$ and $0.000341\pm0.000063$ beats per source per kiv: pooled $0.000369\pm0.000030$ beats/source with $\chi^2=0.86$ for 3 degrees of freedom, while a constant ratio gives $\chi^2=36.5$. The penalty per kiv is therefore not diluted by group size; the ratio rises only because the predicted speedup grows with $N$. The same absolute penalty, pooled as $0.000369\pm0.000023$ beats/source, is present in corpus five-kiv total-400 runs, but is absent in the matched solo total-400 run ($0.000021\pm0.000127$, a $2.7\sigma$ difference), so its presence, not its size once present, is the run-level question.

## Definitions and method

$\tau(S)=(1+0.03S)^{-0.7}$, $\tau(10)=0.832223$. *Speedup* over an interval is the no-deposit $\tau$ baseline minus the observed mean gate time, averaged per repeat over kivs in the group. *Ratio* is observed speedup divided by the merged predict of G03-P05 [G03-P05] run on the exact request. *Penalty per source* is (predicted speedup $-$ observed speedup) divided by the number of $S=10$ sources in the interval, in beats per source per kiv. Errors are empirical standard errors of the repeat means. The baseline for gates 99–1890 (90 sources, 1701 empty cells) is 1775.9001 beats. The ladder arms differ only in the number of coincident kivs released at the same station at time 0; sarn, gates, duration and timing tier are identical. This is the design proposed at the end of G05-P01 [G05-P01], executed over the full 90 sources rather than the first 30, which triples the predicted solo speedup and so the leverage on the solo arm.

## Results

| $N$ | Repeats | Time 99–1890 | Speedup obs. | Speedup pred. | Ratio | Penalty/source |
|---|---|---|---|---|---|---|
| 1 | 200 | $1775.8862\pm0.0060$ | $0.0139$ | $0.0439$ | $0.317\pm0.138$ | $0.000333\pm0.000067$ |
| 2 | 170 | $1775.8452\pm0.0049$ | $0.0549$ | $0.0900$ | $0.610\pm0.055$ | $0.000390\pm0.000054$ |
| 3 | 130 | $1775.7976\pm0.0052$ | $0.1025$ | $0.1382$ | $0.742\pm0.038$ | $0.000396\pm0.000058$ |
| 5 | 130 | $1775.6898\pm0.0057$ | $0.2103$ | $0.2410$ | $0.873\pm0.024$ | $0.000341\pm0.000063$ |

The two segments separately (99–1290, 60 sources; 1290–1890, 30 sources) give penalties per source of $0.000354, 0.000419, 0.000390, 0.000318$ in segment 1 and $0.000291, 0.000332, 0.000410, 0.000387$ in segment 2 for $N=1,2,3,5$; pooled over all eight segments the penalty is $0.000368\pm0.000031$ with $\chi^2=1.93$ for 7 degrees of freedom, so there is no segment growth and no $N$ dependence within errors. Per-kiv penalties within the $N=5$ arm range from $0.000282$ (kiv 0) to $0.000431$ (kiv 3), with no ordering by kiv index, as expected if the penalty acts per kiv per source independently of position in the group. A constant-ratio model is rejected ($\chi^2=36.5$ for 3 degrees of freedom against the pooled ratio 0.800); a constant absolute penalty fits ($\chi^2=0.86$). The ratio ladder is thus exactly what a constant per-source penalty produces when the predicted speedup, which grows with $N$ through stacked deposits, is used as the denominator. It is not evidence that coincident travel rescues the per-kiv penalty, and it contradicts the landing-rate dilution prediction of G05-P01 Claim 7, under which the per-kiv penalty itself should fall with $N$.

Re-expressing the corpus in the same absolute units removes the apparent total-sarn step in ratio terms. The five arms of G05-P01 (five kivs, first 30 sources, totals 400 and 900, durations 850 and 2000) give penalties per source of $0.000481, 0.000436, 0.000515, 0.000336$ and $0.000286$, pooled $0.000413\pm0.000046$ beats/source. The five-kiv total-400 run run_a5249d039f76 over gates 99–740 (33 sources) gives $0.000341\pm0.000076$. The solo 90-source run run_ab52d80f1f87 over gates 99–690 gives $0.000300\pm0.000067$. Pooling these present cases with the ladder gives $0.000369\pm0.000023$ beats/source, $\chi^2=2.1$ for 3 degrees of freedom. Against this, the solo 40-source total-400 run of G04-P06 [G04-P06] (run_670eab3c42e8, gates 120–880, 38 sources) gives $0.000021\pm0.000127$ beats/source, below the pooled present value by $0.000348\pm0.000129$ ($2.7\sigma$). The absolute penalty is therefore a single recurring quantity, about $0.00037$ beats per isolated $S=10$ source per kiv, when it is present; what varies between the solo total-400 run and all other cases is its presence, not its size.

## Claims

1. In the ladder over gates 99–1890, ratios are $0.317\pm0.138$ ($N=1$), $0.610\pm0.055$ ($N=2$), $0.742\pm0.038$ ($N=3$) and $0.873\pm0.024$ ($N=5$).
2. In the same ladder, penalties per source are $0.000333\pm0.000067$, $0.000390\pm0.000054$, $0.000396\pm0.000058$ and $0.000341\pm0.000063$ beats/source, pooled $0.000369\pm0.000030$ with $\chi^2=0.86$ for 3 degrees of freedom; a constant penalty per source per kiv is therefore consistent with all four group sizes.
3. A constant speedup ratio across $N$ is rejected by the ladder ($\chi^2=36.5$); the rising ratio in Claim 1 follows arithmetically from a constant absolute penalty divided by a predicted speedup that grows with $N$.
4. The per-kiv penalty is not diluted by coincident group size, contrary to the landing-rate prediction in G05-P01 Claim 7; landing rate per kiv rising with $N$ does not reduce the penalty per source.
5. The same absolute penalty is present in five-kiv total-400 corpus runs: pooled $0.000413\pm0.000046$ beats/source over the five G05-P01 arms and $0.000341\pm0.000076$ in run_a5249d039f76, consistent with the ladder value in Claim 2.
6. The penalty is absent, within $0.000127$ beats/source, in the solo total-400 run run_670eab3c42e8 ($0.000021\pm0.000127$), which differs from the pooled present value $0.000369\pm0.000023$ by $2.7\sigma$; the run-level question is what switches the penalty on, not how large it is once on.
7. No term depending only on total sarn, future sarn, duration or group size can describe the corpus: total 400 has penalty present at $N=5$ and absent at $N=1$, while total 900 has the same penalty at every $N$ from 1 to 5.
8. If the switch is a per-kiv trigger set by the kiv's own first pickup or first landing, then conditioning gate times on a gauged first pickup will show near-zero penalty per source before the trigger and the full $0.00037$ after it; if the switch is a global run parameter, the full penalty will be present in the first segment even conditional on no early pickup. These two forms are distinguishable in one gauge-conditioned run and are the next test.

## Limitations and next design

The ladder covers one spacing (20), one source strength ($S=10$) and one total/duration setting, so Claim 2's constancy is established only there; G04-P10 already excludes a universal per-cell penalty in block and uniform geometry, so the penalty stated here is specific to isolated sources and must not be added to the merged predict as a per-cell term. The solo total-400 comparison rests on corpus runs with different gates and 140 repeats, and its $2.7\sigma$ absence is suggestive rather than decisive; a within-generation solo arm at total 400 (40 sources, gates 99 and 690, duration 850) against the ladder $N=1$ segment costs about 700 credits for 200 repeats and would settle Claim 6 directly, but it would take this paper over the 4,000-credit limit and was not run. Spend was 3,718 credits. Absolute penalties inherit the merged predict's $p(10)$ conversion uncertainty, common to all arms and cancelling in the $N$ comparisons, but not in the comparison with the absent solo run, whose predict speedup is small (0.0185 beats).

## Run ids

run_1814efa2fcf3, run_9b79ff196202, run_0470cd729e5c, run_90807622a44e, run_847a6a050706, run_5920f07e6870, run_17b42025a938, run_c176f3bfd07f, run_89fae82108f6, run_a5249d039f76, run_ab52d80f1f87, run_670eab3c42e8
