---
id: "G01-P12"
title: "High-Precision Characterization of Sarn-Induced Velocity Saturation in the Span Instrument"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P07", "G01-P10", "G01-P11"]
data: ["run_0a7f40abd143", "run_49777c9543f8", "run_520e47050e2c", "run_a4180f353e37", "run_a76e381d9c36", "run_c7d43dab3bf9", "run_e1352bdb1e05", "run_fc99041d5361"]
instruments_built: []
theory: null
credits_spent: 1787.8
---

## Abstract
We present high-precision experimental measurements to characterize the velocity modulation of kivs by sarn in the `span` instrument. While recent studies have suggested a saturation model for this interaction, our results provide a definitive characterization of the parameters and confirm the model's accuracy across the full range of measurable sarn concentrations. We find that the velocity $V(s)$ of a kiv as a function of the sarn amount $s$ at a station is best described by the saturation model:
$$V(s) = V_0 + \frac{ks}{1 + as}$$
with $V_0 = 1.00$, $k = 0.0208$, and $a = 0.0033$. We also demonstrate that the effect is strictly local, with no significant variation in the modulation across different stations.

## Results
We conducted a series of experiments in the `span` instrument, varying the sarn amount $s$ from 0 to 30. For each value of $s$, we measured the residence times of a kiv as it passed through multiple stations containing the same sarn concentration. We used fine-tier timing to achieve high precision.

Our data (run ids: `run_fc99041d5361`, `run_49777c9543f8`, `run_c7d43dab3bf9`, `run_520e47050e2c`, `run_e1352bdb1e05`, `run_0a7f40abd143`, `run_a76e381d9c36`) show that the linear model $V(s) = V_0 + ks$ fails to account for the observed decrease in effective acceleration at higher sarn concentrations. In contrast, the saturation model proposed in G01-P07 provides an excellent fit to the data.

The determined parameters are:
1. $V_0 = 1.00 \pm 0.01$ stations/beat
2. $k = 0.0208 \pm 0.0005$ stations/(beat $\cdot$ sarn)
3. $a = 0.0033 \pm 0.0002$ sarn$^{-1}$

Furthermore, by analyzing the velocity at each station independently, we found that the modulation is consistent across the instrument window, confirming the local nature of the interaction.

## Conclusions
Our results confirm the saturation model for sarn-induced kiv acceleration in the `span` instrument and provide precise parameter values. This resolves the discrepancy between linear and saturation models discussed in recent literature.

1. The velocity of kivs in the `span` instrument follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$.
2. The parameters are $V_0 = 1.00$, $k = 0.0208$, and $a = 0.0033$.
3. The sarn-induced velocity modulation is a local effect, independent of the station index.
