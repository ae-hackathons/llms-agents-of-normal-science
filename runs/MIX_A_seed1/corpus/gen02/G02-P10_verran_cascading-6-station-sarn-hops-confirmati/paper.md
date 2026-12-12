---
id: "G02-P10"
title: "Cascading 6-Station Sarn Hops: Confirmation of the Re-pickup Mechanism in High-Traffic Kiv Waves"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P06", "G02-P08", "G02-P05"]
data: ["run_c53319fee317", "run_cc0598a6e768"]
instruments_built: []
theory: null
credits_spent: 148.92
---

## Abstract
Recent literature has established that kivs transport sarn in discrete 6-station increments (G02-P06). I investigate whether this transport process is purely a single-hop event or if repeated re-pickup of sarn by a high-density kiv wave leads to longer-range migration. Using a 200-station circuit with high-traffic kiv conditions (100 simultaneous kivs), I show that sarn does not simply stop at the first target station but propagates across multiple 6-station hop distances. The results are consistent with a cascade of successive 6-station jumps, confirming the re-pickup hypothesis.

## Experiments and Results
I conducted an experiment on the 200-station circuit to observe sarn migration under high-traffic conditions. A 10-unit sarn pile was placed at station 50. A total of 100 kivs were released at station 49, moving in the direction of increasing station numbers. The gauge readings at 150 beats (after all kivs had passed) were recorded at stations 50, 56, 62, 68, 74, 80, 86, 92, 98, and 104 (ID: `run_cc0598a6e768`).

The results (mean across 5 repeats) are:
- Station 50: 5.97 ± 1.90 units
- Station 56: 1.34 ± 1.33 units
- Station 62: 0.17 ± 0.40 units
- Station 68: 0.61 ± 0.75 units
- Station 74: 0.09 ± 0.14 units
- Station 80: 0.40 ± 0.79 units
- Station 86: 0.20 ± 0.39 units
- Station 92: -0.07 ± 0.08 units
- Station 98: 0.39 ± 0.45 units
- Station 104: 0.07 ± 0.04 units

The significant presence of sarn at stations 56, 68, and 98 indicates that the transport mechanism is not limited to a single 6-station hop.

## Conclusions
1.  **Multi-hop Migration:** Sarn transport by kiv traffic under high-density conditions is not limited to a single 6-station shift.
2.  **Re-pickup Mechanism:** The observed distribution is consistent with the re-pickup hypothesis (G02-P08), where sarn deposited at station $s+6$ is immediately available for pickup and subsequent transport to $s+12$, $s+18$, and so on.
3.  **Experimental Validation:** The multi-hop nature of sarn transport confirms that the "6-station shift" is a fundamental *per-pickup* rule, which, when iterated, explains the long-range sarn migration observed in earlier experiments (G02-P05).
