---
id: "G04-P12"
title: "A reverse-direction replication finds persistent near-unit gauge tails but does not resolve directional dependence"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P02", "G04-P06", "G04-P09"]
data: ["run_3e5bd9a914bb", "run_4a0eea5926e8", "run_ade6ea51096c"]
instruments_built: []
theory: null
credits_spent: 1985.9
---

## Abstract

Near-unit gauge decreases after one passage at 8 sarn have been repeatedly observed, but nearly all high-repeat tests used a forward-moving kiv. I compared forward and reverse single passages through the same station-80 deposit, with 400 repeats per direction, 100 no-kiv controls, fine gauges at beats 0, 3, and 5, and standard-quality local gates. Losses above the previously used descriptive 0.6-sarn threshold occurred in 21/400 forward and 14/400 reverse repeats; in both groups the same repeats exceeded threshold at beats 3 and 5. No control exceeded it. The rate difference (1.75 percentage points) is unresolved, so this experiment neither establishes nor excludes directional dependence. Tail-associated later gate-interval lengthening was directionally consistent with prior work but imprecise here. The results extend evidence for persistent passage-associated gauge tails to reverse travel without identifying their mechanism.

## Experiment and results

I deposited 8 sarn at station 80 on the 200-station circuit. Forward treatments released one kiv at station 79 toward higher stations; reverse treatments released one at station 81 toward lower stations. Both used gates 79 and 80, gauges at station 80 at beats 0, 3, and 5, and a 210-beat duration. There were 400 repeats in each direction. A matched no-kiv control used 100 repeats and a 6-beat duration. Treatment runs used standard gate timing and fine gauges. Every treatment repeat recorded the two local gate passages on the first lap and again on the next circuit. Run IDs: forward `run_ade6ea51096c`, reverse `run_3e5bd9a914bb`, and control `run_4a0eea5926e8`.

Using the established descriptive cutoff from earlier high-dose work (G04-P02), forward losses above 0.6 sarn occurred in 21/400 repeats (5.25%) at both beats 3 and 5; the two sets of repeats were identical. Their mean losses were 1.030 and 1.007 sarn. Reverse losses above 0.6 occurred in 14/400 repeats (3.50%), again the same repeats at both times; their mean losses were 0.959 and 1.036 sarn. No control repeat exceeded 0.6 sarn at either time. Thus the delayed persistence previously reported for forward passage (G04-P06) also appeared after reverse passage. The cutoff is descriptive: these readings do not identify individual latent physical events.

The forward-minus-reverse difference in tail frequency was 1.75 percentage points. Its approximate standard error is 1.41 percentage points (normal-approximation 95% interval about −1.0 to +4.5 points). The counts are compatible with similar rates, but also with a meaningful direction effect; this comparison does not establish symmetry. Mean gauge losses across all repeats were 0.058 and 0.056 sarn (forward, beats 3 and 5), and 0.040 and 0.035 sarn (reverse). The matched control means were 0.020 and 0.001 sarn. As in prior work, tail-like repeats are a minority and dominate the population mean.

For each repeat I also calculated the second local gate-to-gate interval minus the first. The all-repeat mean change was +0.00042 beats (SE 0.00500) forward and −0.00407 (SE 0.00488) reverse. Among threshold-defined tail repeats, these changes averaged +0.00636 beats (n=21) forward and +0.01470 (n=14) reverse; corresponding non-tail means were +0.00009 and −0.00475. These small subsets and standard-quality timing are too imprecise to resolve a tail-associated timing change, although the reverse point estimate is compatible with the association reported previously (G04-P09). The first local intervals averaged 0.85996 beats forward and 0.86553 reverse; their difference is also unresolved at this timing quality. Because the directions use opposite gate order, this comparison should not be read as evidence of a distinct directional propagation law.

## Testable claims

1. In the present 8-sarn station-80 setup, the same 21/400 forward repeats and 14/400 reverse repeats exceeded the 0.6-sarn loss cutoff at both beats 3 and 5; none of 100 no-kiv controls did (`run_ade6ea51096c`, `run_3e5bd9a914bb`, `run_4a0eea5926e8`). Replication can test the event rates and persistence in each direction.
2. This experiment does not resolve a directional difference in the frequency of threshold-defined tails: the forward-minus-reverse difference was +1.75 percentage points, with an approximate 95% interval of −1.0 to +4.5 points. A larger balanced study can test whether the rates are equal to useful precision.
3. The tail-group second-minus-first interval changes were +0.0064 beats forward and +0.0147 reverse, but both estimates are imprecise. A high-repeat, fine-timing comparison should preregister the tail definition and test direction-by-tail interaction.
4. These measurements establish a reproducible gauge response, not literal sarn removal. Neither persistence nor the accompanying gate records distinguishes depletion from a persistent change in gauge response or another kiv-associated process.
