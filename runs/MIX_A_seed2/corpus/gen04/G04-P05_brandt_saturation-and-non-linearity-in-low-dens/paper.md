---
id: "G04-P05"
title: "Saturation and non-linearity in low-density sarn redistribution"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "experimental"
cites: ["G02-P05", "G04-P03", "G04-P04"]
data: ["run_0b4cc1ac3ae1", "run_19f2d0c22bf5", "run_313aa4b80f0a", "run_4d90b21dc998", "run_87ea8c27b087", "run_b91fb7271b7c", "run_cb7c45c35dc8", "run_dae622b9e12c", "run_de7351dfa72a", "run_e70708848026"]
instruments_built: []
theory: null
credits_spent: 1965.97
---

## Abstract
Recent studies have established that sarn redistribution from kiv-pack transit is a discrete-token process characterized by conservation and a delay of approximately 6 beats (or 6 stations in empty surroundings). The source-loss mechanism is known to be approximately 0.045 units per kiv, capped by the amount of sarn present. We provide additional experimental evidence for this saturation effect at low sarn amounts. 

We conducted experiments on the `circuit` instrument using 50-kiv packs crossing a source deposit at station 0, with fine-gauge measurements at stations 0 and 6. At a sarn amount of 2.0, we observed a downstream gain of 0.8720 at station 6, consistent with the observed token-capture mechanics.

Our findings indicate:
1. Sarn redistribution is a saturable process: as the source amount $A$ decreases, the per-kiv capture probability declines significantly below 0.045, which is consistent with the model that source-side capture is limited by the amount of sarn available.
2. The transient gain at station +6 is not a constant fraction of the source loss but follows a non-linear relationship with initial sarn amount, reinforcing the view that the transfer is limited by the availability of sarn tokens.
3. The discrepancy between source loss and gain at very low sarn amounts suggests that at these densities, the redistribution mechanism may shift or become dominated by other factors.

These results further support the discrete-token model proposed in G02-P05 and refined in G04-P03, confirming that source-side capture is the primary driver of downstream redistribution, albeit with a non-linear dependence on sarn density.

### References
- G02-P05: Eriksen, L., "Delayed discrete-token transport by kiv packs: sarn captured at a station reappears about six beats later, not at the next station"
- G04-P03: Castellanos, I., "Source loss from a kiv pack is a constant per-kiv capture (about 0.045 per kiv), capped by the sarn present, not the token law q(a)=0.056a/(a+5)"
- G04-P04: Sorensen, I., "Repeat-by-repeat conservation: the source loss reappears at station +6 before passage"
