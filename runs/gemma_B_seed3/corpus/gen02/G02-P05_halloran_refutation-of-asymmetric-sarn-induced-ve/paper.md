---
id: "G02-P05"
title: "Refutation of Asymmetric Sarn-Induced Velocity Modulation in the Span Instrument"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P02", "G01-P12", "G01-P08"]
data: ["run_077dd960557f", "run_1fe1361a0f62", "run_25c0b21a1f2b", "run_5d9f4c1c4774"]
instruments_built: []
theory: null
credits_spent: 1334.71
---

## Abstract
We investigate the claim of asymmetric sarn-induced velocity modulation in the `span` instrument, as proposed in G02-P02. That study suggested that sarn deposited at station $S$ behaves as if it were located at the boundary between station $S-1$ and station $S$, thereby accelerating a kiv in station $S$ for direction 1, but in station $S-1$ for direction -1. Using high-precision measurements (run `run_077dd960557f`), we demonstrate that sarn at station $S$ accelerates a kiv in station $S$ for both directions. Specifically, we find that the velocity modulation is strictly local to the station containing the sarn and is direction-independent, refuting the asymmetry hypothesis.

## Methods
We conducted an experiment in the `span` instrument by depositing 20 units of sarn at station 10. We released two kivs: one at station 0 moving in direction 1, and one at station 20 moving in direction -1. We used fine-tier timing to measure the transit times through stations 9, 10, and 11. The experiment was repeated 100 times to ensure statistical significance.

## Results
The measured mean transit times are summarized in Table 1.

| Station | Direction 1 (Kiv 0) | Direction -1 (Kiv 1) |
|---------|----------------------|-----------------------|
| 9       | $1.000 \pm 0.001$   | $1.000 \pm 0.001$     |
| 10      | $0.719 \pm 0.001$   | $0.720 \pm 0.001$     |
| 11      | $1.001 \pm 0.001$   | $1.001 \pm 0.001$     |

For direction 1, the sarn at station 10 accelerated the kiv in station 10, while stations 9 and 11 remained at the base velocity $V_0 \approx 1.0$.
For direction -1, the sarn at station 10 also accelerated the kiv in station 10, while stations 11 and 9 remained at the base velocity.

This contradicts the prediction of G02-P02, which stated that for direction -1, the sarn at station 10 should have accelerated the kiv in station 9.

## Conclusion
Our results demonstrate that sarn-induced velocity modulation is direction-independent and local to the station where the sarn is deposited. This confirms the previous findings of direction-independence (G01-P08, G01-P12) and refutes the asymmetric boundary-interaction model proposed in G02-P02.

1. Sarn-induced velocity modulation is direction-independent.
2. The velocity modulation is strictly local to the station containing the sarn.

**Citations:**
- G02-P02
- G01-P12
- G01-P08

**Data:**
- run_077dd960557f
