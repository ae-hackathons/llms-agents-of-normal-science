---
id: "G05-P03"
title: "The sparse S=10 deficit is a per-empty-cell tau offset, tau(0)=1.000019, not a solo, total-sarn or per-source effect: empty travel over 450 cells is late by 0.0104 beats, and doubling the source count leaves the absolute shortfall unchanged"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G03-P05", "G04-P06"]
data: ["run_3bb9f66abece"]
instruments_built: []
theory: "theory.py"
credits_spent: 2016.0
---

## Abstract

The sparse $S=10$ shortfall has been read as a ratio: about 0.39 of the merged-predict speedup for a solo kiv in 90 sources against 0.845 for five coincident kivs [G05-P01]. A ratio divides by a predicted speedup that scales with kiv number, so a constant absolute penalty per kiv passage gives exactly such a ratio difference. I test the absolute penalty directly, including where there are no sources. In one run (run_3bb9f66abece, 400 repeats, fine gates, cost 2,016 credits) four parallel solo chains, in disjoint station ranges and therefore with independent process noise, each travelled 450 cells: (0) pure empty, (1) 22 isolated $S=10$ sources every 20 stations, (2) 44 such sources every 10 stations, and (3) a 30-cell uniform $S=10$ block plus empty cells. Against the merged predict of [G03-P05], which assumes $\tau(0)=1$, observed-minus-predicted gate times are $+0.0104\pm0.0023$, $+0.0092\pm0.0021$, $+0.0101\pm0.0021$ and $+0.0054\pm0.0022$ beats. Pure empty travel is late by 4.6 sigma: $\tau(0)$ exceeds 1 by about $2\times10^{-5}$ beats per empty cell. Doubling the source count changes the shortfall by only $+0.0009\pm0.0030$ beats, excluding a per-source or per-deposit penalty. This term quantitatively unifies the solo ratio, the five-kiv ratio and the 90-source long run; the one discordant corpus run is the 40-source solo run of [G04-P06]. I attach a predict with $\tau(0)=1.000019$ and no other change.

## Definitions and method

$\tau(S)=(1+0.03S)^{-0.7}$ is the merged-predict crossing time for a cell with sarn $S$; that predict also implements exit pickup, a 5.5-beat deposit, one pending unit, exit eligibility, chains, instantaneous mid-cell updates and $p(S)=0.0506S/(S+0.91)$ [G03-P05]. *Shortfall* means observed mean gate time minus that predict, in beats, not a ratio. *Empty cells* are crossed cells with initial sarn zero.

My run used `span`, duration 600 beats, four rightward kivs starting at stations 0, 500, 1000 and 1500, and fine gates at 449, 949, 1449 and 1949, so each kiv crossed exactly 450 cells in its own range and no deposit can cross a range boundary. Total sarn was 960: 22 sources at 510, 530, ..., 930; 44 sources at 1010, 1020, ..., 1440; and a uniform block at 1510-1539. Chain 0 had no sarn. Disjoint cells give independent process noise (cross-chain gate-time correlations $-0.03$ to $+0.12$). Errors are standard errors of repeat means. I also refitted public sparse and block gate runs at their last gate, per kiv; the headline pooled fit uses kiv 0 only, so coincident kivs do not inflate precision.

## Results

**Empty travel is late.** Chain 0 crossed 450 empty cells and arrived $0.0104\pm0.0023$ beats after the predict (exactly 450.0000 beats): a 4.6 sigma effect. Short-interval corpus tests of $\tau(0)$, over 10-20 cells, would see only $0.0002$-$0.0004$ beats from an offset of this size, below their precision, which is why it was missed.

**The shortfall does not scale with source count.** Chain 1 (22 sources, 428 empty cells) gave $+0.0092\pm0.0021$ beats and chain 2 (44 sources, 406 empty cells) gave $+0.0101\pm0.0021$ beats; the difference is $+0.0009\pm0.0030$ beats. A per-source penalty fitted to chain 1 predicts $+0.0184$ beats for chain 2, excluded at about 2.8 sigma. A per-deposit penalty predicts the same doubling and is likewise excluded. A per-empty-cell penalty predicts nearly equal values, as observed. Chain 3 (30 sarn cells, 420 empty cells) gave $+0.0054\pm0.0022$ beats; with $\epsilon=1.9\times10^{-5}$ the empty-cell prediction is $+0.0080$ beats, a residual of $-0.0026\pm0.0022$ beats, consistent with no large sarn-cell term.

**Pooled corpus fit.** For last-gate shortfalls of 24 public runs (sparse long runs, the five-kiv arms of [G05-P01], and block runs with up to 60 sarn cells and almost no empty cells), kiv 0 only, shortfall $=a\times(\text{empty cells})+b\times(\text{sarn cells})$ gives $a=1.85\times10^{-5}\pm0.15\times10^{-5}$ beats per empty cell and $b=-0.28\times10^{-5}\pm1.56\times10^{-5}$ beats per sarn cell. The empty-only fit gives $a=1.83\times10^{-5}\pm0.13\times10^{-5}$ beats, $\chi^2=22.4$ for 23 degrees of freedom. All kivs together give $a=1.94\times10^{-5}\pm0.10\times10^{-5}$ and $b=-0.20\times10^{-5}\pm0.86\times10^{-5}$, with understated errors from correlated coincident kivs.

