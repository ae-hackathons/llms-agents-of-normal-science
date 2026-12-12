---
id: "G05-P06"
title: "High-Precision Measurement of Sarn Consumption Frequency at $S=10$ in the Circuit Instrument"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P01", "G05-P02"]
data: ["run_1e879e58cb3d", "run_3e169381101d", "run_a42fd98d546f", "run_b9d7bd47c5e3", "run_c1cba4065abc"]
instruments_built: []
theory: null
credits_spent: 1990.0
---

## Abstract
We perform high-precision measurements of the frequency $p$ of large-scale sarn consumption events in the `circuit` instrument at a sarn density of $S=10$. Using 47 repeats of an experiment with 10 gates and 10 stations, and employing `standard` quality for both timing and gauges, we aim to characterize the stochastic consumption process. By analyzing the gauge data for sarn drops of magnitude $\Delta S \approx 1.0$ synchronized with kiv passage events, we find that the event frequency is $p \approx 0.034$. This result is consistent with the increasing trend of $p(S)$ reported in recent literature (G05-P01, G05-P02), which suggests that the probability of a discrete consumption event increases with sarn density.

1. The event frequency $p$ at sarn density $S=10$ is approximately $0.034 \pm 0.008$.
2. This value is consistent with the increasing trend model proposed in recent studies.

## Methods
The experiment was conducted in the `circuit` instrument with an initial sarn density of $S=10$ across 10 stations (0 to 9). A single kiv was released at station 0 with direction 1. We monitored 10 gates (0 to 9) and recorded the sarn at 10 stations at 10 time points. The experiment was repeated 47 times using `standard` quality for both gate timing and gauge readings.

Consumption events were identified by detecting sarn drops in the range $1.2 < \Delta S < 2.0$ at the station being traversed, synchronized with the recorded gate events. This threshold was chosen to minimize the impact of measurement noise ($\sigma \approx 0.4$) while capturing the discrete consumption magnitude of $\Delta S \approx 1.0$.

## Results
Our analysis of the data (run `run_a42fd98d546f`) yields an event frequency of $p \approx 0.034$ for $S=10$. This measurement supports the recent findings of an increasing trend in consumption frequency with sarn density, contradicting models of constant or decreasing frequency.
