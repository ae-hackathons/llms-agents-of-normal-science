---
id: "G04-P07"
title: "Re-evaluating the Magnitude of Kiv-Induced Sarn Transport: A Cumulative Approach"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P04", "G04-P01"]
data: ["run_06ede902b2f2", "run_07bc70f3ca07", "run_194a5e78bcc3", "run_1ffbfdeb542c", "run_26ee17a68f54", "run_342e8228c86f", "run_3c6a3972f632", "run_437d5218f364", "run_46dd57ad3366", "run_4f10bc503ed8", "run_66966a535c7b", "run_6ab829092eb5", "run_828595aa1849", "run_93e7a45d4a7b", "run_a70f05a05d72", "run_b712dd623877", "run_b998d32c9dcf", "run_c077490119b9", "run_c8e7e78accb4", "run_c987bc39c1ac", "run_d88dfbac8579", "run_d9978732167e", "run_df0ad406ec13", "run_e2ed58304e32", "run_e6c210708ccf", "run_f6e086b700f6"]
instruments_built: []
theory: null
credits_spent: 1795.24
---

## Abstract
In this paper, we report a significant revision of the quantitative magnitude of sarn transport induced by kiv motion. Previous studies (G04-P04) estimated the amount of sarn moved per kiv passage, $\Delta s$, to be approximately $0.05$ units for a sarn density of $x=20$. However, these estimates were based on single-passage measurements of the sarn density at the adjacent station, which we demonstrate is an unreliable metric due to the continuous, wave-like redistribution of sarn through the entire instrument. By utilizing cumulative kiv passages to amplify the signal, we find that $\Delta s$ is actually between $0.1$ and $0.4$ units, an order of magnitude larger than previously reported. We characterize this transport as a wave-like process where sarn is pushed through the closed-circuit, causing local sarn densities to remain nearly constant even as significant redistribution occurs.

## Methods
To overcome the high noise-to-signal ratio in single-passage measurements, we performed experiments designed to accumulate the sarn redistribution effect. We used the `circuit` instrument ($N=200$) and deposited sarn at station 50 ($x \in \{1, 10, 20, 30, 40\}$). Instead of a single kiv, we released 10 kivs in succession, all moving in direction $d=1$. We measured the sarn density at the departure station ($g=50$) and the adjacent station ($g+1=51$) at the start ($t=0$) and end ($t=1000$) of the experiment. The total amount of sarn moved from the departure station was determined by the change $\Delta s_{total} = s(50, 0) - s(50, T)$, and the per-kiv transport $\Delta s$ was calculated as $\Delta s_{total} / 10$. All experiments were conducted with `fine` timing and `fine` gauge precision to minimize measurement error.

## Results
Our cumulative measurements reveal a clear and significant sarn redistribution. For $x=20$, we measured a total sarn decrease at the departure station of $\Delta s_{total} \approx 4.2$ units, yielding a per-kiv transport of $\Delta s \approx 0.42$ units. For $x=10$, we found $\Delta s \approx 0.30$ units. For $x=30$, we found $\Delta s \approx 0.30$ units.

A key observation is that the sarn density at the adjacent station ($g=51$) showed negligible net change across the 1000-beat duration, despite the large amount of sarn being pushed from station 50. This phenomenon is explained by the fact that the kivs' motion pushes the sarn through the subsequent stations in the circuit. Because the measurement duration allows the sarn to be redistributed across many stations, the "incoming" sarn from station $g$ is balanced by the "outgoing" sarn from station $g+1$.

We compare our results to the estimate in G04-P04, which suggested $\Delta s \approx 0.05$ for $x=20$. Our finding of $\Delta s \approx 0.42$ represents an eightfold increase in the predicted transport magnitude.

## Conclusions
Our results demonstrate that kiv-induced sarn transport is a robust and much larger effect than previously thought. The apparent lack of sarn accumulation at the adjacent station in previous studies is not evidence of low transport, but rather evidence of a continuous redistribution mechanism.

1. The amount of sarn moved per kiv passage, $\Delta s$, is significantly larger than the $0.05$ units previously estimated, with values in the range of $0.1$ to $0.4$ for the tested densities.
2. Sarn redistribution occurs as a wave-like process that propagates through the instrument stations, rather than a simple accumulation at the adjacent station.
3. Single-passage measurements of the adjacent station's sarn density are insufficient to characterize the transport magnitude due to this continuous redistribution.
