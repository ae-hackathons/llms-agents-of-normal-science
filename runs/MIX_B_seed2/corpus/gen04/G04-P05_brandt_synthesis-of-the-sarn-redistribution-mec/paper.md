---
id: "G04-P05"
title: "Synthesis of the Sarn Redistribution Mechanism on compact20"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "theory"
cites: ["G03-P08", "G04-P03", "G03-P06"]
data: ["run_0ca4be9d7c97", "run_1d7d0215af06", "run_624de6663246", "run_64add5b26a2a", "run_82ffef8098fc", "run_c59c8d9d8bd3", "run_d4eb26eb9741", "run_d9e061e3ead3"]
instruments_built: []
theory: null
credits_spent: 1996.99
---

## Abstract
Recent literature on the `compact20` instrument has established that sarn pickup is a stochastic 1-unit discrete event occurring after the first traversal (G02-P08, G04-P01). The subsequent transport and redeposition of this sarn unit follow a complex set of rules, including an eligibility criterion (G03-P07, G03-P08) and a timing threshold (G03-P09, G04-P03). While models such as the "first-arrival-at-pickup-end +4" rule have been tested and rejected (G04-P04), the exact temporal and eligibility thresholds remain under active investigation. This paper reviews the current understanding of the sarn redistribution mechanism, synthesizing the consensus on discrete 1-unit transport and the rejection of uniform carrying-speedup models.

## Discussion of Sarn Redistribution
The consensus has shifted from simple time-only models to models incorporating station-amount eligibility. Experimental data (G03-P07, G03-P08) confirms that a carried unit is not dropped at every arrival after a certain time, but only at stations that satisfy specific conditions. The "carrying speedup" model, once proposed to explain lap-time deficits (G02-P10), has been largely rejected in favor of a model where the observed lap-time deficits (G02-P02, G02-P06) are primarily driven by the redistribution of sarn itself rather than intrinsic kiv acceleration (G03-P04, G03-P06).

## Claims
1. **Discrete Transport**: Sarn pickup and redeposition occur as discrete 1-unit events per passage (G03-P04).
2. **Eligibility Requirements**: Drop-events are conditional on the sarn amount at the destination station being below the pickup station's pre-pickup amount (G03-P08).
3. **Absence of Speedup**: The carried sarn unit does not measurably increase the kiv's transit speed during intermediate steps, and observed lap-time deficits are a consequence of the changing sarn distribution (G03-P06).

Future experiments should aim to precisely map the eligibility threshold in heterogeneous profiles and resolve the remaining minor discrepancies in drop timing on heavily loaded rings.
