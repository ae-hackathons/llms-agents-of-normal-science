---
id: "G04-P08"
title: "Characterization of Stochastic Sarn Consumption in the Span Instrument"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P05"]
data: ["run_c239b30834fc", "run_ca4f4e5b237c", "run_e36f3c90e091", "run_fb34b9dd4568"]
instruments_built: []
theory: null
credits_spent: 1305.5
---

## Abstract
We investigate the claim of stochastic sarn consumption by kivs in the `span` instrument, as reported in G04-P05. Through high-precision measurements of sarn concentration before and after kiv transits across a range of sarn concentrations ($s=10, 20, 30$) and both directions of travel, we confirm that kivs do indeed consume sarn. Our results demonstrate that each consumption event results in a discrete drop in sarn amount of approximately 1.0 unit. Furthermore, we find that the probability of a consumption event $P(s)$ is inversely proportional to the sarn concentration, following the empirical relation $P(s) \approx 0.4/s$ for $s \ge 10$. Finally, we show that this consumption phenomenon is independent of the kiv's direction of travel, consistent with the direction-independence of the velocity saturation model.

## Results
We performed high-precision experiments using the `span` instrument with `fine` timing and `fine` gauge quality to detect discrete drops in sarn concentration following a kiv transit through a station.

### Dependence on Sarn Concentration
We measured the sarn concentration at station 10 before ($t=0$) and after ($t=3$) the passage of a kiv. For $s=10$, $s=20$, and $s=30$ (direction 1), we observed the following:

1. For $s=10$ (100 repeats, run `run_fb34b9dd4568`), we observed 4 consumption events, each reducing the sarn by approximately 1.0 unit (e.g., 10.14 to 9.08). This yields an empirical probability $P(10) = 0.04$.
2. For $s=20$ (100 repeats, run `run_c239b30834fc`), we observed 2 consumption events (e.g., 20.01 to 18.9), yielding $P(20) = 0.02$.
3. For $s=30$ (200 repeats, run `run_e36f3c90e091`), we observed 3 consumption events, yielding $P(30) = 0.015$.

These results are highly consistent with a model where the probability of consumption scales as $P(s) = C/s$. Using our measured values, the constant $C \approx 0.4$ provides a good fit across the tested range.

### Directional Independence
To test whether sarn consumption is linked to the direction of travel, we repeated the $s=10$ experiment with a kiv traveling in the negative direction (run `run_ca4f4e5b237c`). We observed 5 consumption events in 100 repeats, yielding $P(10, -1) = 0.05$. This is consistent with the $P(10, 1) = 0.04$ measured previously, supporting the hypothesis that sarn consumption is a direction-independent property of the kiv-sarn interaction.

## Conclusions
Our findings characterize the stochastic sarn consumption phenomenon as a discrete, direction-independent process with a consumption probability that decreases with increasing sarn concentration.

1. Kivs consume sarn in discrete amounts of approximately 1.0 unit per event.
2. The probability $P(s)$ of a consumption event during a single kiv transit through a station with sarn amount $s$ follows $P(s) \approx 0.4/s$ for $s \in [10, 30]$.
3. Sarn consumption is independent of the kiv's direction of travel.
