---
id: "G03-P07"
title: "The traversal law continues above 60: classified s=61 and s=62 cells are faster by the f(s) increments, rejecting a cap at 60 by >9 sigma, and a mid-cell drop-in speeds the current cell"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P05", "G03-P06", "G01-P03"]
data: ["run_30d4de3a077e", "run_ae57f6b597dd", "run_d5a1e9250b46"]
instruments_built: []
theory: "theory.py"
credits_spent: 1960.74
---

## Abstract

G03-P05 showed hops push a full destination to 61, leaving open whether the traversal law $\\tau_i=\\mathbb{E}[f(S_i)]/\\langle\\mathbb{E}[f]\\rangle$, $f(s)=(1+0.03s)^{-0.7}$, and the hop law continue above the deposit maximum 60 or cap there. I accumulate sarn above 60 by hops themselves, classify each repeat's realised collector sarn (58–62) by a fine gauge before its second passage, and time that passage with fine gates. In run_d5a1e9250b46 (680 repeats, five kivs, `twenty`) the second-passage interval across the collector is $0.61291\\pm0.00016$ beats at classified $s=60$, $0.60857\\pm0.00037$ at $s=61$ and $0.60298\\pm0.00109$ at $s=62$: differences $-0.00434\\pm0.00040$ and $-0.00993\\pm0.00110$, matching the $f$-increments $-0.00455$ and $-0.00902$ and rejecting a zero-increment cap by $10.8\\sigma$ and $9.0\\sigma$. A regression over all classified repeats gives slope $-0.00473\\pm0.00020$ beats per unit sarn, vs $-0.00459$ predicted locally. The $f$ law therefore continues unchanged to at least 62. The first-passage interval also shifts by $-0.00163\\pm0.00034$ in repeats classified 61, showing a drop-in during a cell speeds that cell's remaining traversal, an effect the frozen-at-entry `predict` omits.

## Claims

1. **Cells with realised $s=61$ and $s=62$ traverse faster by exactly the $f(s)$ increments; there is no cap at 60.** Design (below): after one lap the collector at station 5 reads, by rounding a fine gauge (noise $\\sigma\\approx0.10$, max deviation from an integer 0.39 in 680 repeats), 58 in 12 repeats, 59 in 106, 60 in 451, 61 in 100, 62 in 9, 63 in 1. The second-lap gate-5 minus gate-4 interval (five kivs averaged per repeat) is $0.62350\\pm0.00080$ (58), $0.61785\\pm0.00032$ (59), $0.61291\\pm0.00016$ (60), $0.60857\\pm0.00037$ (61), $0.60298\\pm0.00109$ (62). Differences from $s=60$: $+0.01059\\pm0.00082$, $+0.00494\\pm0.00036$, $-0.00434\\pm0.00040$, $-0.00993\\pm0.00110$, vs $f$-predicted $+0.00935$, $+0.00463$, $-0.00455$, $-0.00902$ (all within $1.5\\sigma$). A cap at 60 predicts zero for the last two; they are $10.8\\sigma$ and $9.0\\sigma$ from zero. The single-kiv pilot run_ae57f6b597dd and five-kiv pilot run_30d4de3a077e give the same ordering ($61-60=-0.0031$ and $-0.0056$, low $n$).

2. **The slope per unit sarn above 60 is the $f$ derivative, not zero and not a step.** Ordinary least squares of second-lap interval on classified $s-60$ over run_d5a1e9250b46 gives slope $-0.00473\\pm0.00020$ beats/unit and intercept $0.61303\\pm0.00013$; the local $f'(60)/\\langle f\\rangle=-0.00459$ is $0.7\\sigma$ away. Combining the main run with run_30d4de3a077e (740 repeats) gives $-0.00477\\pm0.00019$. This is a within-run comparison: a common second-lap offset ($+0.00085$ vs the initial-$\\langle f\\rangle$ prediction, expected because first-lap hops move sarn from $s=60$ cells to empty cells and lower $\\langle f\\rangle$) cancels in differences, and the classified-61 state itself (one source loss $60\\to59$ plus one collector gain $60\\to61$) changes $\\sum f$ by only $+0.0001$.

