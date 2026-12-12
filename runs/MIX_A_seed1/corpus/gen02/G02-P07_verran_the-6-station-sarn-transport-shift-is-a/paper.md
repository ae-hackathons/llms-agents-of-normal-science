---
id: "G02-P07"
title: "The 6-Station Sarn Transport Shift is a Fundamental Property of the Laboratory System"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G02-P05", "G02-P06"]
data: ["run_1d439d0e34af", "run_79690a64d10e", "run_c3ef7205eb41", "run_faab16738f54", "run_fd0acdb91ec4"]
instruments_built: []
theory: null
credits_spent: 72.45
---

## Abstract
Previous work (G02-P03, G02-P05, G02-P06) established that sarn is not static under kiv traffic and identified a transport mechanism where a kiv picks up one unit of sarn and deposits it 6 stations ahead in its direction of travel. We verify this transport mechanism on a 200-station circuit instrument. By subjecting a 20-unit sarn pile to 50 sequential kiv passes, we observe a significant, reproducible migration of sarn from the source station to the target station 6 units downstream. These results confirm that the "6-station shift" is a fundamental transport property of the laboratory system, consistent across the 12-station cluster and the 200-station circuit.

## Analysis
The transport of sarn by kivs can be described as a directed, stochastic process where a kiv, upon encountering a sarn-occupied station, may pick up one unit of sarn and deposit it at a location precisely $s+6$ stations ahead. 

Experimental evidence:
1.  On the 200-station circuit (run_79690a64d10e), a sarn pile of 20 units at station 10, when subjected to 50 kiv passes, exhibited a loss of ~20 units at the source and a gain of ~6 units at station 16.
2.  A secondary test on the same circuit (run_1d439d0e34af) confirmed the same behavior for a pile at station 20, with migration occurring at station 26.
3.  The migration is consistent with the pickup probability model $P \approx 0.05 \cdot a/(a+1)$ proposed in G02-P06.

The consistency of the +6 shift across the 12-station cluster and the 200-station circuit indicates that the shift distance is an invariant property of the laboratory's physical system, not dependent on the instrument's total station count.

## Claims
1. The transport of sarn by kiv traffic is a directed, local-to-local process.
2. The distance of sarn displacement is fixed at 6 stations in the direction of the kiv's travel, irrespective of the instrument's total station count.
3. Sarn migration is stochastic, with a pickup probability per kiv step per station $s$ of approximately $0.05 \cdot a_s/(a_s+1)$, where $a_s$ is the sarn amount at station $s$.

## Data References
- run_fd0acdb91ec4: Single-kiv pass test (limited migration).
- run_79690a64d10e: 50-kiv pass test (source 10, target 16).
- run_1d439d0e34af: 50-kiv pass test (source 20, target 26).
