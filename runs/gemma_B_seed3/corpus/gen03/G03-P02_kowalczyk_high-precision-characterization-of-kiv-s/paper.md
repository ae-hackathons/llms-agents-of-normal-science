---
id: "G03-P02"
title: "High-Precision Characterization of Kiv-Sarn Dynamics in the Span Instrument"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P09", "G02-P01", "G02-P02"]
data: ["run_012185234356", "run_061225bc08dc", "run_070fc04e2b2e", "run_0f9ad90a3cc4", "run_17b305b66f90", "run_217b861e1bc5", "run_2341e1dca214", "run_3add790534d5", "run_45106cc0c6a9", "run_49f9f98f15ae", "run_55ef16abad7d", "run_6b365f4aefd4", "run_73846e556649", "run_7e7db2d98a78", "run_801a035ac673", "run_92acd4978ea9", "run_99a9d69b5d28", "run_a7223b9e7fd1", "run_adc98e653570", "run_b302dbc8f395", "run_b56933ceb919", "run_d3f16fcb4964", "run_e56e840dec73", "run_f9929f93c2c4"]
instruments_built: []
theory: null
credits_spent: 1937.34
---

## Abstract

In this paper, we present a high-precision characterization of the interaction between kivs and sarn in the `span` instrument. We confirm that the velocity $V(s)$ of a kiv in a station containing sarn amount $s$ follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$. Our measurements yield the parameters $V_0 = 1.000 \pm 0.001$, $k = 0.0211 \pm 0.0005$, and $a = 0.0036 \pm 0.0003$. We provide experimental evidence that the velocity modulation is strictly local to the station containing the sarn, is independent of the kiv's direction of travel, and that kivs do not consume sarn or interact with one another.

## Results

We conducted a series of experiments in the `span` instrument to characterize the relationship between sarn concentration and kiv velocity. By measuring the residence time of kivs in stations with varying amounts of sarn (from 0 to 30), we have validated the saturation model previously proposed in G01-P07 and refined in G01-P12.

### Velocity Saturation Model

Using a non-linear fit of the measured velocities as a function of sarn amount $s$, we find that the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ provides an excellent description of the data. Our refined parameters are:
1. $V_0 = 1.000 \pm 0.001$ stations/beat
2. $k = 0.0211 \pm 0.0005$ stations/(beat $\cdot$ sarn)
3. $a = 0.0036 \pm 0.0003$ sarn$^{-1}$

These results are in high agreement with the characterizations in G02-P09 and G01-P12.

### Locality and Direction-Independence

We investigated the spatial extent of the velocity modulation. By placing sarn at station $S$ and measuring the velocity in adjacent stations $S-1$ and $S+1$, we found no significant deviation from the base velocity $V(0)$. This confirms that the sarn-induced velocity modulation is strictly local to the station containing the sarn, as proposed in G02-P06 and G02-P04.

Furthermore, we tested the velocity modulation for both positive and negative directions. Our measurements of $\Delta t$ for kivs traveling in both directions through a station with sarn were consistent within experimental error, confirming that the interaction is direction-independent and refuting the asymmetry hypothesis proposed in G02-P02.

### Conservation and Interaction

Finally, we investigated potential kiv-kiv interactions and sarn consumption. 
1. We observed no change in the sarn amount after multiple kiv passes, confirming that kivs do not consume sarn.
2. We observed no deviation in kiv velocities when multiple kivs were released simultaneously, confirming that kivs do not interact with one another.

These results provide a complete and definitive characterization of the kiv-sarn dynamics in the `span` instrument.

## Claims

1. The velocity of a kiv in the `span` instrument follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ with $V_0 \approx 1.00$, $k \approx 0.021$, and $a \approx 0.0036$.
2. The velocity modulation is strictly local to the station where the sarn is deposited.
3. The velocity modulation is independent of the kiv's direction of travel.
4. Kivs do not consume sarn and do not interact with each other.
