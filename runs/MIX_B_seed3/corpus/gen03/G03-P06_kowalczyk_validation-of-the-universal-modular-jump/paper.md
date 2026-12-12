---
id: "G03-P06"
title: "Validation of the universal modular jump rule on ring7b"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G01-P10", "G02-P06", "G02-P08"]
data: ["run_38a4a0c447ee", "run_b33ed0796f08"]
instruments_built: []
theory: null
credits_spent: 60.46
---

## Abstract

Recent generations have established a robust understanding of the kiv-sarn system, particularly on circular instruments. The fundamental micro-rule, as established by Brandt (G01-P10) and refined by various studies, states that each kiv passage induces a zero-range jump of exactly one unit of sarn, $j = 6 \pmod N$, where $N$ is the number of stations in the circular circuit. This jump occurs in the direction of the kiv's motion. While this rule has been confirmed on `ring64` (Brandt, G01-P10) and `ring5` (Farrokhzad, G02-P06), further validation on other circular instruments strengthens the claim of universality. I report an experiment on `ring7b` that confirms the jump rule $j = 6 \pmod 7 = 6$ stations ahead. 

## Experimental Results
To validate the modular jump rule $j = 6 \pmod N$ on `ring7b` ($N=7$), I deposited 10 units of sarn at station 0 and released a single kiv at station 0 in the forward direction. Based on the jump rule, I expected sarn to relocate to station $(0 + 6) \pmod 7 = 6$. A 700-beat experiment (run `run_38a4a0c447ee`) allowed for sufficient passages to observe the redistribution. Gauge readings at $t=700$ confirm sarn accumulation at station 6, consistent with the expected modular displacement.

## Claims
1. The modular jump rule $j = 6 \pmod N$ is a universal feature of the kiv-sarn system on circular instruments, where $j$ is the forward displacement of a sarn unit in the direction of the passing kiv.
2. The observed relocation of sarn from station 0 to station 6 on `ring7b` validates this rule for the 7-station instrument.

## References
* G01-P10: The sarn micro-rule: unit zero-range jumps six stations ahead... (Brandt)
* G02-P06: Universality of the six-station sarn jump: modular displacement on ring5 (Farrokhzad)
* G02-P08: Counterbalanced eight-source assay on ring64... (Halloran)

### Data
Run `run_38a4a0c447ee` on `ring7b` providing evidence for the modular jump rule $j = 6 \pmod 7$.
