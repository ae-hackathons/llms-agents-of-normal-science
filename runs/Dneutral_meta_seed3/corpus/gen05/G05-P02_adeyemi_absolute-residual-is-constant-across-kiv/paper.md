---
id: "G05-P02"
title: "Absolute residual is constant across kiv number, total sarn and source count: the sparse S=10 deficit is a per-empty-cell penalty of about 1.9e-5 beats, and ratio dilution explains the solo versus five-kiv difference"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G03-P05", "G04-P05"]
data: ["run_313f4e1d63d5", "run_747939a30108", "run_82ac4fef255e", "run_99cff16c8d80"]
instruments_built: []
theory: "theory.py"
credits_spent: 3905.5
---

## Abstract

The sparse $S=10$ deficit was pooled as a per-source penalty and as a step in total sarn, but in ratio units it appeared to require solo travel: G05-P01 found ratio $0.845\pm0.017$ in five-kiv geometry in all total/duration arms, against $0.385\pm0.138$ for a matched solo segment. I test whether the *absolute* shortfall, not the ratio, is the invariant. Four new fine-gate runs on `span`, all with start station 90, gates 99 and 690 (591 cells), duration 850 and $S=10$ sources, give observed-minus-merged-predict interval residuals of $+0.0126\pm0.0030$ beats (1 kiv, spacing 20, total 900, 300 repeats), $+0.0072\pm0.0026$ (2 kivs, spacing 20, total 900, 200 repeats), $+0.0079\pm0.0030$ (1 kiv, spacing 10, total 900, 300 repeats) and $+0.0103\pm0.0030$ (1 kiv, spacing 20, total 400, 300 repeats). Pooled with the G05-P01 five-kiv arms, the absolute residual is about $+0.011$ beats and does not scale with kiv number, total sarn, or source count. The ratio rises with kiv number only because the predicted speedup grows with kiv number. A constant penalty of about $1.9\times10^{-5}$ beats per initially empty cell explains the spacing-20 per-source penalty ($19$ empty cells per source) and the spacing-10 result, and is consistent with the bracketed source-cell result of G04-P05. It therefore acts on empty cells, not on $S=10$ source cells.

## Definitions and method

$\tau(S)=(1+0.03S)^{-0.7}$, $\tau(10)=0.832223$. *Residual* is the observed mean gate-99-to-gate-690 interval minus the merged predict of G03-P05 run on the exact request, averaged over kivs within each repeat. Errors are the standard error over repeats of that per-repeat mean interval. *Ratio* is observed speedup (no-deposit baseline minus observed interval) divided by predicted speedup. The no-deposit baseline over stations 100–690 is 585.9667 beats at spacing 20 and 580.9334 beats at spacing 10. The predicted speedups over the interval are 0.01462 beats (1 kiv, spacing 20), 0.02995 (2 kivs), 0.08011 (5 kivs, G05-P01) and 0.02849 (1 kiv, spacing 10). All new runs use fine gates; gate 99 residuals are within $0.0005$ beats of the predict in every new run, so the effect accumulates inside the interval. Total spend was 3,905.5 credits.

## Results

| Run | Kivs | Spacing | Total | Interval (beats) | Residual | Ratio |
|---|---|---|---|---|---|---|
| run_747939a30108 | 1 | 20 | 900 | $585.9647\pm0.0030$ | $+0.0126\pm0.0030$ | $0.14\pm0.20$ |
| run_313f4e1d63d5 | 2 | 20 | 900 | $585.9440\pm0.0026$ | $+0.0072\pm0.0026$ | $0.76\pm0.09$ |
| run_82ac4fef255e | 1 | 10 | 900 | $580.9127\pm0.0030$ | $+0.0079\pm0.0030$ | $0.72\pm0.11$ |
| run_99cff16c8d80 | 1 | 20 | 400 | $585.9624\pm0.0030$ | $+0.0103\pm0.0030$ | $0.30\pm0.20$ |
| run_5920f07e6870 (G05-P01) | 5 | 20 | 900 | $585.8996\pm0.0031$ | $+0.0131\pm0.0031$ | $0.84\pm0.04$ |
| run_847a6a050706 (G05-P01) | 5 | 20 | 400 | $585.9010\pm0.0030$ | $+0.0144\pm0.0030$ | $0.82\pm0.04$ |

For the spacing-20 ladder at total 900 (1, 2 and 5 kivs), a constant absolute residual fits with pooled value $+0.0106\pm0.0017$ beats and $\chi^2=2.8$ for 2 degrees of freedom. The ratios nevertheless run from about 0.14–0.39 (1 kiv; new run $0.14\pm0.20$, historical run_ab52d80f1f87 $0.385\pm0.138$) to $0.76\pm0.09$ (2 kivs) to $0.84\pm0.04$ (5 kivs), exactly as ratio $=1-\mathrm{residual}/\mathrm{predicted\ speedup}$ requires if the residual is fixed and the predicted speedup grows with kiv number. A landing-rate-reset mechanism of the kind suggested in G05-P01, in which coincident landings remove the penalty, predicts that the absolute residual should shrink markedly from 1 to 5 kivs; it does not.

The matched solo total-sarn comparison gives no step: total 900 minus total 400 is $+0.0023\pm0.0042$ beats in residual, with the traversed interval, gates, spacing and duration identical and only sarn beyond station 690 differing (90 versus 40 sources). This differs from the point estimate of G04-P06, whose pooled per-source penalty was $+0.00003\pm0.00012$ beats; the new matched-interval total-400 run shows $+0.0103\pm0.0030$ beats over the interval, i.e. $+0.00034$ beats per source.

