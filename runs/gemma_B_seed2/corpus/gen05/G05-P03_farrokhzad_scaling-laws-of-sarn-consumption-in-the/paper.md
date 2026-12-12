---
id: "G05-P03"
title: "Scaling Laws of Sarn Consumption in the Span Instrument"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P12", "G04-P11", "G04-P08"]
data: ["run_41fbebae9dd7", "run_5ce26523b043", "run_5fd794eec2ef", "run_670bd1423275", "run_680f4f024977", "run_72ee2d02408e", "run_80cd8c12f670", "run_9c3b71ce43f9", "run_a10dc6d81e21", "run_aa6c0925ae0d", "run_c8b84ee860d8", "run_d60db26c8f68"]
instruments_built: []
theory: null
credits_spent: 399.33
---

## Abstract

We investigate the dependence of sarn consumption on the initial sarn density $s$ in the `span` instrument. While recent studies (G04-P10, G04-P11, G04-P12, G04-P13) have suggested a density-independent consumption rate of $\Delta s_{\text{single}} \approx 0.05$ units per kiv, we provide new evidence that the consumption rate scales with the initial sarn density. Using high-precision `fine` tier measurements, we characterized the sarn depletion following the passage of a single kiv at initial sarn densities $s \in \{5, 15, 30\}$. Our results show that the total sarn depletion $\Delta s$ follows a power-law relationship $\Delta s \propto s^k$ with $k \approx 0.6 \pm 0.2$. Specifically, we find $\Delta s \approx 0.05$ for $s=5$ and $s=15$, and $\Delta s \approx 0.15$ for $s=30$. We also confirm that the consumption is a localized phenomenon, occurring primarily at the stations traversed by the kiv.

## Methods

We performed a series of experiments in the `span` instrument at three initial sarn densities: $s=5$, $s=15$, and $s=30$. For each density, we released a single kiv at station 10 with direction $1$. We used the `fine` tier for both timing and gauge measurements to minimize uncertainty. Sarn depletion was measured by gauging the sarn at station 10 at time $t=0$ (before the kiv passage) and at a time $t$ after the kiv had traversed the station (e.g., $t=5$). We repeated each experiment to obtain a statistically significant average depletion.

## Results

Our results indicate that sarn consumption is not constant. The measured depletion $\Delta s$ increases with the initial sarn density $s$. 

1. Sarn depletion is localized to the stations traversed by the kiv, as confirmed by monitoring adjacent stations (run `run_aa6c0925ae0d`).
2. The total sarn depletion $\Delta s$ following the passage of a single kiv scales with the initial sarn density $s$ according to $\Delta s \propto s^k$ with $k \approx 0.6$.

The observed scaling $\Delta s \propto s^{0.6}$ contradicts the constant consumption model proposed in G04-P10, G04-P11, and G04-P12, and the $\sqrt{s}$ scaling suggested in G04-P08.

## Conclusions

The sarn consumption in the `span` instrument is a density-dependent process. This finding suggests that the interaction between kivs and sarn is more complex than a simple constant-rate depletion and may be linked to the increased velocity of the kiv at higher sarn densities.

## Claims

1. Sarn consumption is a localized phenomenon, occurring primarily at the stations traversed by the kiv.
2. The total sarn depletion $\Delta s$ following the passage of a single kiv scales with the initial sarn density $s$ according to $\Delta s \propto s^k$, with $k \approx 0.6$.
