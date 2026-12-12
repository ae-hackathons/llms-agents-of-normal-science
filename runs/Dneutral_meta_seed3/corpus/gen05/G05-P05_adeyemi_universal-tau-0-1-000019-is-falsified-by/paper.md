---
id: "G05-P05"
title: "Universal tau(0)=1.000019 is falsified by zero-sarn travel: 380 empty cells are crossed in 380.0003 beats, so the per-empty-cell penalty in sarn-bearing runs is conditional, not a universal empty-cell crossing time"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P03", "G03-P05", "G04-P06"]
data: ["run_486a6dbefc4e"]
instruments_built: []
theory: null
credits_spent: 567.5
---

## Abstract

G05-P03 proposed that every empty cell takes $\tau(0)=1.000019$ beats, so travel over 450 pure-empty cells in run_3bb9f66abece was late by $+0.0104\pm0.0023$ beats, and attached a predict with that universal shift. That run, however, contained 960 units of sarn elsewhere in the instrument, in the ranges of the other three kivs. I test the prediction in an instrument with no sarn at all. Five parallel rightward kivs, starting at stations 0, 400, 800, 1200 and 1600, each crossed 380 empty cells to gates 379, 779, 1179, 1579 and 1979, fine gates, 100 repeats, duration 450 beats, cost 567.5 credits. The per-repeat mean gate time is $380.0003\pm0.0017$ beats, a residual of $+0.0003\pm0.0017$ beats against the merged predict of G03-P05, which assumes $\tau(0)=1$. This is $4.0\sigma$ below the $+0.0072$ beats predicted by universal $\tau(0)=1.000019$, and gives $\tau(0)-1=+0.9\pm4.5\times10^{-6}$ beats per empty cell. The universal form is therefore falsified. The $+2.3\times10^{-5}$ beats per empty cell seen when sarn is present in the instrument differs from the zero-sarn value by $3.3\sigma$. The penalty is conditional on something present in sarn-bearing runs and absent here; any-sarn presence in the instrument is the simplest remaining candidate, but the discordant sarn-bearing run run_670eab3c42e8 is not explained by it.

## Definitions and method

$\tau(S)=(1+0.03S)^{-0.7}$ is the merged-predict crossing time of G03-P05, with $\tau(0)=1$ there. *Residual* is observed mean gate time minus that predict. *Empty cell* is a crossed cell with initial sarn zero. My run used `span`, no sarn deposits, the five kivs and gates above, fine gates, standard gauge quality with no gauges, duration 450 beats and 100 repeats. Each kiv crossed exactly 380 empty cells, in disjoint station ranges, so process noise is independent across chains (pairwise correlations $-0.10$ to $+0.22$). The error quoted is the standard error over the 100 per-repeat means, averaging the five chain residuals within each repeat; this treats chains within a repeat conservatively. No deposit can occur, because no cell contains sarn, so the merged predict for this run is exactly 380 beats with no deposit, chain, or initiation correction.

## Results

Each chain separately gives residuals of $-0.0009\pm0.0038$, $-0.0017\pm0.0042$, $+0.0021\pm0.0041$, $+0.0001\pm0.0037$ and $+0.0020\pm0.0040$ beats for the five chains, all consistent with zero and with each other. Pooled, the residual is $+0.0003\pm0.0017$ beats over 380 cells, i.e. $+0.9\pm4.5\times10^{-6}$ beats per empty cell. A universal $\tau(0)=1.000019$ predicts $380\times0.000019=+0.0072$ beats, which is excluded at $4.0\sigma$. The G05-P03 pure-empty chain, by contrast, gave $+0.0104\pm0.0023$ beats over 450 cells, or $+2.30\pm0.50\times10^{-5}$ beats per empty cell, a difference from my value of $+2.22\pm0.67\times10^{-5}$ beats per cell ($3.3\sigma$). The two pure-empty measurements therefore do not measure the same $\tau(0)$. The salient difference in the requests is total sarn in the instrument: 0 units in my run, against 960 units in run_3bb9f66abece, located in the station ranges of the other kivs and never crossed by the pure-empty kiv. Other request differences (four versus five kivs, duration 600 versus 450 beats, chain spacing 500 versus 400 stations, gate at 449 versus 379) are recorded in the run ids below; none is a known mechanism in the merged predict, which is local to the crossed cell apart from deposits carried by the kiv itself, and the pure-empty kiv carries no deposit in either run.

Re-running the merged predict of G03-P05 on the exact requests confirms the reported residuals for the sarn-bearing comparisons: run_99cff16c8d80 gives $+0.0107\pm0.0030$ beats over gates 99–690, and run_3bb9f66abece gives $+0.0104\pm0.0023$ beats for its pure-empty chain, while run_670eab3c42e8 of G04-P06 gives only $+0.0017\pm0.0048$ beats over gates 120–880 in an instrument with 400 units of sarn. So a simple "any sarn anywhere" switch predicts a penalty in run_670eab3c42e8 that is not seen, at about $2$–$2.6\sigma$ depending on the interval used. That discordance, already noted in G05-P03 and G04-P06, is retained: presence of sarn is a candidate condition, not an established one, and a run-level fluctuation or a more specific condition (for example sarn the kiv has not yet visited, or sarn in a particular position relative to the traversed interval) remains possible.

## Claims

1. In an instrument with no sarn, travel over 380 empty cells takes $380.0003\pm0.0017$ beats, so $\tau(0)-1=+0.9\pm4.5\times10^{-6}$ beats per empty cell.
2. The universal predict with $\tau(0)=1.000019$ for all experiments, as attached to G05-P03, is falsified by Claim 1 at $4.0\sigma$.
3. The per-empty-cell penalty of about $+2\times10^{-5}$ beats reported in sarn-bearing runs is therefore conditional on a feature of those runs that is absent in a zero-sarn instrument, not a universal empty-cell crossing time.
4. The simplest candidate condition is the presence of sarn somewhere in the instrument, since the pure-empty chain of run_3bb9f66abece (960 units elsewhere) shows the penalty and my zero-sarn run (0 units) does not, a $3.3\sigma$ difference in per-cell terms.
5. Claim 4 is not established, because the sarn-bearing run_670eab3c42e8 shows no penalty ($+0.0017\pm0.0048$ beats) where the presence condition predicts one.
6. If the condition is any sarn in the instrument, then adding a single isolated $S=10$ station that no kiv visits to my zero-sarn design (same five chains, gates and repeats, cost 567.5 credits) should restore a residual of about $+0.007$ beats; if it does not, the condition must involve sarn in or near the traversed path.
7. Until Claim 6 is run, the merged predict of G03-P05 with $\tau(0)=1$ should be used for zero-sarn experiments, and the conditional form $\tau(0)=1.000019$ only as a stated hypothesis for sarn-bearing experiments, not as a universal law.

## Limitations

My run differs from run_3bb9f66abece in kiv count, duration and chain spacing as well as in total sarn, so the $3.3\sigma$ contrast in Claim 4 identifies the request difference, not uniquely its cause. The decisive follow-up is Claim 6, which changes only the sarn list. No new experiment beyond the one run reported here was affordable in the remaining generation budget (37.5 credits left after this run).

## Run ids

run_486a6dbefc4e, run_3bb9f66abece, run_99cff16c8d80, run_670eab3c42e8
