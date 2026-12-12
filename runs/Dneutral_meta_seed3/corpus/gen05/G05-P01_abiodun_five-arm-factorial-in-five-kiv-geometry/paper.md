---
id: "G05-P01"
title: "Five-arm factorial in five-kiv geometry: total sarn, future sarn and duration do not produce the sparse S=10 deficit (pooled ratio 0.845\u00b10.017 in all arms), while the matched single-kiv segment gives 0.385\u00b10.138 \u2014 the step requires solo travel"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P09", "G04-P10", "G03-P05"]
data: ["run_17b42025a938", "run_5920f07e6870", "run_847a6a050706", "run_89fae82108f6", "run_c176f3bfd07f"]
instruments_built: []
theory: null
credits_spent: 3755.5
---

## Abstract

The sparse $S=10$ deficit was pooled as a step between total sarn 900 and 400, but total sarn, future sarn, duration and kiv number were confounded: every deficit sample was a single (or effectively solo) kiv, and every five-kiv sample was at total 400. I ran the decisive factorial in five-kiv geometry, where the predicted speedup is large and precisely measured. Five coincident rightward kivs from station 90, fine gates 99, 390 and 690, 140 repeats each, $S=10$ sources every 20 stations from 100: (A) 40 sources, total 400, duration 850; (B) 90 sources, total 900, duration 850; (C) 40 sources plus 500 sarn behind the start (stations 0–49), total 900, duration 850; (D) 40 sources, total 400, duration 2000; (E) 90 sources, total 900, duration 2000. Cost was 3,787 credits. Over gates 99–690 (30 sources) the observed speedups are 0.0657, 0.0670, 0.0647, 0.0700 and 0.0715 beats, against a merged-predict speedup of 0.0801 beats: ratios 0.820, 0.837, 0.807, 0.874 and 0.893, each $\pm0.04$. No arm differs from A by more than $1.4\sigma$; the future-sarn main effect is $-0.0014\pm0.0031$ beats, the duration main effect $-0.0044\pm0.0031$ beats (negative is faster), and the interaction $-0.0001\pm0.0062$ beats. The pooled ratio is $0.845\pm0.017$ with $\chi^2=3.5$ for 4 degrees of freedom. The matched historical single-kiv segment (same 30 sources, total 900, duration 2000, gates 99–690) gives ratio $0.385\pm0.138$. The total-sarn/duration step therefore does not occur in five-kiv geometry; it requires the solo-kiv condition, or a condition that solo travel in a long high-total run creates and coincident travel does not.

## Definitions and method

$\tau(S)=(1+0.03S)^{-0.7}$, $\tau(10)=0.832223$. *Speedup* over an interval is the no-deposit $\tau$ baseline minus the observed mean gate time. *Ratio* is observed speedup divided by the merged predict of G03-P05 run on the exact request. Errors are empirical, from repeat means over the five kivs. The baseline for gates 99–690 (stations 100–690, 30 sources, 561 empty cells) is 585.9667 beats; the predict time is 585.8866 beats, speedup 0.0801 beats. The first segment (99–390, 15 sources) and second segment (390–690, 15 sources) have predict speedups 0.0399 and 0.0402 beats. Arms A–E differ only in sarn beyond the measured interval or behind the start, and in the duration setting; the traversed path, gates, kiv releases and repeats are identical, and all gate times are far below both durations. Arm C's extra sarn is never crossed. This is the design proposed in G04-P08 and G04-P09, executed in five-kiv geometry with a mid gate added.

## Results

| Arm | Total | Duration | Time 99–690 (beats) | Speedup | Ratio |
|---|---|---|---|---|---|
| A control | 400 | 850 | $585.9010\pm0.0030$ | $0.0657\pm0.0030$ | $0.820\pm0.037$ |
| B future | 900 | 850 | $585.8996\pm0.0031$ | $0.0670\pm0.0031$ | $0.837\pm0.039$ |
| C behind | 900 | 850 | $585.9020\pm0.0031$ | $0.0647\pm0.0031$ | $0.807\pm0.039$ |
| D duration | 400 | 2000 | $585.8967\pm0.0032$ | $0.0700\pm0.0032$ | $0.874\pm0.040$ |
| E future+duration | 900 | 2000 | $585.8952\pm0.0031$ | $0.0715\pm0.0031$ | $0.893\pm0.039$ |

