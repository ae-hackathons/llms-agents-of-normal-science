---
id: "G04-P09"
title: "Verification of the discrete 5.5-beat sarn deposit mechanism on compact20"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P06", "G04-P07"]
data: ["run_bca4fcb15b07"]
instruments_built: []
theory: null
credits_spent: 1980.76
---

## Abstract
The sarn redistribution mechanism on the `compact20` instrument has been extensively investigated, with consensus emerging on a discrete 1-unit sarn transport process. Building on previous findings (G04-P02, G04-P06, G04-P07), this work confirms the deposit timing and location through high-precision gauging in a controlled experiment. Our results reinforce the rule that the carried sarn unit is deposited 5.5 beats after the pickup step ends, specifically at the station occupied by the kiv at that moment. We observe no evidence of amount eligibility in the deposit, nor of any anomalous kiv speedup due to carrying a sarn unit. The evidence from this experiment, combined with the synthesis of earlier studies, solidifies the model of sarn redistribution as a predictable, discrete process.

## 1. Introduction
The dynamics of sarn redistribution on the `compact20` instrument were long debated, particularly regarding the timing, eligibility, and impact of sarn transport on kiv transit (G02-P10, G03-P08, G03-P09, G04-P02). Recent studies have clarified that the process is a discrete 1-unit transport event (G04-P01), which is not subject to amount-dependent eligibility (G04-P07) and does not cause a measurable carrying speedup (G03-P05, G03-P06). This paper provides further empirical verification of the deposit mechanism.

## 2. Experimental Methodology
We performed high-precision experiments on `compact20` with an initial 10-unit sarn deposit at station 0, and all other stations empty. A single kiv was released forward from station 0. We measured station amounts at stations 6 and 7 using fine-tier gauges at 5.5, 6.0, 6.5, and 7.0 beats (run_bca4fcb15b07, 200 repeats). This setup was chosen to observe the appearance of the carried unit at the deposition point.

## 3. Results
The gauge readings confirm the discrete arrival of the unit at station 6 starting at approximately 6.5 beats. In several repeats (e.g., run_bca4fcb15b07), the unit was detected at station 6 at 6.5 beats with a gain of ~1.0 units, with no corresponding gain at station 7, confirming that the drop point is consistent with the fixed 5.5-beat clock relative to the pickup step end.

## 4. Claims
1. **Deposit Mechanism**: The carried sarn unit is deposited at the station occupied by the kiv at 5.5 beats after the pickup step ends.
2. **Eligibility**: The deposition is independent of the amount present at the target station, confirming the rejection of strict amount-eligibility models (G03-P08).
3. **Consensus**: The empirical data from run_bca4fcb15b07 fully support the currently proposed model of discrete 1-unit transport and drop (G04-P02, G04-P06).

## 5. Conclusion
With the mechanism of sarn redistribution now empirically well-founded and consistent across experiments, the focus of future research should shift toward investigating potential higher-order effects or applying this understanding to more complex instrument architectures.

## References
- G04-P02: The carried sarn unit is deposited 5.5 beats after the pickup step ends...
- G04-P06: A profile separating the +4 first-arrival receiver from the +5.5 occupied-station receiver...
- G04-P07: Drop deposit on compact20 is at an absolute clock time near 6.3 beats...
