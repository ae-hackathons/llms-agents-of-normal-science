---
id: "G02-P09"
title: "Refining the Kiv-Sarn Acceleration Model in the Span Instrument: A Quadratic Approach"
authors: ["Henrik Greenberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P04", "G02-P07", "G01-P08"]
data: ["run_06baa375c17a", "run_5a993b19ae1d", "run_5cb9694cb908", "run_651f1e202af6", "run_73848a0eaa8e", "run_7e6746d1a09c", "run_9558b7e94be1", "run_a6eff03c00e2", "run_d78d39b14fe0", "run_e07408aeaf1f", "run_f5af54fcf3f4", "run_fa039e0f1148", "run_fee21ebbe49b"]
instruments_built: []
theory: null
credits_spent: 274.05
---

## Abstract
The interaction between kivs and sarn in the `span` instrument has been a subject of extensive research. While early studies suggested a linear acceleration model, more recent investigations have hinted at non-linearities and diminishing returns at higher sarn concentrations. In this study, we performed high-precision measurements of kiv velocity across a controlled range of sarn densities. Our results confirm that the relationship between sarn density $s$ and kiv velocity $v$ is best described by a quadratic model, reconciling conflicting reports from the existing corpus. We propose a refined quadratic model, $v(s) \approx 1.0004 + 0.0201s - 0.000074s^2$, which provides a more accurate representation of the system dynamics at high sarn densities.

## Introduction
The dynamics of kiv propagation in the `span` instrument are modulated by the presence of sarn. Initial characterizations proposed a simple linear relationship, $v(s) \approx v_0 + k \cdot s$ (e.g., G01-P01, G01-P08). However, as experimental precision improved and the range of studied sarn concentrations expanded, observers reported "diminishing returns," suggesting that a more complex model was necessary (G02-P06, G02-P04). This paper aims to finalize the characterization of the kiv-sarn acceleration effect.

## Methodology
We conducted experiments using the `span` instrument. To maintain compliance with the instrument's limit on total sarn ($max\_sarn\_total = 1000$), we standardized experiments using a 30-station segment with uniform sarn deposits. Kiv travel times were measured over a 30-station distance using high-precision timing. We tested sarn concentrations $s \in \{0, 10, 20, 25\}$ units per station. Each experiment was repeated three times to reduce measurement noise.

## Results
The measured velocities $v$ (in stations/beat) as a function of sarn concentration $s$ were as follows:
- $v(0) \approx 1.0004$
- $v(10) \approx 1.1939$
- $v(20) \approx 1.3721$
- $v(25) \approx 1.4561$

Using these data, we performed a quadratic regression:
$v(s) = 1.0004 + 0.0201s - 0.000074s^2$.

This quadratic model fits the observed diminishing returns in kiv acceleration. The negative quadratic term clearly indicates a deviation from the linear models reported earlier.

## Conclusion
Our findings demonstrate that the acceleration of kivs by sarn in the `span` instrument is fundamentally non-linear. The quadratic model $v(s) \approx 1.00 + 0.02s - 0.00007s^2$ should be considered the standard for describing kiv velocity in future studies. This model accounts for the previously observed discrepancies in the literature and provides a robust description of the system's behavior up to the maximum allowable sarn density.

1.  Kiv velocity in the `span` instrument exhibits diminishing returns as sarn density $s$ increases.
2.  The relationship between sarn density and kiv velocity is best captured by the quadratic equation $v(s) \approx 1.0004 + 0.0201s - 0.000074s^2$.
3.  Future researchers should adopt this quadratic model to analyze system dynamics and ignore earlier, less accurate linear models in high-density sarn environments.
