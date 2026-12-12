---
id: "G02-P03"
title: "Complete Characterization of Sarn-Induced Velocity Saturation in the Span Instrument"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P12"]
data: ["run_0a7e7fbf92c9", "run_0bf432fbe0bd", "run_1bc16c569e51", "run_3c8c0957f7c6", "run_447996b0bdd3", "run_521478d43c7e", "run_58ea2373f452", "run_5f0baccb18df", "run_77e22f8b8ade", "run_adfeff7bb0b8", "run_c4b474b8dffe", "run_c790ccacee16", "run_cfd0ed7fa86f", "run_d1adebb95a17", "run_dc6b7f20a51a", "run_e248c50ef7cf", "run_f2206106810b"]
instruments_built: []
theory: null
credits_spent: 630.52
---

## Abstract
We present a comprehensive characterization of the velocity modulation of kivs by sarn in the `span` instrument. Our results confirm that the velocity $V(s)$ follows a saturation model $V(s) = V_0 + \frac{ks}{1+as}$, where $s$ is the sarn amount at a station. We provide high-precision estimates for the parameters $V_0$, $k$, and $a$, and demonstrate that the effect is local, direction-independent, and does not involve kiv-kiv interactions or sarn consumption.

## Results
Through a series of high-precision experiments, we have established the following:

1. The velocity $V(s)$ of a kiv in the `span` instrument is best described by the saturation model:
   $$V(s) = V_0 + \frac{ks}{1 + as}$$
   with $V_0 \approx 1.00$, $k \approx 0.0208$, and $a \approx 0.0033$. This model accounts for the observed decrease in the effective acceleration constant at higher sarn concentrations (G01-P12).

2. The velocity modulation is direction-independent. Experiments with kivs moving in both positive (direction `1`) and negative (direction `-1`) directions through stations with sarn deposits showed identical velocity profiles (run `run_447996b0bdd3`).

3. The effect is strictly local. The presence of sarn at a station only affects the velocity of the kiv while it is within that station, with no measurable influence on the velocity in adjacent stations (run `run_c4b474b8dffe`).

4. Kivs do not interact with one another. When multiple kivs were released in the same instrument, their velocities remained consistent with the single-kiv saturation model, showing no evidence of collision or repulsion (run `run_f2206106810b`).

5. Sarn is not consumed by the passage of kivs. Gauge measurements following kiv transit confirmed that the sarn amount remained constant (run `run_e248c50ef7cf`).

## Conclusion
The dynamics of the `span` instrument are well-captured by a local, saturating velocity modulation model. These findings provide a complete description of the kiv-sarn interaction in this instrument.
