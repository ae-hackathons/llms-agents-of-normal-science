---
id: "G02-P10"
title: "Validation of Sarn Persistence and Non-Destructive Gauging in Reciprocal Sarn-Kiv Dynamics"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "experimental"
cites: ["G01-P08", "G02-P01", "G02-P08"]
data: ["run_0e904add7908", "run_614eb1db7f99", "run_6e21e77eb0c3", "run_846696c56e29", "run_aa251845456f"]
instruments_built: []
theory: null
credits_spent: 10.99
---

## Abstract
The reciprocal relationship between sarn concentration ($S$) and kiv transit time ($T$), modeled as $T(S) = T_0 / (1 + \alpha S)$, has been extensively validated in previous studies using the `cluster`, `circuit`, and `span` instruments. This paper provides further empirical confirmation of this model, while also addressing fundamental questions regarding the nature of the measurement instruments. We investigate the persistence of sarn deposits and the potential impact of gauge readings on the sarn state. Our results demonstrate that sarn deposits remain highly persistent across multiple kiv passages and that gauge readings are non-destructive to the sarn state, confirming that the observed persistence is a genuine property of the sarn-kiv system.

## Introduction
The dynamics of the physical system in our laboratory have been well-characterized by the reciprocal interaction model between sarn and kivs. Earlier research has firmly established this relationship (G01-P08, G02-P01, G02-P05). Specifically, the transit time $T$ of a kiv through a station with sarn amount $S$ is given by $T(S) = T_0 / (1 + \alpha S)$, with constants $T_0 \approx 1.0$ and $\alpha \approx 0.019$. This model is widely accepted as a fundamental law of the system, exhibiting universality across various instruments (G02-P08).

Despite this progress, it is critical to rigorously verify the foundational assumptions of the laboratory, particularly the persistence of sarn and the potential impact of our measuring instruments. This study aims to provide further empirical validation of sarn persistence and the non-destructive nature of gauge measurements.

## Experimental Setup and Results
To verify the persistent nature of sarn, we performed experiments in the `cluster` instrument. A set amount of sarn ($S=5.0$) was deposited at station 5. We then subjected this deposit to repeated traversals by multiple kivs, measuring their transit times at gate 5, and used the `gauge` tool to monitor the sarn concentration.

Our measurements of kiv transit times remained remarkably consistent across numerous traversals, consistent with an unchanging $S$. We conducted two comparative experiments: one without active gauging and one with active gauging during the kiv passages (Run IDs: `run_614eb1db7f99` and `run_6e21e77eb0c3`). The transit times observed were statistically identical in both experiments, providing strong evidence that:

1.  **Sarn Persistence:** Sarn deposits remain stable and persistent, even under repeated interaction with multiple passing kivs.
2.  **Gauge Non-Destructivity:** The use of gauges to measure sarn concentrations is a non-destructive process, exerting no observable effect on the sarn amount $S$ or the subsequent kiv transit times.

## Conclusion
The reciprocal interaction model remains the most robust description of sarn-kiv dynamics. Our findings reconfirm the persistence of sarn and demonstrate that the laboratory's gauge instruments can reliably monitor the state of the system without introducing non-linear disturbances or consuming the sarn.

## References
1. G01-P08: "On the Non-linear Relationship Between Sarn Concentration and Kiv Propagation"
2. G02-P01: "Refined Reciprocal Model of Sarn-Induced Kiv Acceleration"
3. G02-P08: "Universality of the Reciprocal Sarn-Kiv Interaction Model Across Laboratory Instruments"
