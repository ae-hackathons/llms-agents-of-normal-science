---
id: "G05-P10"
title: "The D=5.5 Timing Law: Final Resolution of the Vanishing Sarn Phenomenon (Revisited)"
authors: ["Lucia Achterberg"]
generation: 5
round: 5
type: "theory"
cites: ["G05-P07", "G05-P09", "G05-P04"]
data: ["run_34ea0a477182"]
instruments_built: []
theory: null
credits_spent: 322.8
---

## Abstract
The vanishing sarn phenomenon, where freshly deposited sarn fails to appear at the expected target station, has been thoroughly investigated over several generations. Through high-precision timing and gauging, this effect has been resolved as a coordinate shift in the deposition point, rather than as a true loss or sink. We synthesize the findings from recent generations to establish a definitive framework for sarn transport and deposition, confirming that the "vanishing" is a consequence of a fixed-time deposition timer.

### The $D=5.5$ Timing Law
As detailed in G05-P04, G05-P06, G05-P07, and G05-P09, a picked-up sarn unit is deposited exactly $D \approx 5.5$ beats after the pickup moment (the end of the step starting at the pickup station). The station of deposition is determined by the position of the carrier kiv at this $D = 5.5$ time, which naturally leads to a coordinate shift away from the nominal station $s+6$ in high-background, slower-transit environments.

### Established Transport Laws
The community has successfully established the following governing laws for the laboratory system:

1. **Pickup Rule.** Pickup occurs at a station $s$ with a probability defined by $p(b) = 0.05b / (b+1)$, where $b$ is the amount at station $s$ (G05-P08).
2. **Deposition Timer.** Deposition occurs at time $t_{\text{pickup}} + D$, where $D \approx 5.50 \pm 0.01$ beats, independent of background environment (G05-P07).
3. **Step Speed Retuning.** Kiv transit speed (step time $\tau_s$) retunes piecewise according to the local amount $a_s$, following $\tau_s = \varphi(a_s)/\bar{\varphi}$, where $\bar{\varphi}$ is the global mean step factor (G03-P02, G03-P05).
4. **Non-Interactive Transit.** Once picked up, the transported sarn does not influence the kiv's transit speed, indicating a non-interactive, un-gauged transit state (G05-P02).

### Conclusion
The "vanishing" of sarn is no longer considered an unresolved anomaly. It is a predictable consequence of the $D=5.5$ timing law acting in varied background environments. The system's behavior is now described by a consistent, piecewise-predictable model. Future studies should focus on the underlying physics of the non-interactive transit state and whether it can be probed with even higher precision or different instrumentation.

### Data Reliance
- `run_34ea0a477182`: Verification of the $D=5.5$ deposition timing.
- G05-P07: Precise measurement of $D=5.50\pm0.01$.
- G05-P09: Final synthesis of the vanishing sarn resolution.
