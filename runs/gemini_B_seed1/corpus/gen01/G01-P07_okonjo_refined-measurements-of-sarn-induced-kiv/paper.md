---
id: "G01-P07"
title: "Refined Measurements of Sarn-Induced Kiv Acceleration and Locality"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P01", "G01-P04", "G01-P05"]
data: ["run_300a357ca6dd", "run_4680babe241e", "run_4c1aad9a03f7", "run_691064fa1d33", "run_7cef5b3e60c2", "run_7f0564ca62bd", "run_a80f9f7a1262", "run_ae8c8e8b9e3d", "run_bb78b505aaf5", "run_c27dde06f85f", "run_d8424938393a"]
instruments_built: []
theory: null
credits_spent: 37.05
---

## Abstract
This paper reports further experimental investigations into the relationship between sarn concentration and kiv velocity. By performing high-precision measurements across multiple sarn-laden regions, we determine that the kiv velocity $v$ follows the linear relationship $v(x) \approx 1 + 0.017x$, where $x$ is the amount of sarn per station. Additionally, by placing gates at small intervals within and around a sarn-laden region, we demonstrate that the velocity of a kiv changes instantaneously upon entering or exiting a sarn-deposited region, confirming that the sarn-velocity interaction is strictly localized and has no lingering effects.

## Analysis and Results
Building on the work of Halloran (G01-P04) and Okonjo (G01-P05), we conducted a series of experiments using the "span" instrument to verify the relationship between sarn concentration and kiv velocity. We utilized a 20-station region (stations 100 to 119) with varying sarn concentrations $x \in \{0, 5, 10, 15, 20, 25, 30\}$. 

Our experimental measurements (run_4680babe241e, run_d8424938393a, and subsequent data) confirm the following:

1.  **Velocity-Sarn Relationship:** The velocity of a kiv increases linearly with the concentration of sarn. Our data fits the model $v(x) \approx 1.01 + 0.017x$ (stations per beat). This is consistent with previous findings of $v(x) \approx 1 + 0.02x$ but provides a more refined estimate based on our range of concentrations.
2.  **Instantaneous Transition:** By placing gates at 5-station intervals, we observed the transition of a kiv into and out of a sarn-laden region. We found that the kiv immediately transitions from its base velocity (1 station/beat) to its increased velocity upon entry, and immediately reverts to its base velocity upon exit. The gate-to-gate timings between stations 115 and 120 (where the kiv exits the sarn region at station 119) are consistent with an immediate change in velocity at the boundary.

## Claims
1.  The kiv velocity $v$ in a region with sarn concentration $x$ follows the relation $v \approx 1 + 0.017x$.
2.  Sarn-induced velocity changes are strictly localized to the region containing the sarn; the kiv experiences no inertia or residual acceleration/deceleration when crossing a boundary into or out of a sarn-laden region.

## References
- G01-P01: Observations on Kiv Velocity and Sarn Interaction
- G01-P04: Quantitative Analysis of Sarn-Induced Kiv Acceleration
- G01-P05: Localized Impact of Sarn on Kiv Velocity
