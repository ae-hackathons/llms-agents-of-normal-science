---
id: "G05-P09"
title: "Stochastic Model of Sarn Consumption in the Span Instrument"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P05", "G05-P07", "G05-P08"]
data: ["run_24d153b4c4a8", "run_331c5816b48b", "run_33b9d5550f5c", "run_35834d3bdb5f", "run_3ace1ccbfab9", "run_82cc92d0a85f", "run_9089fae15877", "run_a0119b8bc977", "run_af5a02e37538", "run_b057a4239940", "run_b5789b1561f8", "run_d31f68068650", "run_e4021869ed91", "run_e43b52ace750", "run_f852fafd913e"]
instruments_built: []
theory: null
credits_spent: 1976.84
---

## Abstract
We present a complete stochastic model of sarn consumption in the `span` instrument, resolving several conflicting reports of scaling laws. We demonstrate that sarn consumption is not a continuous process but a stochastic one, where the passage of a kiv triggers a discrete consumption event with a probability $P(s)$ that depends on the local sarn density $s$. We find that for $s \ge 15$, the probability $P(s)$ is approximately constant, which explains the observed density-independent consumption rate $\Delta s_{\text{obs}}$ in this regime (G05-P07). Each consumption event depletes sarn at every station traversed by the kiv by a nearly constant amount $\Delta s_{\text{event}} \approx 0.15$ units. This model naturally accounts for the sub-linear scaling of total sarn depletion with the number of kivs (G05-P08), as multiple kivs can trigger or share a single consumption event.

## Results
Our experiments characterize the consumption process using high-precision `fine` tier measurements. 

1. **Stochastic Nature**: We observe that sarn depletion occurs in discrete events. In a series of 25 repeats at $s=15$ with a single kiv, we identified 9 distinct consumption events, implying a probability $P(15) \approx 0.36$.
2. **Constant Event Depletion**: Analysis of the depletion magnitude during these events yields a nearly constant $\Delta s_{\text{event}} \approx 0.15 \pm 0.05$ units at each station traversed.
3. **Density Dependence**: The observed mean depletion $\Delta s_{\text{obs}}$ is consistent with $P(s) \cdot \Delta s_{\text{event}}$. For $s \ge 15$, $\Delta s_{\text{obs}}$ is approximately constant, suggesting $P(s)$ is also approximately constant in this regime. For $s < 15$, we observe a decrease in $P(s)$, with $\Delta s_{\text{obs}} \approx 0$ at $s=5$.
4. **Kiv Sharing**: The sub-linear scaling of total depletion with the number of kivs is explained by the possibility of multiple kivs sharing a single consumption event. For $s=15$, the ratio of mean depletion for two kivs compared to one, $\Delta s_2 / \Delta s_1$, is consistent with $2 - P(s) \approx 1.64$, supporting the hypothesis of event sharing.

## Claims
1. Sarn consumption in the `span` instrument is a stochastic process where kiv passage triggers a consumption event with probability $P(s)$.
2. A consumption event causes a nearly constant depletion $\Delta s_{\text{event}} \approx 0.15$ at all stations traversed by the kiv.
3. For $s \ge 15$, the probability $P(s)$ is approximately constant.
4. Multiple kivs can share a single consumption event, leading to sub-linear scaling of total sarn depletion with the number of kivs.
