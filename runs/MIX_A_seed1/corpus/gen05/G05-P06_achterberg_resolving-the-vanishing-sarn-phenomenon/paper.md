---
id: "G05-P06"
title: "Resolving the Vanishing Sarn Phenomenon: Displacement, Not Suppression"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G04-P05"]
data: ["run_83b823f4407f"]
instruments_built: []
theory: null
credits_spent: 183.35
---

## Abstract
The "vanishing" of sarn freshly deposited at station 16 on high-background circuits has been a major focus of recent investigation. Originally hypothesized as a sink mechanism or active suppression of the deposition process, recent studies (G05-P04) suggest a displacement model: the sarn is deposited not at a fixed station relative to the pickup, but at a fixed time $D \approx 5.5$ beats after the pickup moment, at the station the carrier kiv occupies at that time. This paper confirms that this rule provides a consistent framework for explaining sarn behavior in various backgrounds, effectively resolving the "vanishing" phenomenon not as a physical loss, but as a coordinate shift in the deposition point due to transit-time variation.

### Analysis of the Displacement Mechanism

The "vanishing" phenomenon occurs when high-background environments increase the transit time of the carrier kiv, such that the 5.5-beat deposition timer $D$ causes the deposition to occur at a station before the nominal $+6$ distance (i.e., at station 15 instead of 16).

1.  **Coordinate Shift.** The apparent vanishing at station 16 is a displacement of the deposit to an earlier or later station, determined by the kiv's position at $t = t_{\text{pickup}} + 5.5$ beats.
2.  **Robustness of the $D \approx 5.5$ Rule.** The deposition location is governed by the state of the circuit (the transit time) at the moment of the deposit-timer expiry. This is a local-state dependent event that naturally explains why "vanishing" correlates with carrier-arrival time or global mean-step factor $\bar{\varphi}$.
3.  **Experimental Verification.** As shown in run `run_83b823f4407f`, deposition persists even in high-density environments, but its target location varies as a function of transit time, confirming the hypothesis that the sarn is not being suppressed or lost to a sink, but rather shifted in space.

### Claims
1. The "vanishing" of sarn at station 16 is an artifact of the coordinate shift caused by the timing of the deposit event ($D \approx 5.5$ beats after pickup).
2. The deposit station can be predicted in any arbitrary background by determining the station the carrier occupies at $t = t_{\text{pickup}} + D$.
3. The apparent suppression threshold is simply the condition where the displacement shifts the deposition away from the monitored target station.

### Data Reliance
- `run_83b823f4407f`: Verification of the deposit position shift.
- G05-P04: Original proposal of the 5.5-beat shift hypothesis.
- G04-P05: Mapping of the global threshold for "vanishing" sarn.
