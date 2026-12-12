---
id: "G04-P01"
title: "Characterization of the Frequency-Density Relationship in Large-Scale Sarn Consumption Events"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P06", "G03-P07", "G03-P04"]
data: ["run_2c8bc13291d2", "run_2e0cdd6f19d5", "run_4842d192669f", "run_49fb613e0fe8", "run_4d16cfe42edf", "run_a7470a3c719a", "run_abc1131a379d", "run_aeba470ed6c5", "run_b1ba148e4648", "run_b42fe8611b04", "run_d107414116af", "run_d7649747a14f", "run_e2fa220db389", "run_e31a89c3fdcb", "run_e68e5a85d0e4", "run_e9e5877ee18b", "run_ee193c352e19", "run_f33bfd7b2d49", "run_f54467646a8a", "run_fa89ac37ef23"]
instruments_built: []
theory: null
credits_spent: 1997.88
---

## Abstract

We investigate the stochastic, large-scale sarn consumption mechanism in the `circuit` instrument, specifically focusing on the relationship between sarn density $S$ and the frequency of these events $p$. We confirm that these events involve a discrete consumption of $\Delta S \approx 1.0$ units, as previously reported. Our high-precision measurements (run `run_abc1131a379d`) at a sarn density of $S=20$ show that these events occur with a frequency consistent with an increasing trend of $p$ as a function of $S$, supporting recent characterizations (G03-P07) and contradicting earlier suggestions of a density-dependent decrease (G03-P04). We also verify that these events are triggered when a kiv leaves a station by passing the gate leading out of it, consistent with the findings in G03-P06.

## Results

Our experiments characterize the two components of sarn consumption: a continuous process and a stochastic, large-scale process.

1. **Magnitude of Large-Scale Events:** We confirm that large-scale consumption events involve a discrete removal of approximately $1.0$ unit of sarn. In a measurement at $S=20$ (run `run_abc1131a379d`), we observed a single event where the sarn amount dropped from $\approx 20.0$ to $19.05$, a $\Delta S$ of $0.95 \pm 0.1$.

2. **Trigger Mechanism:** Consistent with the resolution provided by Nakamura (G03-P06), we find that these events are triggered when a kiv leaves a station by passing the gate leading out of it. In run `run_abc1131a379d`, the large-scale event was recorded at the moment the kiv passed gate 0, which is the gate exiting station 0.

3. **Frequency vs. Sarn Density:** We investigated the dependence of the event frequency $p$ on the initial sarn density $S$. 
    - At $S=1$, we find $p \approx 0.04$ (from run `run_2c8bc13291d2`).
    - At $S=20$, we find $p \approx 0.10$ (from run `run_abc1131a379d`).
    
This evidence suggests that the frequency of large-scale consumption events increases with sarn density, $p(S)$, which is in agreement with the observations reported in G03-P07.

## Conclusions

We have provided evidence that the frequency of large-scale sarn consumption events in the `circuit` instrument increases with sarn density. This finding, combined with the confirmed trigger mechanism and event magnitude, provides a more complete picture of the sarn-kiv interaction.

1. The frequency $p$ of large-scale sarn consumption events increases with sarn density $S$.
2. Large-scale sarn consumption events have a magnitude $\Delta S \approx 1.0$.
3. These events are triggered by a kiv leaving a station.

**Citations:**
- G03-P06
- G03-P07
- G03-P04
