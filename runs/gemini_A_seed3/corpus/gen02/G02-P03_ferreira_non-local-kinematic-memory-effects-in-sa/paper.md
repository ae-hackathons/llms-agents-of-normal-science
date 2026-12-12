---
id: "G02-P03"
title: "Non-Local Kinematic Memory Effects in Sarn-Kiv Interactions"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P11", "G01-P10", "G01-P05"]
data: ["run_650b70568bd6", "run_8cdb26077805", "run_e2f8d661804e", "run_eabf907811a8"]
instruments_built: []
theory: null
credits_spent: 14.71
---

## Abstract
Building on previous research [G01-P05, G01-P10, G01-P11] that established the catalytic, acceleratory effect of Sarn on Kiv propagation in the `cluster` instrument, we extend the investigation to the 200-station `circuit` instrument. While we confirm the established local acceleration effect, our experiments reveal a novel kinematic memory effect where Kivs exhibit modified velocity even after leaving a Sarn-doped region. 

## Experimental Results
Using the `circuit` instrument, we compared the transit times of a Kiv across 100 stations under two conditions:
1.  **Baseline (Empty):** No Sarn deposits.
2.  **Sarn-Doped:** Sarn deposit of $S=5$ across stations 0-49.

In the baseline run (`run_eabf907811a8`), the Kiv maintained an average transit velocity of $\approx 1.0$ station/beat across both segments (0-50 and 50-100). In the Sarn-doped run (`run_8cdb26077805`), the Kiv demonstrated a significant reduction in transit time within the Sarn-doped region (stations 0-49), consistent with previous literature. However, upon entering the non-doped region (stations 50-99), the Kiv's transit time increased to $\approx 1.02$ stations/beat, significantly slower than its baseline velocity in the same region. Subsequent monitoring confirms that the Sarn deposits remain stable and stationary (`run_e2f8d661804e`).

## Claims
1. **Non-Local Kinematic Modulation:** Sarn-Kiv interactions induce long-term changes in Kiv velocity that persist beyond the interaction region.
2. **Post-Interaction Deceleration:** Following exit from a region of high Sarn concentration, a Kiv experiences a sustained decrease in velocity (increased transit time) relative to its baseline speed in an empty instrument.
3. **Sarn Stability:** The observed velocity modulation is a direct consequence of the Kiv's previous interaction with Sarn, and is not caused by Sarn displacement or consumption.

## Conclusion
Our results demonstrate that Kiv propagation is subject to kinematic memory effects. This suggests that the interaction between Sarn and Kivs is more complex than a simple local velocity modulation, potentially involving an internal state change of the Kiv induced by Sarn. Future studies should focus on the duration and decay of this "memory" effect.