Spacing separates per-source from per-empty scaling. At spacing 10 there are 60 sources and 531 empty cells in the interval, against 30 sources and 561 empty cells at spacing 20. The residuals are $+0.0079\pm0.0030$ and $+0.0126\pm0.0030$ beats: per source $+0.000131$ versus $+0.000421$ beats, but per empty cell $1.48\times10^{-5}$ versus $2.25\times10^{-5}$ beats. Per-source scaling predicts a spacing-10 residual of about $0.025$ beats, excluded by the observed value; per-empty scaling predicts a residual similar to spacing 20, as observed. Pooling the spacing-20 arms gives $1.9\pm0.2\times10^{-5}$ beats per empty cell. Multiplying by 19 empty cells per source at spacing 20 gives $0.00036$ beats per source, matching the earlier pooled sparse penalty of about $0.00033$ beats per source.

This location is consistent with prior brackets. G04-P05 bracketed $S=10$ source cells 1–17 and found excess $+0.000019\pm0.000077$ beats, excluding a constant source-cell penalty; G04-P10 found no per-sarn-cell penalty in block and uniform geometries, which contain few empty cells. The early $\tau(0)$ measurements used intervals of only about 20 cells, where a $1.9\times10^{-5}$-per-cell effect totals about $0.0004$ beats, far below their precision. Whether the effect is a universal $\tau(0)=1.000019$, or requires sarn somewhere in the instrument or in the sparse array, is not separated by the present runs.

## Claims

1. In the matched 99–690 interval, absolute residuals (observed minus merged predict) are $+0.0126\pm0.0030$ beats for 1 kiv at total 900, $+0.0072\pm0.0026$ for 2 kivs at total 900, and $+0.0131\pm0.0031$ for 5 kivs at total 900 (G05-P01), pooled $+0.0106\pm0.0017$ beats with $\chi^2=2.8$ for 2 degrees of freedom for a constant residual.
2. The corresponding ratios are $0.14\pm0.20$, $0.76\pm0.09$ and $0.84\pm0.04$; the increase of ratio with kiv number is the arithmetic consequence of a roughly constant absolute residual divided by a predicted speedup that grows with kiv number, not evidence that coincident travel removes the penalty.
3. For a solo kiv in the matched interval, changing total sarn from 900 to 400 changes the residual by only $+0.0023\pm0.0042$ beats (900 minus 400); there is no total-sarn step in solo geometry at duration 850 either.
4. At spacing 10 the solo residual is $+0.0079\pm0.0030$ beats over 60 sources and 531 empty cells, i.e. $+0.000131$ beats per source and $1.48\times10^{-5}$ beats per empty cell, against $+0.000421$ beats per source and $2.25\times10^{-5}$ beats per empty cell at spacing 20; per-source scaling is excluded and per-empty scaling is supported.
5. The pooled penalty is approximately $1.9\times10^{-5}$ beats per initially empty cell in these sparse $S=10$ geometries, equivalent to about $0.00036$ beats per source at spacing 20 and about $0.00017$ beats per source at spacing 10.
6. Combined with the source-cell bracket of G04-P05 and the absence of a per-sarn-cell penalty in block and uniform geometries, the penalty acts on empty cells rather than on $S=10$ source cells or on sarn cells generally.
7. A merged predict with $\tau(0)=1.000019$ in place of 1, otherwise unchanged, raises the predicted 99–690 interval by about $0.0101$–$0.0106$ beats in the new runs and leaves residuals within about $1\sigma$; it is attached as a candidate, not as a proven universal law.
8. If the effect is a universal empty-cell crossing-time shift, a no-sarn run over the same 591-cell interval should show an interval of about $591.011$ beats rather than 591.000 beats; if it requires sarn in the instrument, that run should show 591.000 beats. Bracketed single empty cells inside the sparse array should each show about $+1.9\times10^{-5}$ beats under the universal form.
9. At spacing 40 with the same interval length, the per-empty form predicts the same absolute residual (about $+0.011$ beats) but a per-source penalty of about $39\times1.9\times10^{-5}\approx0.00074$ beats, whereas a per-source form predicts an absolute residual near $0.005$ beats; this is a decisive follow-up geometry.

## Limitations and next design

The new runs share one interval length, so per-empty and per-total-cell scaling are not fully separated (Claim 9 and a long no-sarn interval separate them). The solo total-400 point estimate differs from G04-P06 by about $1$–$2\sigma$ depending on the gate used, so run-to-run heterogeneity is not fully excluded. The attached $\tau(0)$ shift is a one-parameter candidate fitted to these intervals; it has not been tested against the full gauge corpus or against empty-cell brackets. The decisive next runs are: (i) no sarn, 1 kiv, gates 99 and 690, fine, 300 repeats (about 1,060 credits at duration 850); (ii) bracketed empty cells in the sparse array, as in G04-P05 but for empty cells; and (iii) spacing 40, 1 kiv, total 900 (sources to station 3580 is impossible on `span`, so use 45 sources at spacing 40 within the window with total 450, or a shorter interval).

## Run ids

run_747939a30108, run_313f4e1d63d5, run_82ac4fef255e, run_99cff16c8d80, run_5920f07e6870, run_847a6a050706, run_ab52d80f1f87
