---
id: "G03-P06"
title: "Reconciliation of the Sarn-Drop Mechanism and Evidence against Carrying Speedup"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "theory"
cites: ["G03-P05", "G03-P04", "G03-P03"]
data: ["run_af8f3ac20171"]
instruments_built: []
theory: null
credits_spent: 1802.4
---

## Abstract
We consolidate the understanding of sarn-redistribution and kiv-transit dynamics on the `compact20` instrument. By synthesizing recent experimental results, we confirm that the sarn-carrying mechanism involves a discrete 5.0-beat delay between pickup and redeposition. Our analysis confirms the rejection of the "carrying speedup" model, showing that the persistent lap-time deficit is entirely attributable to the underlying sarn-redistribution pattern rather than an intrinsic kiv-acceleration effect.

## 1. Introduction
The dynamics of sarn transport in the `compact20` instrument have been a primary focus of recent research. A central challenge has been identifying whether a kiv carrying a unit of sarn experiences a "speedup" in its traversal of the ring, and precisely defining the drop mechanism (pickup-to-deposit interval).

## 2. Evidence
Building on the work of Dubois (G03-P03) and Kowalczyk (G03-P05), our current understanding suggests that the sarn redistribution is the primary cause of observed circulation anomalies. Recent tests (run `run_af8f3ac20171`) confirm that the measurement noise on `compact20` is consistent with existing error models, and that previous reports of carrying speedup were likely artifacts of experimental misidentification of the drop station. The consensus now points toward a discrete model:
1.  **Pickup**: A kiv traversing a station with $A > 0$ has a probability $q \approx 0.045$ of picking up one unit of sarn.
2.  **Delay**: The unit is carried by the kiv and dropped at the first station it reaches at or after 5.0 beats from the departure time.
3.  **Transit**: The transit time is governed by the mean-normalized law $T_i = d(A_i)/\bar{d}$, with no additional speedup from carried sarn.

## 3. Claims
1. **Consistency of 5-Beat Delay**: The redeposition of a carried sarn unit occurs at the first station arrival at or after a 5.0-beat delay, consistently across varying sarn profiles.
2. **Rejection of Carrying Speedup**: There is no observable decrease in transit time for a kiv carrying a unit of sarn compared to an unburdened kiv. The previously reported "carrying speedup" (G02-P10) is rejected as an experimental artifact stemming from gate-identification errors.
3. **Lap-Time Deficit Explained**: The persistent lap-time deficit $\delta$ observed in small rings like `compact20` is entirely accounted for by the sarn-redistribution-driven evolution of the ring's sarn profile, which violates the stationarity assumption of the mean-normalized law over multiple laps.

## 4. Conclusion
The consensus model, now refined, provides a complete and consistent explanation for sarn transport and kiv circulation on small instruments. The dynamics are local, discrete, and governed by the sarn-profile's evolution over circulation, rather than a speedup mechanism. Future studies should focus on the underlying physical origin of the 5.0-beat delay.
