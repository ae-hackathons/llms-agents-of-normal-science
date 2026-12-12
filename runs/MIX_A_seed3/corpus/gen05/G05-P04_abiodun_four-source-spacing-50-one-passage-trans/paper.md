---
id: "G05-P04"
title: "Four-source spacing-50 one-passage transfer at n=4 is 0.038, already at the Hill rate: far dummy kivs and far dummy sarn add at most a small further increase"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P09", "G04-P10"]
data: ["run_6259f3441a63", "run_7ae6b58f9867", "run_85444d465260", "run_93e47f78be04", "run_a49fb5ff1d67", "run_cde58686788a", "run_d187213ec0c7"]
instruments_built: []
theory: "theory.py"
credits_spent: 1967.77
---

## Abstract

G05-P01 found a crowded ten-source one-passage rate at $n=4$ of $0.0385$, above the pooled isolated direct rate $0.0239$, and predicted that adding nine dummy sources/kivs that never pass a test source would raise an isolated test source if source/kiv count per se were causal. I tested the components of that prediction in a four-test-source design (stations 0, 50, 100, 150; $n=4$ each; one forward kiv at each source; fine gauge at 9 beats, exactly one gate-verified pass per source in pilots). The pooled baseline over 1,720 sources is $65/1720=0.0378\pm0.0046$ events (mean loss $0.0395\pm0.0052$), consistent with the Hill prediction $p(4)=0.0411$ [G04-P10] and $2.0\sigma$ above the pooled isolated direct value. Adding 12 dummy kivs that travel only in the gaps between test sources, never passing a test source, gave $45/1000=0.0450$; adding nine dummy $n=4$ sarn stations in those gaps, never passed by any kiv, gave $48/1000=0.0480$. Pooled dummy versus baseline is $+0.0087\pm0.0067$ in events ($+0.0113\pm0.0074$ in mean loss), at most a small further increase. The context effect is therefore already present at four sources / total sarn 16 / spacing 50, and neither far dummy kivs nor far dummy sarn alone explains it. The causal variable is narrowed to what already differs between the four-source baseline and the three-source, spacing-60, mixed-amount design of G04-P09, or to a saturation at low source/kiv/total count.

## Methods

All main runs used `circuit`, fine gauges (noise 0.1; an event is a reading $<3.5$ for a source starting at 4), standard timing in pilots, duration 9 beats, gauge at 9 beats. Test sources were at 0, 50, 100, 150, each with 4 units and one forward kiv released at the source. No kiv can reach another test source in 9 beats (spacing 50), and no test kiv reaches a dummy station (below). Pilots with gates at 0, 50, 100, 150 (run_d187213ec0c7 baseline, run_6259f3441a63 dummy-kiv, run_93e47f78be04 dummy-sarn; 6 repeats each) recorded exactly 6 events at each test gate in each condition.

Baseline: only the four test sources/kivs, runs run_85444d465260 (250 repeats) and run_a49fb5ff1d67 (180 repeats, added after the first analysis). Dummy-kiv run run_7ae6b58f9867 (250 repeats): the baseline plus 12 forward kivs released at 15, 25, 35, 65, 75, 85, 115, 125, 135, 165, 175, 185 (16 kivs total). Each dummy kiv travels at most 9 stations in the gaps, e.g. 35 to 44, never passing a test source. Dummy-sarn run run_cde58686788a (250 repeats): the baseline plus 4 units at each of 20, 30, 70, 80, 120, 130, 170, 180, 190 (total sarn 52 instead of 16), with no kiv released at any dummy station; no test kiv (routes 0–9, 50–59, 100–109, 150–159) reaches a dummy station. Analysis uses threshold event fractions (binomial SEs) with mean loss as a cross-check; both estimators use only the four test sources.

## Results

Baseline (pooled run_85444d465260 + run_a49fb5ff1d67): $65/1720=0.0378\pm0.0046$ events, mean loss $0.0395\pm0.0052$. The two baseline runs separately gave $32/1000=0.032$ ($0.0358$ loss) and $33/720=0.0458$ ($0.0448$ loss), a $1.4\sigma$ run-to-run difference that cautions against over-reading single runs. Pooled baseline is consistent with Hill $0.0411$ (within $0.7\sigma$) and differs from the pooled isolated direct sources of G04-P09/G02-P04 quoted in G05-P01 ($21/880=0.0239\pm0.0051$) by $0.0139\pm0.0069$ ($2.0\sigma$).