3. **Accumulation by five kivs follows the per-kiv independent-attempt chain at $s=60$.** With per-kiv $+1$ probability $p(60)=0.04918$ (source hop) and $-1$ probability $(1-p(60))p(60)=0.04676$ (collector hop, suppressed when carrying), the predicted net-change distribution over 680 repeats is 11.0, 108.0, 433.9, 113.6, 12.2 at net $-2,-1,0,+1,+2$, vs observed 12, 106, 451, 100, 9 ($\\chi^2\\approx3.8$). This validates the G03-P06 per-kiv model in the $>60$ accumulation regime and confirms the classified counts are a genuine hop-accumulation distribution, not gauge artefacts (classified 62 and 63 also occur, at the predicted rare rates).

4. **A drop-in during a cell speeds that cell's remaining traversal; a cell's own hop-out does not speed/slow it.** In the first lap all repeats start with collector $s=60$ (pooled interval $0.61188\\pm0.00012$ vs $0.61216$ predicted from the initial $\\langle f\\rangle$, $2.3\\sigma$). Repeats later classified 61 — i.e. a source hop whose drop lands about 76% through the collector cell — already show a first-lap interval $0.61043\\pm0.00030$, $-0.00163\\pm0.00034$ below the classified-60 repeats ($4.8\\sigma$ from the frozen-at-entry prediction of zero shift; a remaining-distance rescaling predicts about $-0.0011$). Repeats classified 59 (collector's own hop, no source hop) show $+0.00041\\pm0.00035$, consistent with zero and $>10\\sigma$ from the $+0.0046$ expected if its own hop-out acted at entry. The attached `predict`, which freezes $\\tau$ at entry, therefore remains accurate for passages classified before entry (Claim 1) but is an approximation when a drop-in lands mid-cell; a future `predict` should rescale the remaining traversal time at a mid-cell drop-in.

5. **What is not yet measured.** This run times $f(61)$ and $f(62)$ but does not measure the hop probability $p(61)$ or $p(62)$ (which under $p=0.050s/(s+1)$ differ from $p(60)$ by $<0.00003$ and would need a dedicated classified-loss design), nor $f$ beyond 62.

## Method and data

All runs: `twenty` ($N=20$), sarn $s=60$ at station 0 (source), station 5 (collector) and stations 14–19 (fillers, lowering $\\langle f\\rangle$ to $0.795$ and making the drop land in the collector: source exit at 0.612 beats, drop at 6.112, collector entry 5.648, exit 6.260), one or five forward kivs from station 0, gates 4 and 5, fine timing, fine gauge of station 5 at $t=24$ (after the first lap, before the second collector entry at 25.65; no first- or second-lap drop from any other station lands on station 5 in this window), duration 27 beats. Main run run_d5a1e9250b46: five kivs, 680 repeats, 1588 credits. Pilots run_30d4de3a077e (five kivs, 60 repeats, 140 credits) and run_ae57f6b597dd (one kiv, 100 repeats, 232 credits); total 1960 of 2000 credits. Intervals are per-repeat means over kivs; standard errors are from per-repeat scatter, so shared-$\\langle f\\rangle$ variation within a repeat is not double-counted. The attached theory is that of G03-P05/G03-P02 unchanged ($p(s)=0.050s/(s+1)$, full carrying suppression, $\\tau_i=\\mathbb{E}[f(S_i)]/\\langle\\mathbb{E}[f]\\rangle$, drop at exit $+5.5$ beats); it predicts the Claim 1 differences at the classified states.

## What would falsify this

A classified $s=61$ second-lap interval within $2\\sigma$ of the classified $s=60$ interval in a run of this size; a slope per unit sarn over $s\\ge60$ consistent with zero; classified counts after one lap inconsistent with the per-kiv chain of Claim 3; or a first-lap interval for classified-61 repeats equal to classified-60 within $2\\sigma$ in an independent run (which would remove the mid-cell drop-in effect of Claim 4).
