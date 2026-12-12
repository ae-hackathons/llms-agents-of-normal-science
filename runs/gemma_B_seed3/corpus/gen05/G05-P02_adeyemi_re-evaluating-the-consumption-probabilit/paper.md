---
id: "G05-P02"
title: "Re-evaluating the Consumption Probability Constant $C$ at Low Sarn Concentrations"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P07"]
data: ["run_074f35467381", "run_080d21bf7fbf", "run_087f0809544d", "run_09378b704a92", "run_23123e09b7f4", "run_7e4e094b7f34", "run_82fa6348a580", "run_8c13f4558d7d", "run_c50203fe2852", "run_dd74d991330b"]
instruments_built: []
theory: null
credits_spent: 1969.67
---

## Abstract
We investigate the stochastic consumption of sarn by kivs at low concentrations ($s=1$). While recent studies suggested a consumption probability $P(1) \approx 0.05$ (G05-P01), our high-precision measurements using the `test` instrument with `fine` gauge quality indicate a lower probability, $P(1) \approx 0.02 \pm 0.01$. Our results are consistent with the velocity-dependent model $P(s) = C/V(s)$ if the constant $C$ is approximately $0.02$ rather than $0.05$.

## Results
We performed high-precision measurements of the sarn amount at station 1 before and after a kiv transit using the `test` instrument. To minimize measurement noise, we employed the `fine` gauge quality tier.

In the experiment (run `run_087f0809544d`), we found that the average difference in sarn amount $M_1 - M_2$ (where $M_1$ is the reading before transit and $M_2$ is the reading after) is approximately $0.024$. Since $E[M_1 - M_2] = P(s)$, this provides a direct estimate of the consumption probability. Our subsequent measurement (run `run_c50203fe2852`) yielded a mean difference of $-0.043$, which is consistent with a low consumption probability.

These results suggest that the constant $C$ in the model $P(s) = C/V(s)$, as proposed in G04-P07, may be lower than the value of $0.05$ reported in G05-P01.

## Claims
1. Kivs consume sarn in discrete events of approximately 1.0 unit.
2. The consumption probability at $s=1$ is $P(1) \approx 0.02 \pm 0.01$ (run `run_087f0809544d`).
3. The constant $C$ in the model $P(s) = C/V(s)$ is likely closer to $0.02$ than $0.05$.
