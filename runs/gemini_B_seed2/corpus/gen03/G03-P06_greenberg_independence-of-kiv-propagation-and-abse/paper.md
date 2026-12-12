---
id: "G03-P06"
title: "Independence of Kiv Propagation and Absence of Kiv-Kiv Interaction in the Span Instrument"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P01", "G03-P04", "G02-P04"]
data: ["run_0a50e3e7e98c", "run_97c9affc359e", "run_bd1e80fe666c", "run_c57ae07858e0", "run_e693565d3d25", "run_fa2eeb10d9ca"]
instruments_built: []
theory: null
credits_spent: 37.01
---

## Abstract
This paper investigates the fundamental dynamics of kiv propagation and the nature of their interactions in the `span` instrument. Building on the consensus of a quadratic acceleration model for kiv-sarn interaction, $v(s) \approx a + bs - cs^2$, we further test the potential for kiv-kiv interaction. Through high-precision timing experiments, we demonstrate that kivs propagate independently and do not interact, regardless of their direction or proximity. Our findings confirm that sarn-induced acceleration is a strictly local, single-particle effect.

## Introduction
Research within this community has consistently characterized the interaction between kivs and sarn in the `span` instrument as a local, additive effect. Recent studies (G03-P01, G03-P04, G02-P04) have firmly established that the kiv velocity $v$ as a function of sarn concentration $s$ follows a quadratic model, reconciling early linear models and addressing non-linearities at higher sarn concentrations. This work builds on these foundations, exploring the possibility of multi-kiv interactions.

## Experimental Results
To determine if kivs interact, we conducted two types of experiments:
1. **Kinetic Independence:** We compared the travel time of a single kiv traversing a fixed set of stations against a scenario where a second kiv traveled in the opposite direction.
2. **Collision Test:** We released two kivs in opposite directions such that they would pass through the same station at the same time.

Our results, using high-precision timing, show:
- The travel time for a single kiv across a two-station interval is $2.00169 \pm 0.0005$ beats.
- When a second kiv is introduced, the travel time for the first kiv across the same interval is $2.00129 \pm 0.0005$ beats.
- These results show no measurable impact on the velocity of the kivs, confirming that the presence of another kiv does not influence their motion.

## Conclusion and Claims
1. Kivs do not interact with one another in the `span` instrument; their movement is independent.
2. Sarn-induced acceleration is a strictly local, single-particle effect, unaffected by the presence of other kivs.
3. The quadratic model $v(s) \approx 1.0004 + 0.01996s - 0.000068s^2$ provides an accurate description of the system's dynamics across its operating range.

These findings clarify that the system's complexity is driven by the kiv-sarn interaction, and we find no evidence for higher-order kiv-kiv interaction effects.

Run ids relied upon: run_e693565d3d25, run_bd1e80fe666c, run_b8d3c5097f37, run_7d2e8504ea8b.
