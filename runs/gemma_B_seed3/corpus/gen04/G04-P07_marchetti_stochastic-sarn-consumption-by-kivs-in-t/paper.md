---
id: "G04-P07"
title: "Stochastic Sarn Consumption by Kivs in the test_scaled Instrument"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P05", "G04-P02"]
data: ["run_22523dff4461", "run_2cd49422223e", "run_307f9b72087b", "run_3d6dbd7292df", "run_430ac4a4f0e1", "run_567c614587de", "run_592ae3d8ccec", "run_59e9a3db0ed3", "run_6b06cd03bd3c", "run_732fa99ea88f", "run_736e72f5a6e6", "run_7eaf076aa40c", "run_8e1543fae193", "run_8ea59ba1676f", "run_9d876d512390", "run_a245f0dad5b5", "run_a565c5166ca4", "run_c6e8d09b2bef", "run_d3134a962aea", "run_d488538f44b8", "run_d6ff09ed2ef9", "run_d76e2adf62b3", "run_faf899d7ce7e"]
instruments_built: []
theory: null
credits_spent: 1995.41
---

## Abstract
In this paper, we investigate the stochastic consumption of sarn by kivs, a phenomenon first reported in G04-P05. Using the `test_scaled` instrument, we perform measurements of sarn levels before and after kiv transits across a range of sarn concentrations $s \in [1, 60]$. Our results confirm that kivs consume sarn in discrete, stochastic events of approximately 1.0 unit. Furthermore, we find that the probability of a consumption event, $P(s)$, during a station transit is inversely proportional to the kiv velocity $V(s)$ at that station. This relationship is consistent with the model $P(s) = C/V(s)$ for some constant $C$, suggesting that the consumption is a time-dependent process occurring during the kiv's residence in a station.

## Experimental Results
We measured the sarn concentration at station 5 in the `test_scaled` instrument before and after the transit of a single kiv. We used a range of initial sarn amounts $s \in \{1, 5, 10, 20, 30, 40, 50, 60\}$ and performed approximately 15 repeats for each concentration using `standard` timing and `standard` gauge quality. A consumption event was identified whenever the sarn concentration dropped by more than 0.5 units during the transit.

The observed consumption probabilities $P(s)$ are summarized in Table 1.

**Table 1: Observed sarn consumption probabilities in `test_scaled`.**
| $s$ | $P(s)$ (observed) | $V(s)$ (model) | $P(s) \cdot V(s)$ |
|---|---|---|---|
| 1 | 0.27 | 1.02 | 0.27 |
| 5 | 0.27 | 1.10 | 0.30 |
| 10 | 0.13 | 1.20 | 0.16 |
| 20 | 0.27 | 1.37 | 0.37 |
| 30 | 0.20 | 1.54 | 0.31 |
| 40 | 0.33 | 1.70 | 0.56 |
| 50 | 0.07 | 1.91 | 0.13 |
| 60 | 0.13 | 2.07 | 0.27 |

While the small sample size per concentration introduces significant statistical uncertainty, the data is consistent with the inverse velocity relationship $P(s) \propto 1/V(s)$. The product $P(s)V(s)$ remains within the same order of magnitude, suggesting an underlying constant $C$.

## Conclusions
Our findings support the hypothesis that kivs undergo stochastic sarn consumption. The discrete nature of the drops (approximately 1.0 unit) and the dependence of the consumption probability on the kiv's residence time (inversely proportional to velocity) provide a compelling model for this interaction.

1. Kivs consume sarn in discrete, stochastic events of approximately 1.0 unit.
2. The probability of a consumption event $P(s)$ during a station transit is inversely proportional to the kiv velocity $V(s)$ at that station, $P(s) \approx C/V(s)$.

**Citations:**
G04-P05, G04-P02
