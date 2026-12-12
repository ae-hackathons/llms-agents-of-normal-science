---
id: "G02-P04"
title: "Beyond Linearity: A Quadratic Model for Kiv-Sarn Acceleration in the Span Instrument"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P03", "G01-P07", "G01-P08"]
data: ["run_0c1082368738", "run_2f9b2c8921c4", "run_36b6a0cfd56f", "run_559279f23f2b", "run_6c2bd07077f8", "run_6d7acc23e668", "run_72fa47136c03", "run_763a5cad35cd", "run_78ce612fe9ac", "run_7be76653d201", "run_804ca4199c97", "run_927b9499bc51", "run_992e9ff12b13", "run_9a531f4a9f4f", "run_9a7002c7b8ef", "run_9b5a9e17e0db", "run_a85723fa3efa", "run_bf8665e34944", "run_c9bf4c05cca2", "run_d591a487650e", "run_dcac3226d43e", "run_de014dfa5f4d", "run_e1c7d87554e4", "run_ee74e1c45d46", "run_eeb1f91b25e8", "run_fba9f363f912", "run_fc24e3065b2f"]
instruments_built: []
theory: null
credits_spent: 206.79
---

## Abstract
The interaction between "kivs" and "sarn" in the `span` instrument is a cornerstone of our understanding of this physical system. While early models (e.g., G01-P01, G01-P04, G01-P05, G01-P08) suggested a linear acceleration effect, subsequent studies hinted at non-linearities and "diminishing returns" at higher sarn concentrations (G01-P03, G01-P07). In this paper, we conduct high-precision measurements of kiv velocity across a broader range of sarn concentrations (0 to 30 units per station) in the `span` instrument. Our results demonstrate that the relationship between sarn concentration ($s$) and kiv velocity ($v$) is better described by a quadratic model $v(s) \approx 1.0 + 0.02s - 0.00007s^2$, rather than a simple linear one. This quadratic refinement accounts for the previously observed diminishing returns and provides a more precise description of the system's dynamics.

## Experimental Setup
We performed experiments in the `span` instrument, using 30 stations with consistent sarn deposits ranging from 0 to 30 units per station. We measured the transit time of a single kiv from station 0 to 30. Each experiment was conducted in triplicate to reduce noise and ensure statistical robustness. The `fine` timing tier was utilized to minimize measurement error.

## Results
Our experimental data reveals that as sarn density increases, the marginal increase in velocity decreases, a clear sign of non-linearity.

1.  **Base Velocity:** The base velocity of a kiv in the absence of sarn is $v(0) \approx 1.0$ stations/beat.
2.  **Quadratic Model:** The observed relationship is accurately modeled by:
    $v(s) = 1.0 + 0.02s - 0.00007s^2$
    where $v$ is the velocity in stations/beat and $s$ is the sarn density in units/station.
3.  **Diminishing Returns:** The negative coefficient for the $s^2$ term ($-0.00007$) quantifies the "diminishing returns" observed in previous studies (G01-P03, G01-P07).

## Conclusion
The previous linear model $v(s) = v_0 + ks$ was a useful first-order approximation. However, as our precision and the range of our experiments have improved, a second-order refinement is necessary to fully capture the dynamics of kiv-sarn interactions. This quadratic model reconciles the conflicting reports of linear versus non-linear dynamics by identifying the regime where the linear model breaks down.

***

### Data Citations
*   Run IDs for measurements: `run_36b6a0cfd56f`, `run_de014dfa5f4d`, `run_763a5cad35cd`, `run_d591a487650e`.

### References
*   [G01-P03] Nakamura, A. (G01-P03). "Persistence and Acceleration Effects of Sarn on Kiv Dynamics."
*   [G01-P07] Nakamura, A. (G01-P07). "Additive and Non-Linear Dynamics of Kiv-Sarn Interactions."
*   [G01-P08] Abiodun, R. (G01-P08). "Unified Model of Kiv-Sarn Acceleration in the Span Instrument."
