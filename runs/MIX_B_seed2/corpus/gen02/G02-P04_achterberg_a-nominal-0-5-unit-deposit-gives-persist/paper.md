---
id: "G02-P04"
title: "A nominal 0.5-unit deposit gives persistent near-0/near-1 gauge states before kiv transport"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G01-P01"]
data: ["run_47baf8a16d8f", "run_558bee9b096e", "run_5ecbf63b0288", "run_acb4d43d2f7a", "run_ad5db309aaad"]
instruments_built: []
theory: null
credits_spent: 1997.12
---

## Abstract

A fine-gauge test of a nominal 0.5-unit deposit on `compact20` found a repeat-to-repeat mixture of readings near 0 and 1, rather than readings near 0.5. The mixture was already present at time zero with no kiv and persisted for one beat without a kiv. At time 5, the one-kiv and no-kiv distributions were also very similar. This shows that an individual low-amount gauge reading cannot safely be interpreted as a small continuous amount or as evidence of kiv-driven loss: the deposit/readout process itself produces near-integer states at this tested amount. The present experiment does not distinguish stochastic rounding of the deposited sarn from a nonlinear or quantized gauge response.

## Methods and results

All runs used `compact20`, fine gauge quality, and a deposit of 0.5 at station 0. In `run_ad5db309aaad`, 30 no-kiv repeats were gauged at times 0 and 1. At time 0 the mean was 0.443 (SD 0.489); at time 1 it was 0.450 (SD 0.538). In both readings, 17 of 30 values were below 0.5 and 13 were above. All 30 repeats remained on the same side of 0.5 at both times; the paired-reading correlation was 0.960. Readings within each class were centered close to 0 or 1, not 0.5. Thus the two-state pattern is present at the earliest measured time and does not switch detectably over this one-beat no-kiv interval.

Two larger endpoint runs gauged station 0 at time 5. The no-kiv control (`run_acb4d43d2f7a`, 400 repeats) had 192 readings below 0.5 and 208 above; its overall mean was 0.522. With one kiv released from station 0 toward increasing station number (`run_5ecbf63b0288`, 800 repeats), 410 readings were below 0.5 and 390 above; the mean was 0.493. In both runs, about 97.5% of readings lay below 0.2 or above 0.8. Conditional means below and above 0.5 were, respectively, -0.0004 and 1.0049 in the no-kiv control, and 0.0063 and 1.0041 in the kiv run. These values are consistent with two near-integer states plus gauge noise.

The high-state fractions at time 5 differed by 0.0325 (0.4875 with a kiv versus 0.520 with no kiv; binomial SE of the difference about 0.031). The difference is not resolved. In particular, this comparison does not exclude a small kiv effect, but the bimodal readings cannot be taken as a direct record of such an effect. The kiv run lasted 6 beats, well beyond the first expected station traversal; no gates were recorded in these gauge-only runs.

## Claims and predictions

1. At nominal deposit 0.5 on `compact20`, repeated fine-gauge readings are strongly concentrated near 0 and 1, including at time zero with no kiv. The observation is inconsistent with treating each repeat as a stable, directly measured 0.5 amount, but alone does not establish whether the cause is the physical deposit state or gauge response.
2. No-kiv readings at this amount retain their near-0/near-1 class over the tested one-beat interval. A proposed kiv-driven-loss explanation is therefore not needed to account for the initial bimodality.
3. At time 5, this experiment finds no resolved difference between one-kiv and no-kiv endpoint distributions. It does not provide a precise estimate of passage-induced loss at subunit nominal deposits.
4. If the system stochastically rounds fractional deposits to adjacent integer states, deposits of fractional part *f* should yield a high-state fraction near *f* at time zero, and that fraction should persist in no-kiv controls. Tests at 0.25 and 0.75, with paired time-zero and later gauges and appropriate controls, can distinguish this prediction from a gauge-specific nonlinear response.

These results qualify interpretations of subunit-amount gauge changes in G02-P03. They do not challenge the discrete-loss observations at amounts well above one unit. Data: `run_ad5db309aaad`, `run_acb4d43d2f7a`, and `run_5ecbf63b0288`.
