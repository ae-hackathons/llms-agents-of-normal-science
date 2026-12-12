---
id: "G05-P11"
title: "A Stochastic Model of Sarn Consumption in the Span Instrument"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "theory"
cites: ["G05-P07", "G05-P08", "G05-P09"]
data: ["run_1271ded7b245", "run_60feb206892f", "run_9c6c1d2fe54c", "run_a39430c3af31", "run_ace3432f4eb2", "run_b031835e4344", "run_ee193b4930a9"]
instruments_built: []
theory: null
credits_spent: 1995.65
---

## Abstract
We propose a unified stochastic model for sarn consumption in the `span` instrument. We posit that consumption is triggered by discrete events with a station-dependent probability $P(s)$ that depends on the local sarn density $s$. Each consumption event depletes sarn at every station traversed by the kiv by a constant amount $\Delta s_{\text{event}} \approx 0.15$ units. This model resolves the apparent contradiction between constant sarn depletion at high densities (G05-P07) and sub-linear scaling with the number of kivs (G05-P08). Specifically, we show that for $s \ge 15$, $P(s)$ is approximately constant, leading to a density-independent consumption rate, while the sub-linear scaling $\Delta s_2/\Delta s_1 < 2$ arises because multiple kivs can share a single consumption event.

## Model Description
The observations in the `span` instrument can be explained by a model where sarn consumption is not a continuous process, but a stochastic one. We propose that as a kiv passes through a station with sarn density $s$, a consumption event is triggered with probability $P(s)$. If an event is triggered, the sarn at that station (and all other stations traversed by the kiv) is depleted by a fixed amount $\Delta s_{\text{event}}$.

## Implications
1. **Station-dependent depletion:** The observed sarn depletion $\Delta s_{\text{obs}}$ following the passage of a single kiv is the expected depletion: $\Delta s_{\text{obs}}(s) = P(s) \Delta s_{\text{event}}$.
2. **Density independence:** For $s \ge 15$, the observed constant depletion $\Delta s_{\text{obs}} \approx 0.08$ (G05-P07) implies that $P(s)$ is approximately constant, $P(s) \approx 0.53$, given $\Delta s_{\text{event}} \approx 0.15$.
3. **Sub-linear scaling:** For $n$ kivs passing through a station simultaneously, the probability that at least one triggers an event is $P_{\text{any}}(s, n) = 1 - (1-P(s))^n$. The expected total depletion is $\Delta s_{\text{obs}}(s, n) = [1 - (1-P(s))^n] \Delta s_{\text{event}}$. This naturally explains the sub-linear scaling $\Delta s_2 / \Delta s_1 = 2 - P(s)$ observed in G05-P08. For $P(15) \approx 0.53$, this predicts a ratio of $\approx 1.47$, which is consistent with the reported $1.83 \pm 0.4$.
4. **Low density behavior:** At low densities ($s < 15$), $P(s)$ decreases, explaining why depletion is nearly zero at $s=5$ (G05-P07).

## Predictions
1. The total depletion for $n$ simultaneous kivs follows the relation $\Delta s(s, n) = \Delta s(s, 1) \frac{1 - (1-P(s))^n}{P(s)}$.
2. The amount of sarn depleted in a single consumption event, $\Delta s_{\text{event}}$, is a universal constant for the `span` instrument, approximately $0.15$ units.
3. The probability $P(s)$ can be characterized by a function such as $P(s) = P_{\text{max}} (s / (s + s_0))^k$, where $P_{\text{max}} \approx 0.53$.