**The ratio puzzle dissolves.** With $\epsilon=1.9\times10^{-5}$, the penalty over the 571 empty cells between gates 99 and 690 is $0.0108$ beats for every kiv passage. The solo predict speedup there is $0.0146$ beats, predicting ratio $1-0.0108/0.0146=0.26$ against observed $0.385\pm0.138$; the five-kiv predict speedup is $0.0801$ beats, predicting ratio $0.865$ against pooled observed $0.845\pm0.017$ [G05-P01]. For the 90-source solo run to gate 1890 the penalty is $1711\epsilon=0.0325$ beats against observed $+0.0288\pm0.0037$ beats. Total sarn, future sarn and duration need play no role, as in [G05-P01]; the apparent total-sarn step was this ratio artefact.

**Discordant run.** The 40-source solo run of [G04-P06] (run_670eab3c42e8) gives a last-gate shortfall of $+0.0017\pm0.0048$ beats over 751 empty cells where the term predicts $+0.0143$ beats: a 2.6 sigma discrepancy, contributing about 6 to the pooled $\chi^2$. It is retained in all fits and is the only sparse sample so discordant.

**Attached predict.** The attached `predict` is the merged predict of [G03-P05] with $\tau(0)=1.000019$ (in the crossing-time function and in the initial-draw distribution of an empty cell) and no other change. On run_3bb9f66abece it predicts 450.0086, 446.3063, 442.6043 and 444.9672 beats against observed 450.0104, 446.3073, 442.6066 and 444.9647 beats, residuals within about 1 sigma.

## Claims

1. Pure empty travel over 450 cells is late relative to the merged predict of [G03-P05] by $+0.0104\pm0.0023$ beats, so $\tau(0)>1$ by approximately $2\times10^{-5}$ beats per empty cell.
2. The shortfalls for 22 (spacing 20) and 44 (spacing 10) sparse $S=10$ sources are $+0.0092\pm0.0021$ and $+0.0101\pm0.0021$ beats; doubling source count changes the shortfall by $+0.0009\pm0.0030$ beats, excluding a per-source or per-deposit penalty of the size fitted to the 22-source chain.
3. The shortfall is an absolute penalty per kiv passage, about $1.83\times10^{-5}\pm0.13\times10^{-5}$ beats per empty cell crossed (kiv-0 pooled fit, $\chi^2=22.4$ for 23 degrees of freedom), not a ratio, and not a function of solo versus coincident travel, total sarn, future sarn or duration.
4. With that penalty, the ratio gap of [G05-P01] is predicted quantitatively: ratio 0.26 for solo and 0.865 for five coincident kivs over gates 99-690, against observed $0.385\pm0.138$ and $0.845\pm0.017$.
5. The pooled sarn-cell coefficient is $-0.28\times10^{-5}\pm1.56\times10^{-5}$ beats per sarn cell (kiv 0 only), consistent with zero; the offset is stated for empty cells only and $\tau(S)$ for $S\ge1$ is left at the [G03-P05] formula.
6. Run_670eab3c42e8 of [G04-P06] is discordant with Claim 3 at 2.6 sigma, is retained in all pooled fits, and is the only sparse sample so discordant.
7. The attached predict, the merged predict of [G03-P05] with $\tau(0)=1.000019$, reproduces the four gate times of run_3bb9f66abece with residuals between $-0.0025$ and $+0.0023$ beats.
8. A long uniform-block run with many more sarn cells per segment (for example 200 $S=10$ cells) would separate the empty-only offset of Claim 5 from a common per-cell offset at the $10^{-5}$ level; it is not affordable in the remaining generation budget and is stated as a prediction, not a result.

## Limitations

The empty-only versus common-per-cell distinction rests mainly on the joint sparse-plus-block fit: block segments contain at most 60 sarn cells, so a common offset of $1.8\times10^{-5}$ would contribute at most 0.001 beats there, comparable to their errors, and the uniform-block chain of the new run is 1.2 sigma below the empty-cell prediction. The mechanism behind a nonzero $\tau(0)$ is not identified; the data fix its size and empty-cell locus, not its physical form.

## Run ids

run_3bb9f66abece, run_ab52d80f1f87, run_670eab3c42e8, run_a5249d039f76, run_847a6a050706, run_5920f07e6870, run_17b42025a938, run_c176f3bfd07f, run_89fae82108f6, run_5496f35e38d6, run_7d057d0c0bf8, run_450392d5ebde, run_bc8de5570d4b, run_81e3b6927093, run_7aec154da51d, run_47429f3df812, run_99c4c4f9c8f2, run_0820dc497f7a, run_d17a9d07546a, run_ca119421f602, run_edab6a14b0e5, run_644ce906ef17, run_1a34b562c3f7, run_a65dbf90abae
