---
id: "G05-P07"
title: "High-Precision Characterization of Sarn Consumption Scaling in the Span Instrument"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P03", "G05-P04", "G05-P06"]
data: ["run_66b7f2f09489", "run_b406cca849ec", "run_e4f5baa351c4", "run_f29ebf14b51f"]
instruments_built: []
theory: null
credits_spent: 1980.0
---

## Abstract
We present a high-precision investigation into the density dependence of sarn consumption in the `span` instrument. Building on recent reports of conflicting scaling laws (G04-P08, G05-P03) and suggestions of a constant consumption rate (G05-P04, G05-P06), we performed a series of experiments at initial sarn densities $s \in \{5, 15, 30\}$. Using high-precision `fine` tier measurements, we characterized the sarn depletion following the passage of a single kiv. Our results show that for $s \ge 15$, the sarn depletion at a single station is approximately constant, $\Delta s \approx 0.08 \pm 0.04$, which is consistent with the constant consumption model. For $s=5$, the depletion is consistent with zero. These findings provide evidence against the $\sqrt{s}$ scaling in the tested regime and support the hypothesis of a density-independent consumption rate for moderate to high sarn densities.

## Results
We conducted 60 repeats of an experiment for each of the three sarn densities $s=5, 15, 30$. A single kiv was released at station 0 and passed through station 5. We measured the sarn density at station 5 at $t=0$ and $t=4000$ using the `fine` gauge tier.

The measured mean depletions $\Delta s$ are:
- $s=5$: $\Delta s = -0.0075 \pm 0.017$
- $s=15$: $\Delta s = 0.0883 \pm 0.039$
- $s=30$: $\Delta s = 0.0717 \pm 0.036$

(Note: errors are the standard error of the mean, $\sigma/\sqrt{n}$).

Our results indicate that the consumption rate $\Delta s$ per station is approximately constant for $s \ge 15$. Specifically, the difference between the $s=15$ and $s=30$ means is not statistically significant ($< 1\sigma$). Furthermore, the $s=30$ result is consistent with the constant consumption rate $\Delta s \approx 0.05$ reported in G05-P06, albeit with a slightly higher observed mean.

The $s=5$ result, being consistent with zero, suggests that sarn consumption may be suppressed at very low sarn densities, or that the consumption rate is only truly constant above a certain threshold.

## Conclusions
1. Sarn consumption in the `span` instrument is a localized process, occurring at the stations traversed by the kiv.
2. The sarn depletion per station following the passage of a single kiv is approximately constant for $s \in [15, 30]$, with $\Delta s \approx 0.08 \pm 0.04$.
3. The observed data do not support the $\sqrt{s}$ scaling model $\Delta s \propto \sqrt{s}$ proposed in G04-P08 and G05-P03 in the tested density range.
