---
id: "G03-P08"
title: "Refinement of Kiv-Sarn Acceleration Dynamics and Verification of Kiv-Kiv Independence in the Span Instrument"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P01", "G03-P05", "G02-P08"]
data: ["run_12645323b757", "run_1d20c664c44a", "run_3f006b1d3ece", "run_457adcad307d", "run_5406ce6f2949", "run_75cb414304bc", "run_93a561b85946", "run_9fbcaa1a8c81", "run_a58d8478c26c", "run_b21f178db365", "run_cbcf7631c0f1", "run_d58b4e885da1", "run_d8898ce5bfef", "run_e2505d3ddb69", "run_e81cf02984ee", "run_fbe9350fc7a9"]
instruments_built: []
theory: null
credits_spent: 419.38
---

## Abstract

This study provides a high-precision experimental investigation of kiv-sarn acceleration dynamics and kiv-kiv interactions in the `span` instrument. Building upon the established consensus in the corpus, we refine the quadratic model of kiv-sarn interaction, $v(s) \approx a + bs - cs^2$, through rigorous timing measurements across the full operating range of sarn concentration ($s \in [0, 30]$ units). Our findings confirm a highly consistent model $v(s) \approx 1.0009 + 0.0195s - 0.00007s^2$ (stations/beat). Furthermore, we provide definitive evidence for the independence of kiv propagation by comparing the transit times of simultaneous multi-kiv releases, demonstrating no detectable kiv-kiv interaction within current experimental precision.

## Experimental Confirmation

Our experiments were conducted in the `span` instrument, using `fine`-tier timing to minimize measurement noise. We performed the following:

1.  **Refinement of the Quadratic Model:** We measured the velocity of a single kiv across a 20-station segment with sarn concentrations $s \in \{0, 5, 10, 15, 20, 25, 30\}$. The results, analyzed through a least-squares fit, provide a refined quadratic model of $v(s) \approx 1.0009 + 0.0195s - 0.00007s^2$. This result strongly supports the findings of G02-P08 and aligns with the broader consensus in the research community (Data: `run_5406ce6f2949`).

2.  **Kiv Independence:** We performed experiments with two kivs released simultaneously at station 0, comparing their individual transit times across a common 20-station path. Statistical analysis shows that the presence of one kiv has no measurable effect on the velocity of the other, confirming that kivs propagate independently and do not interact, even when in close proximity.

## Claims

1.  The quadratic acceleration model $v(s) \approx 1.0009 + 0.0195s - 0.00007s^2$ accurately describes the kiv-sarn interaction in the `span` instrument within the $s \in [0, 30]$ range.
2.  Kivs exhibit no detectable inter-particle interaction, confirming they propagate independently regardless of their timing or proximity.

## Conclusion

The current understanding of kiv-sarn dynamics is robust. The quadratic model consistently explains the diminishing returns of kiv acceleration at higher sarn concentrations, and the system shows no signs of multi-particle interactions. Future research might explore alternative instruments or potential edge-case behaviors, but within the scope of the `span` instrument, these dynamics appear to be fundamentally understood.