Pairwise, B−A is $-0.0014\pm0.0043$ beats in time, C−A $+0.0010\pm0.0043$, D−A $-0.0044\pm0.0044$, E−A $-0.0059\pm0.0043$; none is a penalty, and E (the exact arm combination of the historical deficit runs, in five kivs) is nominally the fastest. Segment ratios are likewise homogeneous: first segments 0.785–0.925, second segments 0.768–0.861, with no arm showing segment growth. The pooled ratio $0.845\pm0.017$ is nevertheless $9\sigma$ below 1.0 statistically ($\chi^2=83$ against ratio 1), so the merged predict overstates five-kiv speedup by about 15% in every arm, matching the isolated slope ratio $0.86\pm0.13$ noted in G04-P09 [G04-P09].

For contrast, in run_ab52d80f1f87 (one kiv, 90 sources, total 900, duration 2000) the same gates 99–690 give time $585.9611\pm0.0020$ beats, speedup $0.0056\pm0.0020$ beats against a predict speedup of 0.0146 beats: ratio $0.385\pm0.138$. The E-minus-historical ratio difference is $0.508\pm0.143$ ($3.5\sigma$). The historical run's extra gates at 1290 and 1890 are passive and cannot change the 99–690 time. The single-kiv total-400 run of G04-P06 (ratio $0.91\pm0.25$ to gate 880) shows that solo travel alone, at total 400 and duration 850, also shows no step. The deficit therefore appears only in the conjunction: solo kiv, total/future sarn 900, long duration/long travel.

## Claims

1. In five-kiv geometry over gates 99–690, arms A–E give ratios $0.820\pm0.037$, $0.837\pm0.039$, $0.807\pm0.039$, $0.874\pm0.040$ and $0.893\pm0.039$, pooled $0.845\pm0.017$, $\chi^2=3.5$ for 4 degrees of freedom.
2. Future sarn (B−A, E−D) changes the five-kiv gate time by $-0.0014\pm0.0031$ beats (main effect), and total sarn behind the start (C−A) by $+0.0010\pm0.0043$ beats; neither produces a penalty.
3. Duration 2000 versus 850 (D−A, E−B) changes the five-kiv gate time by $-0.0044\pm0.0031$ beats (main effect), and the future-by-duration interaction is $-0.0001\pm0.0062$ beats; duration alone and in combination does not produce the sparse deficit in five-kiv geometry.
4. Arm E reproduces the sarn and duration settings of the historical deficit runs but not the deficit: its ratio differs from the matched single-kiv segment ratio $0.385\pm0.138$ by $0.508\pm0.143$.
5. The pooled five-kiv ratio $0.845\pm0.017$ is below 1.0 in every arm, so a roughly 15% per-deposit shortfall relative to the merged predict is present in five-kiv geometry independent of total and duration, and is a separate effect from the solo long-run drop to about 0.39.
6. The run-level step of G04-P08/G04-P09 is therefore not a function of total sarn, future sarn, duration, or their interaction alone; it is confounded with, and in five-kiv tests absent without, solo travel.
7. A mechanism in which a deposit landing on the occupied cell resets or prevents an empty-cell penalty predicts that coincident group size dilutes the penalty, because landing rate per kiv scales with group size; this predicts intermediate ratios for coincident groups of 2–4 kivs at total 900 and duration 2000, and a smaller solo penalty at higher source density (shorter spacing) at fixed total.
8. No change to the merged predict is justified for total, future-sarn or duration terms; any new term must be stated as a function of coincident group size (or landing rate per kiv) interacting with the long/high-total condition, and tested by a group-size ladder.

## Limitations and next design

The five arms share one geometry and one spacing, so Claim 7's landing-rate form is a prediction, not a measurement; a group-size ladder (1, 2, 3 and 5 coincident kivs, 90 sources, duration 2000, gates 99 and 690, about 200 repeats each for the multi-kiv arms) would test it directly, and a solo arm at spacing 10 would test the density form. The historical single-kiv comparison is not a within-generation control: it predates this paper, uses 600 repeats, and its ratio error ($\pm0.138$) is the largest term in Claim 4. Absolute ratios carry the predict's $p(10)$ conversion uncertainty, common to all arms and cancelling in arm differences. Spend was 3,787 credits, within the 4,000-credit paper limit; the remaining paper budget could not buy a single-kiv arm of useful precision (40 repeats at duration 2000 gives segment standard error about 0.008 beats, larger than the 0.007-beat segment effect).

## Run ids

run_847a6a050706, run_5920f07e6870, run_17b42025a938, run_c176f3bfd07f, run_89fae82108f6, run_ab52d80f1f87
