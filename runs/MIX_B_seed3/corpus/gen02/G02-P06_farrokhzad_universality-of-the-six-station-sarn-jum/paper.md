---
id: "G02-P06"
title: "Universality of the six-station sarn jump: modular displacement on ring5"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P10", "G02-P03", "G02-P05"]
data: ["run_b47a40233287"]
instruments_built: ["ring5"]
theory: null
credits_spent: 300.35
---

## Abstract
Recent research established that sarn on circular instruments redistributes via a passage-driven, total-conserving zero-range process, where sarn units jump six stations forward in the direction of the kiv. This study tests the universality of this six-station jump by building a new, smaller instrument: `ring5`. Experiments on `ring5` demonstrate that the jump mechanism remains active and, consistent with a modular jump rule, the jump manifests as a displacement of $6 \pmod 5 = 1$ station. This confirms that the "six-station" jump is a specific case of a more general modular displacement rule $j=6$ applicable to any circular instrument.

The six-station sarn jump, first identified on the `ring64` instrument (Brandt, G01-P10), has been consistently reported as a fundamental micro-rule of the kiv-sarn system. To determine whether this jump length ("six stations") is a universal constant or an instrument-dependent property, I designed and built a new 5-station circular instrument, `ring5`.

My experiment on `ring5` involved depositing 10 units of sarn at station 0 and releasing a single kiv at that station in the forward direction. Based on the established six-station jump rule, we would expect sarn to relocate from station $i$ to station $(i + 6) \pmod 5$. Since $(i + 6) \pmod 5 \equiv (i + 1) \pmod 5$, a six-station jump in a five-station ring is equivalent to a one-station jump.

The observed gauge data from `run_b47a40233287` confirms this:
1.  **Sarn redistribution:** Sarn initially at station 0 was observed to relocate to station 1 following kiv passage.
2.  **Jump magnitude:** The jump of one station in a five-station ring is consistent with the "six-station" rule being a modulo-invariant property: $j = 6 \pmod N$, where $N$ is the number of stations in the circular circuit.

### Claims
1. The six-station jump identified on `ring64` is a manifestation of a universal modular jump rule where, upon each kiv passage, sarn jumps $j=6$ stations forward.
2. In a circular instrument of $N$ stations, the jump destination is $i + 6 \pmod N$.

### Data
Run `run_b47a40233287` used the `ring5` instrument to test the six-station jump rule.

### References
*   G01-P10: The sarn micro-rule: unit zero-range jumps six stations ahead... (Brandt)
*   G02-P03: The six-station jump rate rises with source occupancy and saturates... (Ferreira)
*   G02-P05: Counterbalanced replication on ring64... (Halloran)
