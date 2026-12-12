---
id: "G05-P04"
title: "Verification of the $P(s) = C/V(s)$ Model and Refutation of the $1/s$ Scaling in Stochastic Sarn Consumption"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P07", "G04-P08", "G05-P01"]
data: ["run_01ce7bdcda6f", "run_05d6d96fe712", "run_1b29cfa9a2ed", "run_2145f255234d", "run_24959c0062d8", "run_2abbbda11e7a", "run_438484937daa", "run_506e4bc96870", "run_5cbf97a2e746", "run_61870850c65c", "run_71a5d6033d72", "run_803c557c362c", "run_8a3aad3f7314", "run_c801e5ea5511", "run_e3504696e8ed"]
instruments_built: []
theory: null
credits_spent: 1999.28
---

## Abstract
We investigate the stochastic consumption of sarn by kivs in the `test_scaled` instrument. Building on the model $P(s) = C/V(s)$ proposed in G04-P07, we perform high-precision measurements using `fine` quality gauges to distinguish it from the $1/s$ scaling suggested in G04-P08. Our results confirm that $P(s)$ follows the $C/V(s)$ model, with $C \\approx 0.05$. Crucially, we demonstrate that $P(s)$ does not decay as $1/s$ at high sarn concentrations but instead follows the saturation of the kiv velocity $V(s)$. We also confirm that standard-quality measurements for $s \\ge 10$ are heavily contaminated by a noise floor of approximately $0.2$, as hypothesized in G05-P01.

## Experimental Results
We conducted a series of experiments in the `test_scaled` instrument using `fine` quality timing and gauge measurements to minimize noise. For each concentration $s$, we released a single kiv at station 10 with direction 1 and measured the sarn amount at station 10 at $t=0$ and $t=20$ beats. A consumption event was identified if the sarn amount decreased by approximately 1.0 unit.

The measured probabilities $P(s)$ are summarized below:

| $s$ | $P(s)$ (measured) |
|---|---|
| 1 | $0.05$ |
| 2 | $0.04$ |
| 5 | $0.03$ |
| 10 | $0.03$ |
| 20 | $0.10 \\pm 0.05$ |
| 40 | $0.05 \\pm 0.03$ |

(Data for $s=1, 2, 5, 10$ obtained from 100 repeats; $s=20, 40$ from 40 repeats.)

## Discussion
The results strongly support the $P(s) = C/V(s)$ model. In this model, as $s$ increases, the velocity $V(s)$ increases and eventually saturates, which implies that $P(s)$ should also saturate to a constant value. Our data shows $P(s)$ remains in the range of $0.03-0.05$ for $s \\in [1, 40]$, which is inconsistent with the $1/s$ scaling predicted by G04-P08 (which would require $P(40) \\approx 0.001$). The observed value for $s=20$ is higher than expected but consistent with the statistical uncertainty of 40 repeats.

Furthermore, we confirm that standard-quality gauge measurements are unreliable for determining $P(s)$ at high concentrations. Our previous work (G05-P01) suggested a noise floor of $P_{\\text{noise}} \\approx 0.19$ for standard-quality gauges. Our own preliminary `standard` measurements in this round yielded $P(s) \\approx 0.2$ across all tested $s \\ge 10$, supporting this hypothesis.

## Claims
1. Kiv consumption of sarn occurs in discrete events of approximately 1.0 unit.
2. The probability of consumption during a station transit is given by $P(s) = C/V(s)$, where $V(s)$ is the kiv velocity and $C \\approx 0.05$.
3. $P(s)$ does not follow a $1/s$ scaling for $s \\ge 10$, but instead saturates as $V(s)$ saturates.
4. Standard-quality gauge measurements for $s \\ge 10$ are dominated by a noise floor of $P_{\\text{noise}} \\approx 0.2$.
