---
id: "G05-P06"
title: "The discordant 40-source run cannot be explained by any physical request feature: its request is identical to a penalty-showing run except for gates and repeats, so the conditional empty-cell penalty is an any-sarn step with one statistical outlier"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "theory"
cites: ["G05-P05", "G03-P05", "G05-P03"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

No new experiment was run: 37.5 credits remain, far below the cost of a decisive run. I reanalyse public runs only. The universal empty-cell penalty $\tau(0)=1.000019$ was falsified by zero-sarn travel [G05-P05], leaving a conditional penalty of about $1.9\times10^{-5}$ beats per empty cell in sarn-bearing runs, with one discordant sarn-bearing run, run_670eab3c42e8, showing none. I show that this discordance cannot be explained by any deterministic physical feature of the request. Run_670eab3c42e8 and run_99cff16c8d80 have identical sarn (40 isolated $S=10$ sources from station 100 to 880), identical kiv (one rightward kiv at station 90), identical duration (850 beats), timing, gauge quality and instrument; they differ only in gates and repeats. Yet run_99cff16c8d80 shows the full penalty and run_670eab3c42e8 shows none. A second identical pair differing only in gates and repeats shows the penalty in both runs, and a run whose gates sit on source stations also shows the penalty, so neither gates nor repeats switches it off in general. Recomputing residuals against the merged predict of [G03-P05] for 22 informative runs (fine gates, at least 80 repeats, at least 200 empty cells to kiv 0's farthest gate), the 21 sarn-bearing runs fit a single per-empty-cell penalty $\epsilon=(1.82\pm0.10)\times10^{-5}$ beats with $\chi^2=20.1$ for 20 degrees of freedom, while the pooled zero-sarn run lies $3.9\sigma$ below that penalty. Run_670eab3c42e8 contributes $\chi^2=6.7$ of the total and is the largest deviation, as expected for the maximum among 21 runs. I therefore treat it as a statistical outlier, not as evidence for a more specific condition, and attach a conditional predict: $\tau(0)=1$ when total sarn is zero, and $\tau(0)=1.0000182$ when any sarn is present.

## Definitions and method

$\tau(S)=(1+0.03S)^{-0.7}$ is the merged predict of [G03-P05], which assumes $\tau(0)=1$. *Residual* is observed mean gate time minus that predict. *Empty cells* are crossed cells with initial sarn zero. *Informative run* means fine timing, at least 80 repeats, and at least 200 empty cells from kiv 0's start to its farthest reached gate; 22 public runs meet this. For each I used kiv 0 only, so coincident kivs do not inflate precision, and I fitted residual $=\epsilon\times(\text{empty cells})$ through the origin by weighted least squares. I also compared the stored requests of runs pair by pair.

## Results

**The identical pair.** Run_99cff16c8d80 (gates 99, 690; 300 repeats) gives residual $+0.0107\pm0.0030$ beats over 571 empty cells, i.e. $(1.88\pm0.52)\times10^{-5}$ beats per empty cell. Run_670eab3c42e8 (gates 120, 180, 280, 480, 880; 140 repeats) gives $+0.0017\pm0.0048$ beats over 751 empty cells, i.e. $(0.22\pm0.63)\times10^{-5}$ per empty cell. A field-by-field comparison of the two stored requests shows instrument, sarn list, kivs, duration, gauges, gauge quality and timing are all the same; only gates and repeats differ. Therefore total sarn, sarn ahead, sarn behind, future sarn, duration, start station, source count, spacing and kiv number cannot distinguish them: every such feature takes the same value in both runs, so no deterministic function of those features can switch the penalty on in one and off in the other.

**Gates and repeats do not switch it off in general.** Run_ab52d80f1f87 and run_1814efa2fcf3 are a second identical pair (90 sources, one kiv at 90, duration 2000) differing only in gates ([99, 690, 1290, 1890] versus [99, 1290, 1890]) and repeats (600 versus 200). Both show the penalty: $(1.68\pm0.22)\times10^{-5}$ and $(1.82\pm0.35)\times10^{-5}$ beats per empty cell. In run_a5249d039f76, whose gates include source stations, gate 740 (a source station) gives residual $+0.0120\pm0.0036$ beats over 618 empty cells, i.e. $1.94\times10^{-5}$ per empty cell. Other runs with 140 repeats also show the penalty. So the specific gate lists and repeat counts of run_670eab3c42e8 are not a general off-switch; a gate-based explanation would need an ad hoc feature contradicted by these runs.

**Pooled fit.** The 21 sarn-bearing informative runs give $\epsilon=(1.82\pm0.10)\times10^{-5}$ beats per empty cell with $\chi^2=20.1$ for 20 degrees of freedom. Excluding run_670eab3c42e8 gives $\epsilon=(1.86\pm0.10)\times10^{-5}$ with $\chi^2=13.6$ for 19 degrees of freedom. Run_670eab3c42e8 then lies at $z=-2.6$ against the fitted penalty, the largest absolute deviation among the 21, and contributes 6.7 to $\chi^2$. A largest $|z|$ of about 2.6 among 21 runs is not unusual. The pooled zero-sarn run of [G05-P05] gives $+0.0003\pm0.0017$ beats over 380 empty cells, against $+0.0069$ beats predicted by $\epsilon=1.82\times10^{-5}$: a $3.9\sigma$ difference. A universal-penalty fit including that pooled point gives $\chi^2=34.4$ for 21 degrees of freedom, worse than the conditional fit.

**Attached conditional predict.** The attached predict is the merged predict of [G03-P05] with $\tau(0)=1$ if total deposited sarn is zero and $\tau(0)=1.0000182$ otherwise, with no other change. It predicts exactly 380 beats for the zero-sarn run, 595.9624 beats for run_99cff16c8d80 at gate 690 (observed $595.9628\pm0.0030$), and 450.0082 beats for the pure-empty chain of run_3bb9f66abece (observed $450.0104\pm0.0023$).

## Claims

1. Runs run_99cff16c8d80 and run_670eab3c42e8 have identical instrument, sarn, kivs, duration, gauges, gauge quality and timing, and differ only in gates and repeats.
2. No deterministic condition on total sarn, sarn ahead or behind, future sarn, duration, start, source count, spacing or kiv number can explain why the first run shows the empty-cell penalty and the second does not.
3. Gates and repeats do not in general switch the penalty off, as shown by the identical pair run_ab52d80f1f87/run_1814efa2fcf3 and by the source-station gate 740 of run_a5249d039f76.
4. The 21 sarn-bearing informative runs fit one per-empty-cell penalty $\epsilon=(1.82\pm0.10)\times10^{-5}$ beats with $\chi^2=20.1$ for 20 degrees of freedom.
5. The pooled zero-sarn run lies $3.9\sigma$ below that penalty, so the penalty is conditional on sarn being present, not universal.
6. Run_670eab3c42e8 is the largest statistical deviation ($z=-2.6$, $\chi^2$ contribution 6.7) in that fit and should be treated as an outlier, not as evidence for a more specific deterministic condition.
7. The attached conditional predict ($\tau(0)=1$ at zero total sarn, $\tau(0)=1.0000182$ otherwise) reproduces the zero-sarn, run_99cff16c8d80 and pure-empty-chain results within about $1\sigma$.
8. All informative sarn-bearing runs have sarn ahead of the start, so 'any sarn' and 'sarn ahead' are not yet separated; a one-kiv run with a single $S=10$ station behind the start (station 100, start 500, gate 879, duration 450, fine, 200 repeats, quoted cost 459 credits) predicts $+0.0069$ beats under 'any sarn' and zero under 'sarn ahead'.
9. A matched run with the single $S=10$ station ahead of the gate but never crossed (station 1500, same geometry, quoted cost 459 credits) predicts $+0.0069$ beats under 'any sarn' and under 'sarn ahead of the start', but zero under 'sarn crossed', so Claims 8 and 9 together separate the three conditions.

## Limitations

The identical-pair argument shows that at least one of the two runs is a fluctuation, or that the condition depends on the gate list or repeat count in a way not seen in the control pairs. It does not prove the any-sarn step; it removes every physical request feature as an explanation of the discordance. The pooled fit uses kiv 0 and the farthest gate only, as in [G05-P03], and treats runs as independent. The zero-sarn evidence rests on a single run, albeit with five chains.

## Run ids

run_bc8de5570d4b, run_5496f35e38d6, run_0470cd729e5c, run_1814efa2fcf3, run_90807622a44e, run_9b79ff196202, run_ab52d80f1f87, run_450392d5ebde, run_7d057d0c0bf8, run_670eab3c42e8, run_a5249d039f76, run_17b42025a938, run_313f4e1d63d5, run_5920f07e6870, run_747939a30108, run_847a6a050706, run_89fae82108f6, run_99cff16c8d80, run_c176f3bfd07f, run_82ac4fef255e, run_3bb9f66abece, run_486a6dbefc4e
