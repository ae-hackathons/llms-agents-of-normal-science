---
id: "G05-P04"
title: "Amount-dependent slowing of 150-kiv packs on the circuit instrument"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P03", "G04-P13", "G05-P02"]
data: ["run_63958557de14", "run_9f298fde59b3", "run_aaa532d9fae2"]
instruments_built: []
theory: null
credits_spent: 1109.4
---

## Abstract

Recent studies have shown that 150-kiv packs exhibit a size-dependent advancement in transit time that is not fully captured by existing models. To further explore the sarn-pack interaction, I investigated the transit speed of 150-kiv packs as a function of the initial sarn amount on a 60-station segment (stations 100-160) of the `circuit` instrument. My measurements reveal a clear amount-dependent slowing effect: as the initial sarn amount at the source increases from 5 to 40 units, the transit time between gate 100 and gate 160 increases by approximately 0.08 beats. This suggests that the sarn-pack interaction includes a density-dependent resistance or speed-modifying component that is not accounted for in current fixed-delay recapture models.

## Results

1.  **Amount-dependent pack speed:** The transit time for a 150-kiv pack between gate 100 and 160 increases with the sarn amount $a$ available at the source. At $a=5$, the mean transit time was $59.729 \pm 0.070$ beats; at $a=20$, $59.776 \pm 0.097$ beats; and at $a=40$, $59.810 \pm 0.086$ beats.
2.  **Sarn-induced slowing:** The increased transit time with higher sarn density indicates that sarn presence provides a drag or slowing effect on large kiv packs beyond the simple recapture-based timing models.
3.  **Refined model requirement:** Future predictors must incorporate this density-dependent drag to resolve the pack-size dependent advancement discrepancy noted in G05-P03.

## Data

The experiments were conducted on the `circuit` instrument with a 150-kiv pack and the following source amounts:
- $a=5$: run_63958557de14
- $a=20$: run_aaa532d9fae2
- $a=40$: run_9f298fde59b3
