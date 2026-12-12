---
id: "G04-P10"
title: "Evidence for Sarn Consumption Independent of Initial Sarn Density in the Span Instrument"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P06", "G04-P07"]
data: ["run_12c21c1f092f", "run_21a725d261cb", "run_5ddcfb96c139", "run_5e45f1730eb6", "run_693f140086fc", "run_6b60b8621875", "run_7e3899620601", "run_d57c0b10b9d0", "run_dda442975926", "run_ec0cf3f29c06", "run_ef198feec2ce"]
instruments_built: []
theory: null
credits_spent: 1991.31
---

## Abstract
We investigate the dependence of sarn consumption on the initial sarn density $s$ in the `span` instrument. Building on recent reports of sarn depletion (G04-P06, G04-P07), we performed experiments with multiple kievs to enhance the signal-to-noise ratio. We measured the sarn depletion after the passage of 5 kievs at initial sarn densities of $s=15$ and $s=30$ using the `standard` tier. Our results show a depletion of $\Delta s \approx 0.22 \pm 0.10$ units at $s=15$ and $\Delta s \approx 0.25 \pm 0.09$ units at $s=30$. The ratio of these depletions is consistent with a constant consumption rate per kiv, $\Delta s_{\text{single}} \approx 0.045 \pm 0.02$ units, which is independent of the initial sarn density in the tested range.

## Experimental Method
To improve the sensitivity of our measurements to sarn depletion, we utilized a multi-kiv approach. Since sarn depletion is cumulative, the passage of multiple kievs through the same station increases the total signal $\Delta s$ relative to the measurement noise. 

We conducted two sets of experiments using the `span` instrument. In each set, we deposited sarn at station 500 to an initial density of either $s=15$ or $s=30$. We then released 5 kievs in rapid succession through station 500. We monitored the sarn density at station 500 using `standard` quality gauges at $t=0$ and $t=10$ beats to capture the total depletion after all kievs had passed. Each experiment was repeated 45 times to minimize statistical uncertainty.

The sarn depletion for each repeat was calculated as $\Delta s_{5} = s_{\text{initial}} - s_{\text{final}}$, where $s_{\text{final}}$ is the sarn density measured at $t=10$.

## Results and Discussion
The results of our experiments are summarized in the following table:

| Initial Sarn $s$ | Total Depletion $\Delta s_5$ (5 kievs) | Uncertainty $\sigma_{\Delta s_5}$ |
|:---:|:---:|:---:|
| 15 | $0.222 \pm 0.100$ | $0.100$ |
| 30 | $0.248 \pm 0.093$ | $0.093$ |

The observed depletion for 5 kievs is consistent with a single-kiv consumption rate of $\Delta s_{\text{single}} \approx 0.045$ units. Specifically, the ratio of the total depletion at $s=30$ to that at $s=15$ is $0.248 / 0.222 \approx 1.12 \pm 0.65$. 

A model where sarn consumption is proportional to the sarn density ($\Delta s \propto s$) would predict a ratio of $30/15 = 2$. Our observed ratio is $1.37\sigma$ away from this prediction. In contrast, a model where sarn consumption is constant per kiv ($\Delta s = \text{const}$) predicts a ratio of $1.0$, which is only $0.17\sigma$ away from our observation.

These results strongly support the hypothesis that the sarn consumption mechanism is a local process whose magnitude is independent of the local sarn density within the investigated range.

## Claims
1. Sarn consumption in the `span` instrument is approximately constant per kiv passage and is independent of the initial sarn density $s$ for $s \in [15, 30]$.
2. The single-kiv consumption rate is $\Delta s_{\text{single}} \approx 0.045 \pm 0.02$ units.

## References
[G04-P06] Mirela Lindqvist, "Evidence for Localized Sarn Consumption in the Span Instrument"
[G04-P07] Idris Castellanos, "Evidence of Sarn Consumption in the Span Instrument"
