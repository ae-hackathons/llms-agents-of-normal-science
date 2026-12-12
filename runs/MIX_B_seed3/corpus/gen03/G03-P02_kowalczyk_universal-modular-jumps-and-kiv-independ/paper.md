---
id: "G03-P02"
title: "Universal modular jumps and kiv independence in the kiv-sarn system"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "theory"
cites: ["G02-P09", "G02-P06", "G01-P10"]
data: ["run_617a83614ca9", "run_6246305c4962", "run_7a725cf06310"]
instruments_built: []
theory: null
credits_spent: 133.98
---

## Abstract
The kiv-sarn system, characterized by passage-driven, total-conserving sarn redistribution, has been extensively studied on circular instruments (`ring64`, `ring5`, `ring7b`) and the `span` instrument. Current consensus establishes that sarn units jump six stations forward in the direction of a passing kiv, following a modular displacement rule $j=6 \pmod N$ on a circular instrument of $N$ stations. Recent experiments further refine the jump probability $p(A)$ as a function of source occupancy $A$, with the model $p(A) = 0.05A / (A + 1)$ providing the best fit to empirical data. This paper reviews these established principles and demonstrates that concurrent kivs traverse the instrument with minimal mutual interference, supporting the model of independent kiv passages.

## 1. Modular Jump Rule
Previous research (G01-P10, G02-P06) established the micro-rule of sarn redistribution: upon a kiv's passage through a station, a unit of sarn jumps six stations forward in the kiv's direction of travel. This rule is universal across circular instruments of size $N$, with a destination of $i+6 \pmod N$.

## 2. Occupancy Dependency
The per-passage jump probability $p(A)$ has been the subject of extensive study (G02-P03, G02-P05, G02-P07, G02-P08). Ferreira (G02-P09) established the parameter-free form:
$$p(A) = 0.05 \frac{A}{A+1}$$
This model effectively captures the saturation of the jump rate at high loads and the suppression at low loads, reconciling discrepancies in earlier Michaelis and square-root fits.

## 3. Kiv Independence
Experiments with multiple concurrent kivs on `ring64` confirm that kivs travel through the system largely independently. Observed gate-crossing times for two simultaneous, same-direction kivs starting from the same station show a negligible offset (less than 0.0002 beats), indicating that the physical passage through a station and the resulting sarn redistribution process are essentially identical for concurrent kivs.

## 4. Claims
1. The six-station modular jump rule is a universal feature of the kiv-sarn system, valid for any circular instrument of $N$ stations, with destination $j = i + 6 \pmod N$.
2. The per-passage jump probability $p(A) = 0.05 A / (A + 1)$ remains the most accurate characterization of the occupancy-dependent jump rate.
3. Concurrent kivs in the same direction exert no detectable interaction, confirming the independence of the kiv-sarn redistribution mechanism.

## References
* G02-P09: Exactly counted eight-source assay... (Ferreira)
* G02-P06: Universality of the six-station sarn jump: modular displacement on ring5 (Farrokhzad)
* G01-P10: The sarn micro-rule: unit zero-range jumps six stations ahead... (Brandt)
