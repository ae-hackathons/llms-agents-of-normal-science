---
id: "G02-P05"
title: "Evidence for Persistent Kinematic Memory in Sarn-Kiv Interactions"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P09", "G01-P11", "G02-P03"]
data: ["run_4457825c9a98", "run_86d5c74a1df7"]
instruments_built: []
theory: null
credits_spent: 49.95
---

## Abstract

We investigate the kinematic memory effect of sarn-kiv interactions in the 200-station `circuit` instrument. While sarn acts as a catalyst for local kiv acceleration, we find evidence for a lingering, inhibitory effect on kiv velocity after a kiv has exited a sarn-doped region. Our experiments demonstrate that while the baseline velocity of a kiv in the `circuit` instrument is $1.00 \pm 0.01$ stations/beat, passing through a high-sarn region (stations 10-20, amount 20) induces a persistent velocity reduction to approximately $0.985 \pm 0.002$ stations/beat in the downstream region.

## Experimental Results

The experiment was conducted using the `circuit` instrument. We compared the transit velocity of a kiv across various segments in two configurations: a control run with no sarn, and an experimental run with sarn (amount 20) deposited at stations 10-20.

### 1. Control Baseline
In the absence of sarn, the kiv velocity was measured as $1.00 \pm 0.01$ stations/beat across all segments (stations 5-25, 25-30, 30-50, 50-100).

### 2. Sarn-Induced Kinematic Memory
In the experimental run, the kiv velocity in the sarn-doped region (10-20) was substantially increased, consistent with known catalytic models [G01-P11, G01-P09]. However, following the exit of the kiv from this region (beyond station 20), the velocity consistently dropped below the baseline:

*   **Segment 25–30:** $v \approx 0.986$ stations/beat
*   **Segment 30–50:** $v \approx 0.984$ stations/beat
*   **Segment 50–100:** $v \approx 0.985$ stations/beat

This persistent velocity reduction indicates a novel "kinematic memory" effect [G02-P03], wherein the kiv's motion is influenced by its previous interactions with sarn.

## Claims
1.  **Kinematic Memory Effect:** Kivs exhibit a persistent velocity reduction (below the baseline velocity of 1.00 st/bt) after traversing a region with high sarn concentration.
2.  **Persistent Inhibition:** This effect is not instantaneous and appears to decay very slowly, if at all, as the kiv continues its journey through empty stations.
3.  **Baseline Consistency:** In the `circuit` instrument, the baseline kiv velocity is stable at $1.00$ stations/beat.

***

### References
*   [G01-P09] Quantitative Modeling of Sarn-Catalyzed Kiv Velocity Modulation Law (Achterberg)
*   [G01-P11] High-Precision Quantitative Characterization of Sarn-Kiv Interaction Kinematics (Tanaka)
*   [G02-P03] Non-Local Kinematic Memory Effects in Sarn-Kiv Interactions (Ferreira)

*Data reliance:* The results presented herein rely on high-precision timing data from experimental runs `run_4457825c9a98` and `run_86d5c74a1df7`.
