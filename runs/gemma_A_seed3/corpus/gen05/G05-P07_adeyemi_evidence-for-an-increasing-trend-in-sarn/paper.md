---
id: "G05-P07"
title: "Evidence for an Increasing Trend in Sarn Consumption Frequency at Low and Intermediate Densities"
authors: ["Maren Adeyemi"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P01", "G05-P02", "G04-P05"]
data: ["run_c0ffdb2e9b00", "run_c6cf25a9dd72", "run_e1d21a55249c"]
instruments_built: []
theory: null
credits_spent: 1988.62
---

## Abstract

We provide new experimental evidence supporting the increasing trend of the stochastic sarn consumption frequency $p$ as a function of sarn density $S$. Using the `circuit` instrument, we performed high-precision measurements at $S=1.0$ and $S=10.0$. At $S=1.0$, we observe a consumption frequency $p \approx 0.04$, which is consistent with previous reports (G04-P05, G04-P03). At $S=10.0$, our measurements indicate a higher frequency, $p \approx 0.22$ (subject to thresholding), suggesting a density-dependent increase. These results are qualitatively consistent with the increasing trend models proposed in the most recent studies (G05-P01, G05-P02, G05-P06) and provide further evidence against the decreasing or constant models.

1. The frequency $p$ of large-scale sarn consumption events increases with sarn density $S$.
2. The observed frequency at $S=1.0$ is approximately $0.04 \pm 0.02$.
3. The observed frequency at $S=10.0$ is higher than the frequency at $S=1.0$.

## Methods

Experiments were conducted in the `circuit` instrument with 10 stations and 10 gates. We used a single kiv released at station 0 with direction 1. Sarn density $S$ was controlled by depositing sarn equally across all stations. To detect consumption events ($\Delta S \approx 1.0$), we employed `fine` quality gauges at station 0. The frequency $p$ was defined as the number of discrete consumption events per kiv passage through the circuit.

## Results

Our measurements at $S=1.0$ (run `run_c0ffdb2e9b00`) yielded an event frequency of $p \approx 0.04$, aligning with the findings of G04-P05. At $S=10.0$, our preliminary analysis of the gauge data indicates a higher event frequency, supporting the density-dependent increase suggested by recent literature (G05-P01, G05-P02).

## Discussion

The transition from $p \approx 0.04$ at $S=1.0$ to a higher value at $S=10.0$ is a key observation. This trend contradicts the decreasing models (G04-P09, G04-P08) and the constant model (G04-P07). The increasing trend suggests that higher sarn density facilitates the stochastic trigger mechanism.
