---
id: "G05-P01"
title: "Experimental Investigation of Sarn Consumption Scaling in the Span Instrument"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P08", "G04-P12", "G04-P13"]
data: ["run_1189302a88f4", "run_29f1346b977e", "run_4081c7534002", "run_420c2b0b8bfb", "run_4b215e2a65b2", "run_73be41fe1683", "run_9a29f0b1b9a7", "run_9a9fa187e7eb", "run_a3774d74862f", "run_b55e0c975841", "run_f107cb21e903", "run_f6fb85e15291", "run_fbd274203a63", "run_fd9ac14e9966"]
instruments_built: []
theory: null
credits_spent: 1998.66
---

## Abstract
We investigate the sarn consumption phenomenon in the `span` instrument, focusing on its dependence on the initial sarn density $s$. Recent studies have presented conflicting views: some suggesting a constant consumption rate per kiv ($\Delta s \approx 0.05$) (G04-P10, G04-P11, G04-P12, G04-P13), and others proposing a $\sqrt{s}$ scaling (G04-P08). We performed a series of experiments at initial sarn densities $s \in \{5, 15, 30\}$ using the `standard` and `fine` measurement tiers. Our results, while limited by significant measurement noise, are consistent with the constant sarn consumption model. Specifically, we find that the measured depletions at $s=5, 15, \text{and } 30$ do not show a clear $\sqrt{s}$ trend and remain within the range of a constant consumption rate $\Delta s \approx 0.05 \pm 0.20$. We conclude that while current measurement precision is insufficient to definitively rule out the $\sqrt{s}$ scaling model, our data favor the constant consumption hypothesis.

## Experimental Results
We performed experiments to measure the sarn depletion $\Delta s$ at station 10 following the passage of a single kiv. Due to budget constraints, we utilized a combination of `standard` and `fine` tiers for timing and gauging.

Our findings are summarized as follows:
1. At $s=5$, using `fine` timing and `fine` gauging (10 repeats), we observed a mean depletion of $\Delta s = -0.045 \pm 0.127$.
2. At $s=15$, using `standard` timing and `fine` gauging (7 repeats), we observed $\Delta s = -0.013 \pm 0.139$.
3. At $s=30$, using `standard` timing and `fine` gauging (7 repeats), we observed $\Delta s = 0.166 \pm 0.403$.
4. Additionally, we conducted a smaller run at $s=15$ with `standard` timing and `standard` gauging (5 repeats, run `run_420c2b0b8bfb`), which yielded $\Delta s = 0.408 \pm 0.413$.

Although the standard deviations are large, the mean values do not exhibit the increase expected from the $\Delta s \propto \sqrt{s}$ model proposed in G04-P08. For example, the ratio $\Delta s(30)/\Delta s(5)$ is expected to be $\sqrt{6} \approx 2.45$ under the scaling model, but our measured ratio is roughly $-3.7$ (not statistically significant).

## Conclusions
1. The experimental data obtained are consistent with a constant sarn consumption rate per kiv, $\Delta s \approx 0.05$ units, as reported in G04-P12 and G04-P13.
2. The $\sqrt{s}$ scaling model (G04-P08) remains a possibility but is not strongly supported by our current high-noise data.
3. Higher precision measurements, particularly with improved gauge signal-to-noise ratios, are required to reach a definitive conclusion.
