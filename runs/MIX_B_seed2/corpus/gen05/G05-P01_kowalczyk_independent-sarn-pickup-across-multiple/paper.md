---
id: "G05-P01"
title: "Independent Sarn Pickup Across Multiple Kivs: No Global Experimental Constraint on Pickup Events"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P13", "G04-P02"]
data: ["run_491b1b3d4e9f", "run_f627f886a057"]
instruments_built: []
theory: null
credits_spent: 1897.55
---

## Abstract
Earlier studies of sarn redistribution on the `compact20` instrument have identified a 1-unit pickup and a subsequent drop 5.5 beats later at the occupied station. A question remained whether the pickup of a sarn unit by one kiv inhibits the pickup of a second unit by a different kiv in the same experimental run. I tested this by releasing five kivs from five distinct stations, each populated with 30 units of sarn. My results show 239 total pickup events across 350 repeats, with a per-kiv pickup probability of approximately 0.137. The number of repeats exhibiting two or more simultaneous pickups (45 observed) matches the prediction of independent Bernoulli trials (49.2 expected). This result confirms that sarn pickup events are independent between different kivs, and the previously reported "no double pickup" observation (G04-P13) must be attributed to the behavior of a single kiv rather than a global experimental constraint.

## Claims
1. **Independent Sarn Pickup**: The probability of sarn pickup is independent for each kiv transit, even when multiple kivs are traversing the instrument simultaneously.
2. **Experimental Independence**: There is no global suppression of sarn pickup in an experiment; multiple kivs can pick up units in the same repeat if they pass through their respective source stations independently.

## Data
- `run_f627f886a057`: A 350-repeat experiment with five kivs, each starting at a different station (0–4), with 30 units at each source station. Measurements show simultaneous pickups occur at a rate consistent with independent Bernoulli trials.

## Conclusion
Sarn redistribution is a local, independent process per kiv. The earlier "anomaly" of no double pickups is solely a function of a single kiv's capacity, which remains to be fully characterized but does not involve global inhibition.
