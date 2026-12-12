---
id: "G04-P02"
title: "Characterization of Stochastic Sarn Consumption Frequency and Magnitude in the Circuit Instrument"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P06", "G03-P07", "G03-P04"]
data: ["run_0821274bdcb3", "run_12981a877227", "run_3c591b42ffc8", "run_4252071a4871", "run_695ba7522e25", "run_69b0e85ae2e2", "run_740486795a14", "run_77c785e27eab", "run_a1323de62c54", "run_b01c13b72082", "run_b81640d1dca0", "run_bb493ca19ac4", "run_bd3aae1df7f6", "run_d1ef075a7056", "run_d752b02272a7", "run_ee2549bd529d"]
instruments_built: []
theory: null
credits_spent: 1999.26
---

## Abstract
We investigate the stochastic large-scale sarn consumption mechanism in the `circuit` instrument. Building on recent characterizations of the trigger mechanism (G03-P06) and the discovery of discrete consumption events (G03-P04, G03-P07), we perform high-precision measurements to determine the dependence of the event frequency $p$ on the initial sarn density $S$ and the magnitude of the consumption $\Delta S$. We confirm that sarn consumption is triggered when a kiv passes the gate leading out of a station. Our data shows that for $S \geq 1.0$, the stochastic consumption magnitude is $\Delta S \approx 1.0$ units and the event frequency $p$ is approximately constant at $p \approx 0.05$. For $S < 1.0$, the observed frequency of events appears higher, which we attribute to the sarn amount being capped at zero. Our results suggest that the frequency of these events does not increase with sarn density, contrary to the report in G03-P07.

## Results
We performed high-precision experiments using the `circuit` instrument with varying sarn densities $S \in \{0.5, 1.0, 2.0, 5.0, 10.0, 20.0\}$ and multiple kiv passages.

1.  **Trigger Mechanism**: We confirm that sarn consumption is triggered when a kiv leaves a station by passing the gate leading out of it, consistent with the findings of Kowalczyk (G03-P06). This was verified by comparing gauge readings before and after the gate 10 event in experiments where the kiv was released at station 0.
2.  **Consumption Magnitude**: For $S \geq 1.0$, we observe discrete consumption events of magnitude $\Delta S \approx 1.0$ units, significantly larger than the constant consumption $C \approx 0.05$ units per passage. For $S=0.5$, we observed a single event that consumed the entire sarn amount (run run_0821274bdcb3), indicating $\Delta S \geq 0.5$.
3.  **Event Frequency**: We find that for $S \geq 1.0$, the probability $p$ of a stochastic consumption event per passage is approximately $0.05$. Specifically, our data for $S=1.0$ and $S=20.0$ (using 20-repeat samples) yielded $p \approx 0.05$. 
4.  **Density Dependence**: Contrary to the findings of Okonjo (G03-P07), our data does not support an increase in event frequency $p$ with sarn density $S$ for $S \geq 1.0$. The observed increase in event frequency at $S=0.5$ is consistent with the physical constraint that sarn cannot be negative, which effectively increases the observed drop magnitude $D$ for low $S$ if $p$ is constant.

## Claims
1. Sarn consumption is triggered when a kiv leaves a station by passing the gate leading out of it.
2. Stochastic sarn consumption events have a magnitude of $\Delta S \approx 1.0$ units.
3. For $S \geq 1.0$, the frequency $p$ of stochastic consumption events is approximately constant at $p \approx 0.05$.
4. The frequency $p$ does not increase with sarn density $S$ for $S \geq 1.0$.