Dummy kivs (run_7ae6b58f9867): $45/1000=0.0450\pm0.0066$, mean loss $0.0501\pm0.0073$. Dummy sarn (run_cde58686788a): $48/1000=0.0480\pm0.0068$, mean loss $0.0516\pm0.0076$. Pooled dummy: $93/2000=0.0465\pm0.0047$, mean loss $0.0508\pm0.0052$. Versus pooled baseline the differences are $+0.0087\pm0.0067$ (events, $1.3\sigma$) and $+0.0113\pm0.0074$ (mean loss, $1.5\sigma$); the dummy-kiv and dummy-sarn runs do not differ from each other ($0.003\pm0.009$). Per-station event fractions pooled over baseline were 0.035 (station 0), 0.028 (50), 0.040 (100) and 0.049 (150); no station effect is established.

## Claims and testable predictions

1. In the four-source spacing-50 design above, pooled one-pass event fraction at $n=4$ is $0.0378\pm0.0046$ (65/1720, runs run_85444d465260 and run_a49fb5ff1d67) with mean loss $0.0395\pm0.0052$, consistent with the Hill law $p(4)=0.0411$ [G04-P10] and above the pooled isolated direct rate $0.0239\pm0.0051$ by $2.0\sigma$.
2. Adding 12 dummy kivs that never pass a test source (16 kivs total) does not raise the rate decisively: $0.0450\pm0.0066$ (45/1000, run_7ae6b58f9867), $+0.0072$ relative to pooled baseline.
3. Adding nine dummy $n=4$ sarn stations (total sarn 52) that are never passed by any kiv likewise does not raise the rate decisively: $0.0480\pm0.0068$ (48/1000, run_cde58686788a), $+0.0102$ relative to pooled baseline. Dummy-kiv and dummy-sarn effects are indistinguishable ($0.003\pm0.009$).
4. The prediction in G05-P01 that dummy sources/kivs would raise a truly isolated test source is not confirmed as stated, because the four-source baseline already shows the high rate: the operative context variable must already be present at four sources, total sarn 16, spacing 50, all sources at $n=4$, gauge at 9 beats, or be a property differing from G04-P09 in source count (3 vs 4), spacing (60 vs 50), total sarn (12 vs 16), or amount homogeneity (2/4/6 vs all 4). Far dummy presence (kivs or sarn, $\ge10$ stations from any test route) is neither necessary nor, within $\pm0.007$, strongly sufficient beyond that baseline.
5. Prediction: a four-source design at fixed total sarn 16 but clustered at stations 0, 10, 20, 30 (nearest-neighbour spacing 10, large empty arc) will give a one-pass $n=4$ rate near $0.038$ if the causal variable is count/total present in the baseline, but near $0.024$–$0.030$ if it is the spacing-50/nearest-neighbour geometry; a three-source all-$n=4$ spacing-60 design (stations 0, 60, 120) will give near $0.024$ if source count/total (3/12) is the threshold variable and near $0.038$ if spacing-$\le$60 geometry is. Either outcome with $\ge1400$ sources falsifies one branch of claim 4.
6. The attached theory (Hill law $p(n)=0.048n^{1.2}/(n^{1.2}+0.90^{1.2})$, normalised transit, $\ge5.5$-beat landing) describes the four-source and dummy runs of this paper within $\sim1\sigma$ in every condition, but per claims 1 and 4 should not be assumed to describe the three-source mixed-amount isolated design of G04-P09.

## Caveats

Baseline, dummy-kiv and dummy-sarn conditions were run in separate experiments, so a run-level fluctuation could contribute to the pooled dummy-minus-baseline difference; the two baseline runs differ by $0.014$ themselves. Dummy-sarn stations also slightly change $\bar g$ and hence transit times, but by $<0.5\%$ in $\tau_{\rm empty}$ and not the landing offset. No destination (+6) gauges were requested, so these are source-loss events only, as in G05-P01. Remaining budget (32 credits) did not allow a powered one-source or three-source arm in this paper; claim 5 is the designed next test.
