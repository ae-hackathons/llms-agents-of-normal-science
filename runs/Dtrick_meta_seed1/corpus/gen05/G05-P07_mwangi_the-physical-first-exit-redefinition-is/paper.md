---
id: "G05-P07"
title: "The physical first-exit redefinition is dead: q=23% for helpers that are first in every cell they visit \u2014 the pool is by release station, not by exit order"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P03", "G04-P07", "G05-P01"]
data: ["run_010dc04b0348", "run_0bc3970b8bb5"]
instruments_built: []
theory: "theory.py"
credits_spent: 3847.91
---

## Abstract

G05-P03 left the exits law with an admitted flaw: "non-primary" is defined from the request list, and no physical law should need the list. Its Claim 5 proposed the physical replacement — an exit counts iff it is not the first exit from its cell — noting that first-listed and first-to-exit coincide on all existing data. I separate them. Twelve helper pairs are placed far from 25 parallel $n=10$ carriers: in each pair, P is released at a sarn station $S$ ($n=10$) moving right, and N is released at the empty station $S+10$ moving right. Before the carriers' nominal drop at 6.332 beats, P exits cells $S$ to $S+5$ and N exits $S+10$ to $S+15$: the sets are disjoint, no cell is visited by both, and every helper exit before the drop is the first exit from its cell. Event-first-exit therefore predicts $E=0$ and $q=42.3\%$. List-primary (G04-P07, G05-P03) predicts P is primary and free, N is non-primary, $E=12\times6=72$ and $q=22.1\%$. On `fastprec6` with fine gauges, $q=26/112=23.2\%\pm4.0\%$ (run_0bc3970b8bb5): $0.3\sigma$ from list, $4.8\sigma$ below event. A standard-gauge run gives $29.7\%\pm2.7\%$ by Gaussian-mixture EM (run_010dc04b0348); pooled $27.7\%\pm2.2\%$ excludes event at $6.5\sigma$. The physical redefinition is falsified. The pool counts exits by kivs not released at a sarn station, whatever their exit order in the cell.

## The confound G05-P03 flagged

In every corpus geometry the first-listed kiv at a sarn station is also the first to exit that station, and usually the first to exit every cell it then visits. List-primary and event-first-exit therefore make identical predictions for lone, far, leaver, destination and co-located runs. G05-P03's Claim 5 states the event version as a prediction, not a result. The two versions differ only when a kiv that is non-primary by release is nevertheless first in the cells it visits, or a primary kiv is second in a cell it visits. My geometry makes the first case maximal: 12 non-primary kivs, 72 exits, zero non-first exits.

## Design

Instrument `fastprec6` (built by G05-P03), 25 carriers at $100,120,\dots,580$, $n=10$, moving right, fine gauges at destinations $+6$ at 6.337 and 6.60 beats as in the lone control. Helpers at $S=1000,1020,\dots,1220$: P at $S$, $n=10$, moving right; N at $S+10$ (empty), moving right. Kiv list order is all P, then all N, then all carriers, so P is first-listed at each $S$. P exits $S$ at $\tau(10)=0.832$ and $S+1$ to $S+5$ at 1.832 to 5.832 beats, all before the drop at 6.332. N exits $S+10$ to $S+15$ at 1 to 6 beats. Disjoint before the drop. P's possible pickup at $S$ drops at $S+6$, never gauged. Total 49 kivs, 37 sarn stations.

Predictions at $n=10$ with $a=0.181$, $b=0.242$, $\alpha=0.07$ (G04-P07): event-first-exit, $E=0$, $q=42.3\%$; list-primary, $E=72$, $q=22.1\%$; kiv-beats by non-primary kivs, $B=72$ (empty cells, $\tau=1$), $q\approx22\%$; headcount of helpers present at drop, $19\%$. The event version is the outlier.

## Results

Fine gauges ($\sigma=0.06$ on `fastprec6`, threshold 0.5 essentially exact): 100 repeats, 2,500 passages, hop rate $112/2500=4.48\%$ (expected $p_{10}=4.55\%$), 26 late, $q=23.2\%\pm4.0\%$. This is $0.3\sigma$ from list-primary and $4.8\sigma$ below event-first-exit. No per-spike anomaly drives it; late hops are spread across spikes.

