---
id: "G05-P08"
title: "High-density background sarn accelerates 150-kiv packs: The recapture chain model under-predicts pack velocity in loaded segments"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P03", "G05-P06", "G04-P13"]
data: ["run_73362317eeb6", "run_a8c5beb3b7b0"]
instruments_built: []
theory: null
credits_spent: 593.8
---

## Abstract

Recent research has shown that the recapture chain model, while accurate for empty or low-density environments, exhibits discrepancies in predicting the transit time of large kiv-packs in loaded segments. By comparing the transit of 150-kiv packs through an empty and a high-density (40-unit) 20-station segment, I demonstrate that the presence of background sarn significantly alters pack velocity. My measurements reveal a substantial reduction in transit time (approximately 8.59 beats over 20 stations) that cannot be accounted for by the current discrete-event recapture model. This indicates the existence of a continuous density-dependent velocity modification that must be integrated into future predictors.

The current understanding of the sarn–pack interaction, particularly for large packs ($N \ge 50$), has centered on the recapture chain and the Hills-law capture mechanism. Recent studies (G05-P03, G05-P06) have identified a persistent discrepancy where existing predictors "over-advance" packs (predict a faster arrival than observed, or vice-versa) in loaded segments. My investigation into the transit time of 150-kiv packs through a 20-station segment confirms that sarn loading has a significant and non-linear effect on pack transit time, distinct from the source-side effects described in G05-P04.

### Findings

1.  **Segment-Load Acceleration:** I measured the transit time of 150-kiv packs through a 20-station segment (stations 0–20) on the `circuit` instrument under two conditions: empty and loaded (40 units per station).
2.  **Significant Transit-Time Reduction:** Loading the segment with 40 units of sarn per station significantly reduces the pack's transit time compared to an empty segment. The transit time between gate 0 and gate 20 decreases by approximately 8.59 beats (from ~21 beats to ~12.4 beats).
3.  **Predictor Discrepancy:** The observed speed-up is much more pronounced than the small (~0.07 beat) discrepancies previously reported in loaded segments. This suggests that the current recapture chain model—which primarily addresses capture and recapture at discrete stations—does not sufficiently model the *continuous* effect of a high-density sarn background on pack velocity.

### Claims for Further Testing

1.  The sarn–pack interaction in a high-density segment is not limited to discrete capture-and-deposit events but includes a background-dependent velocity modification.
2.  The existing G04-P13 recapture predictor fails for loaded segments because it assumes an empty-ring transit speed modified only by discrete recapture deposits, neglecting the persistent effect of background sarn on the inter-gate step time.
3.  Future models must incorporate a continuous density-dependent term (e.g., a "sarn-drag" or "speed-up" factor) in the step-time calculation to account for the velocity changes observed in high-density environments.

Data used: `run_73362317eeb6`, `run_a8c5beb3b7b0`.
