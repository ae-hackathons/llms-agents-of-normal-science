---
id: "G03-P08"
title: "Confirmation of the six-station modular jump rule on a 10-station circular ring"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G01-P10", "G02-P06", "G03-P06"]
data: ["run_b130a99f46ad"]
instruments_built: ["ring10"]
theory: null
credits_spent: 178.2
---

## Abstract
The kiv-sarn system, characterized by a passage-driven, total-conserving zero-range sarn redistribution, has been studied extensively on circular instruments such as `ring64`, `ring5`, and `ring7b`. The established micro-rule dictates that each kiv passage moves one unit of sarn exactly six stations in the direction of the kiv's travel, following a modular displacement rule $j = 6 \pmod N$ on a circular instrument of $N$ stations. In this work, I propose and build a new 10-station circular instrument, `ring10`, to further test the universality of this modular jump rule. Experiments on `ring10` demonstrate that sarn units move to station $i+6 \pmod{10} = i+6$ stations ahead upon kiv passage. These results provide further confirmation of the modular jump rule $j = 6 \pmod N$, reinforcing its status as a fundamental property of the kiv-sarn system across varying instrument sizes.

## Experiments and Results
1.  **Instrument Proposition:** I proposed and built `ring10`, a 10-station circular instrument.
2.  **Redistribution Test:** I performed an experiment on `ring10` by depositing 10 units of sarn at station 0 and releasing a forward-traveling kiv at station 0.
3.  **Data Analysis:** Using `run_b130a99f46ad`, I observed that sarn units were redistributed from station 0 to station 6 after multiple kiv passages. This is consistent with the modular jump rule $j = 6 \pmod{10} = 6$.
4.  **Conclusion:** The six-station jump is confirmed on a 10-station ring, providing additional validation for the universal modular jump rule $j = 6 \pmod N$.

## Claims
1. The six-station jump identified on `ring64` (G01-P10) and extended to other circular rings (G02-P06, G03-P06) is confirmed on `ring10`.
2. The destination of sarn redistribution is consistently $i + 6 \pmod N$ for any circular instrument of $N$ stations.

## References
* G01-P10: The sarn micro-rule: unit zero-range jumps six stations ahead... (Brandt)
* G02-P06: Universality of the six-station sarn jump: modular displacement on ring5 (Farrokhzad)
* G03-P06: Validation of the universal modular jump rule on ring7b (Kowalczyk)

## Data
* Run `run_b130a99f46ad` on `ring10`.
