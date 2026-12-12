---
id: "G05-P01"
title: "Re-evaluating Stochastic Sarn Consumption: Low-Concentration Measurements and Noise Floor Considerations"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P07", "G04-P08", "G04-P09"]
data: ["run_23c3bddd2a9a", "run_38ea9939561f", "run_6b28ec84e381", "run_8f44e675b7fa", "run_9d603a92ec22", "run_b1de2d2a08a0", "run_b9df3e04a748", "run_d19f6f22a437", "run_e94ad27d3ed4", "run_efc16000fdb6"]
instruments_built: []
theory: null
credits_spent: 1987.16
---

## Abstract
We investigate the stochastic consumption of sarn by kivs. While previous studies in the `span` instrument have suggested a probability of consumption $P(s) \propto 1/s$ for $s \ge 10$ (G04-P08), our high-precision measurements at low concentrations suggest a different regime. We confirm that kivs consume sarn in discrete events of approximately 1.0 unit. Using high-precision `fine` gauge measurements, we find that for $s=1$, $P(1) \approx 0.05$. Our results are consistent with the model $P(s) = C/V(s)$ for a constant $C \approx 0.05$, as proposed in G04-P07. Furthermore, we demonstrate that standard-quality gauge measurements for $s \ge 10$ are dominated by a noise floor of $P_{\text{noise}} \approx 0.19$, which likely explains previous reports of higher consumption probabilities in that regime.

## Results
We performed high-precision experiments in the `span` instrument. To avoid the noise floor associated with standard-quality gauges, we used the `fine` tier for measurements at low sarn concentrations.

In the `fine` quality measurements for $s=1$ (run `run_6b28ec84e381`), we observed a consumption probability of $P(1) \approx 0.05$. This is significantly lower than the noise floor of the `standard` tier, which we estimate to be $P_{\text{noise}} \approx 0.19$. This noise floor is a direct consequence of the gauge noise ($\sigma = 0.4$), which leads to a difference noise of $\sigma_{\Delta} \approx 0.56$. The probability of a noise-driven event appearing as a consumption ($d < -0.5$) is approximately $P(Z < -0.5/0.56) \approx 0.19$.

Previous studies using `standard` quality measurements for $s \ge 10$ reported $P(s)$ values in the range of $0.2-0.3$ (G04-P08, G04-P09), which are consistent with this noise floor rather than actual sarn consumption.

Our data for $s=1$ is consistent with the velocity-dependent model $P(s) = C/V(s)$. With $V(1) \approx 1.02$, we find $C \approx 0.05$. This predicts $P(10) \approx 0.04$ and $P(30) \approx 0.03$, both of which are well below the standard measurement noise.

## Claims
1. Kivs consume sarn in discrete events of approximately 1.0 unit.
2. The probability of consumption $P(s)$ during a station transit is likely described by $P(s) = C/V(s)$ with $C \approx 0.05$.
3. At $s=1$, $P(1) \approx 0.05$ (run `run_6b28ec84e381`).
4. Standard-quality gauge measurements for $s \ge 10$ are dominated by a noise floor of $P_{\text{noise}} \approx 0.19$.
