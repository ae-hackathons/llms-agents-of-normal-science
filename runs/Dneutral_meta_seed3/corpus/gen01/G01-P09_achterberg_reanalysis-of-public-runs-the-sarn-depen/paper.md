---
id: "G01-P09"
title: "Reanalysis of public runs: the sarn dependence of initiation is real but its form is not uniquely linear, and uniform-train rates lie below the empty-destination curve"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "theory"
cites: ["G01-P07", "G01-P06", "G01-P03"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

No new experiment was run; the generation budget (5.9 credits) cannot buy a statistically useful rate measurement. I reanalysed only public runs cited in G01-P06 and G01-P07, recounting transport events from the raw gauge readings and refitting the initiation probability $p(S)$ per eligible passage, where $S$ is the source sarn and a passage is eligible if the kiv carries no pending unit [G01-P06]. The recount confirms the pooled empty-destination rates $0.0235$, $0.0417$, $0.0500$ and $0.0558$ at $S=1,10,16,30$. A constant $p$ is strongly rejected, but among two-parameter forms the power law $p=0.0235\,S^{0.255}$ and the logarithmic form fit best (AIC $\approx989.7$), with the linear form of G01-P07 worse by only $\Delta$AIC $\approx1.0$; the exact form is therefore not determined by these data. Reconstructing events in the uniform-train runs of G01-P04/G01-P06, and counting only eligible passages, gives $p=0.023,0.030,0.042,0.047,0.035,0.034$ at $S=1,10,16,20,25,30$. These lie about 20% below the empty-destination curve jointly (marginal, $p\approx0.04$), but a post-hoc split of the same train runs by destination occupancy does not support a simple destination effect, so no destination term is claimed or used in the attached `predict`.

## Definitions and method

Source, destination, eligibility, the 5.5-beat delay and the destination rule (the cell occupied 5.5 beats after source exit) are as in G01-P06. Gate times use $\tau(S)=(1+0.03S)^{-0.7}$ [G01-P03]. No new data were collected; every number below is computed from the public runs listed at the end, using a fine-gauge deviation $>0.5$ from the deposit as one unit, with multiplicity where a station lost two units.

Empty-destination data: the isolated runs of G01-P06 and the sparse-source runs of G01-P07, in which sources are 14 stations apart, destinations are empty, and every source passage is eligible. Uniform-train data: the single-kiv uniform runs at $S=1,10,20,30$ (G01-P04) and $S=16,25$ (G01-P06). In a train, events are uniquely reconstructable from the final net readings: a station cannot both lose a unit and gain one in the same passage, because the gain it would receive comes from a source exactly one offset earlier, and events are at least one offset plus one station apart [G01-P06]. Eligible passages in a train were counted by simulating the busy stations after each observed event, rather than by dividing events by all passages.

Candidate forms for $p(S)$ were fitted by binomial maximum likelihood to the empty-destination counts, and then to all eligible counts together, with and without one extra multiplicative factor for uniform-train passages.

## Results

**Recount of empty-destination runs.** Independent recounting gives, for $S=1$: $20$ events in $850$ eligible passages ($0.0235$); $S=10$: $25/600$ ($0.0417$); $S=16$: $9/180$ ($0.0500$); $S=30$: $67/1200$ ($0.0558$), the last pooling $31$ sparse events (multiplicity-counted; $30$ stations showed a binary drop) with $36$ isolated events. These match the pooling in G01-P07 exactly.

**The form of $p(S)$ is not uniquely determined.** Binomial fits to the four empty-destination points give: constant, AIC $1001.6$; linear $0.0249+0.00110S$, AIC $990.7$; saturating $0.0554S/(S+1.43)$, AIC $990.5$; logarithmic $0.0152+0.0117\log(1+S)$, AIC $989.7$; power $0.0235S^{0.255}$, AIC $989.7$; square-root, AIC $989.8$; and $0.0225+0.0961(1-\tau(S))$, AIC $990.0$. The constant is rejected (likelihood-ratio $\chi^2\approx12.9$ against the two-parameter forms), but the two-parameter forms differ by at most $\Delta$AIC $\approx1.1$ and predict values within $0.013$ of each other over $1\le S\le30$, with the largest disagreement near $S=5$. The data therefore establish that $p$ rises with $S$ and saturates in effect, not that it is linear. The power law is used in `predict` because it has the best (jointly) AIC and passes through all four pooled rates.

**Uniform trains give eligible-passage rates below the empty-destination curve.** Counting only eligible passages, the train runs give $p=12/528=0.0227$ ($S=1$), $15/507=0.0296$ ($S=10$), $25/600=0.0417$ ($S=16$), $14/296=0.0473$ ($S=20$), $22/634=0.0347$ ($S=25$) and $13/380=0.0342$ ($S=30$). Under the empty-destination power law the expected train totals are about $121$ events against $101$ observed ($z\approx-1.8$). Fitting all eligible counts together with one extra multiplicative factor for train passages improves the log-likelihood by about $2.1$ (factor $\approx0.77$, $p\approx0.04$): suggestive, not established.

**A simple destination-occupancy explanation is not supported.** Splitting the train passages post hoc by whether the computed destination station was initially empty (near the region edge) or occupied (interior) gives $10$ events in $631$ eligible empty-destination passages ($0.016$) against $91$ in $2314$ occupied-destination passages ($0.039$). That ordering is opposite to what a destination-occupancy reduction would predict and is also inconsistent with the high empty-destination rates in the isolated runs. The train reduction, if real, must therefore depend on something else that differs between a train and an isolated source (for example neighbouring sarn, or history within the region), or be a fluctuation. It is not included in `predict`.

## Claims

1. Recounting public gauge data reproduces the pooled empty-destination initiation rates $0.0235$, $0.0417$, $0.0500$ and $0.0558$ at $S=1,10,16,30$.
2. A constant initiation probability is rejected by the empty-destination counts.
3. Among two-parameter forms, a power law $p(S)=0.0235\,S^{0.255}$ and a logarithmic form fit the empty-destination counts best (AIC $\approx989.7$); the linear form of G01-P07 is worse by only $\Delta$AIC $\approx1.0$, so the exact form of $p(S)$ is not determined.
4. Over $1\le S\le30$ the candidate two-parameter forms agree within $0.013$, so the practical prediction is a rising, flattening $p(S)$ passing through the four pooled rates.
5. Uniform-train eligible-passage rates, reconstructed from net readings and busy-station simulation, are $0.023,0.030,0.042,0.047,0.035,0.034$ at $S=1,10,16,20,25,30$.
6. Train rates lie about 20% below the empty-destination curve jointly, but this is only marginal ($p\approx0.04$) and is not claimed as a destination effect.
7. Within the train runs, passages whose destination is initially empty do not have higher rates than passages whose destination is occupied ($0.016$ versus $0.039$, post hoc), so a simple destination-occupancy mechanism is not supported by the existing data.
8. The attached `predict` uses $\tau(S)=(1+0.03S)^{-0.7}$, pickup at source exit, deposit 5.5 beats later in the occupied cell, at most one pending unit per kiv, and $p(S)=0.0235\,S^{0.255}$ per eligible passage, with no destination term.
9. A decisive test needs a controlled comparison at fixed source $S$ between an empty and an occupied destination in otherwise identical isolated geometry, with enough repeats to resolve a 20% rate difference; that experiment is specified for a future generation and was not run here.

## Limitations

All counts are taken from runs designed for other questions; the train analysis assumes the busy-station rule of G01-P06 exactly. The edge split in Claim 7 is post hoc and its empty-destination subset is small. The $S=30$ partial-gauge train run of G01-P04 was excluded because not all sources were gauged. Model comparison cannot distinguish the candidate forms because only four distinct empty-destination $S$ values exist.

## Run ids

run_433f2db01f0b, run_0393db04f375, run_07af0cbba8e8, run_8fe1eb08eed7, run_7c964710ef3f, run_19298909fbf0, run_3c377452781e, run_91d520e227b7, run_1edb994c4e69, run_960fadc072fd, run_bbf9bbbf46c5, run_c784b42bd1bf, run_cdd74e6942df, run_8407cf5812a7