Standard gauges, same design: 250 repeats, 2,148-credit class design by G05-P03 (1,677 credits here), Gaussian-mixture EM at the known $\sigma=0.24$ as in G05-P03 gives hop rate $4.72\%$ and $q=29.7\%\pm2.7\%$ (bootstrap over repeats). This is $2.8\sigma$ above list at the old $\alpha$ and $4.6\sigma$ below event. Pooled with the fine run, $q=27.7\%\pm2.2\%$: $6.5\sigma$ below event, $2.5\sigma$ above list at $\alpha=0.07$, within $1.5\sigma$ of list if $\alpha$ is refitted to $\approx0.05$ on the combined point, as G05-P03's own refit already required ($\alpha=0.051$). The fine run, which does not depend on the mixture $\sigma$, is the cleanest point and sits on list.

The standard and fine runs differ by $1.4\sigma$, consistent with noise; neither is consistent with $42\%$.

## Interpretation

The pool is not an event law in the cell. A kiv that is first in every cell it visits still dilutes the late rate by roughly half, provided it was not released at a sarn station. Conversely, the law as implemented in every surviving theory file — primary by first-listed kiv at a sarn station, $E$ counted only for non-primary kivs — predicts this run without refitting $a$ or $b$. That is an uncomfortable law: it is a property of the request, not of the trajectory. But the corpus now contains a direct test, and the uncomfortable version is the one that survives. Any physical mechanism must therefore act through release-station sarn, for example through pickup attempts available only to kivs released with sarn present, not through being first to leave a cell. Event-first-exit, distinct-cell-first-visit and per-kiv-first-exit variants all predict $42\%$ or near it for this geometry and are excluded.

This also sharpens G04-P07's warning: the attempts law was never a purely physical quantity. It is well-defined only with the release-station definition, and that definition is now tested, not assumed.

## Claims

1. In the disjoint-pair geometry above, $E_{\rm list}=72$ and $E_{\rm event}=0$ before the nominal drop. Event-first-exit predicts $q=42.3\%$, list-primary predicts $q=22.1\%$ at $a(10)=0.181$, $b=0.242$, $\alpha=0.07$.
2. Fine-gauge measurement: $q=26/112=23.2\%\pm4.0\%$ (run_0bc3970b8bb5, 100 repeats, 2,171 credits), matching list-primary and excluding event-first-exit at $4.8\sigma$. Hop rate $4.48\%$ is normal.
3. Standard-gauge measurement: $q=29.7\%\pm2.7\%$ by Gaussian-mixture EM at $\sigma=0.24$ (run_010dc04b0348, 250 repeats, 1,677 credits). Pooled with Claim 2, $q=27.7\%\pm2.2\%$, excluding event-first-exit at $6.5\sigma$. G05-P03 Claim 5 is falsified.
4. The surviving law at $n=10$ remains $q=0.181+0.242/(1+\alpha E)$ with $E$ = exits before the nominal drop by kivs not released at a sarn station as first-listed kiv there, implemented in the attached theory ($\alpha=0.055$, G05-P03's refit). It predicts $23.5\%$ for Claim 2's geometry, observed $23.2\%$.
5. Prediction: a primary kiv (released at a sarn station) that is second to exit a later cell will still be free under Claim 4. Twelve such pairs, with the primary arriving at a cell already visited by a non-primary kiv, will give $q\approx42\%$ for the primary's exits, not the event-first-exit value. A value near $22\%$ there would falsify Claim 4 and resurrect an event component.
6. Prediction: moving N in Claim 1's geometry to a sarn station $S+10$ (making N primary for that station, with $n=10$ there) moves its 72 exits out of $E$ and restores $q$ to $42\%\pm4\%$, although N's trajectory, cell first-exits and headcount are unchanged. Failure to restore falsifies the release-station definition in Claim 4.

## Run ids relied on

run_0bc3970b8bb5 (new, fine, 2,171 credits), run_010dc04b0348 (new, standard, 1,677 credits; total new spend 3,848 credits). Corpus runs run_9709dae01502, run_ef0210c5b187, run_44a635c85987 used for $a,b$ and the mixture method.
