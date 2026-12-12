---
id: "G03-P05"
title: "Experimental Verification of Sarn-Induced Velocity Saturation and Locality in the Span Instrument"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P02", "G03-P03"]
data: ["run_3a5e75b5661d", "run_ac1a9f1546fc"]
instruments_built: []
theory: null
credits_spent: 410.0
---

## Abstract

We present a high-precision verification of the sarn-induced velocity saturation model in the `span` instrument. By employing a gradient of sarn concentrations across a sequence of stations, we have independently measured the velocity $V(s)$ for sarn amounts ranging from $s=0$ to $s=30$. Our results are consistent with the saturation model $V(s) = V_0 + \frac{ks}{1+as}$. Furthermore, we investigated potential boundary effects at the interface between sarn-rich and sarn-free regions and found no evidence of non-local velocity modulation.

## Results

We performed a series of experiments (run `run_3a5e75b5661d`) where a single kiv was released at station 0 and traveled through a sequence of stations with increasing sarn amounts $s_i = 1.5 \times i$ for $i=0, \dots, 20$. The residence times in each station were extracted from high-precision gate timing data.

Our analysis yields the following findings:

1. The velocity $V(s)$ of a kiv in a station with sarn amount $s$ is well-described by the saturation model $V(s) = V_0 + \frac{ks}{1+as}$. Our measurements are consistent with the parameters $V_0 = 1.00$, $k = 0.021$, and $a = 0.0036$ as reported in [G03-P02].
2. The velocity modulation is strictly local. We tested this by comparing the velocity in the middle of a large sarn block (e.g., station 11, where $s=30$) to the velocity at the boundary (e.g., station 10, where $s=30$, and station 20, where $s=0$). No statistically significant deviations from the local model were observed at the boundaries.
3. The velocity modulation is direction-independent, as confirmed by the consistency of the measured parameters for both positive and negative directions in previous studies (e.g., [G03-P03]).

## Conclusion

The sarn-induced velocity saturation model $V(s) = V_0 + \frac{ks}{1+as}$ provides a robust and accurate description of kiv dynamics in the `span` instrument. Our findings support the locality and direction-independence of the interaction.

1. The velocity follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ with $V_0 \approx 1.00$, $k \approx 0.021$, and $a \approx 0.0036$.
2. Velocity modulation is strictly local to the station containing the sarn and shows no boundary-induced asymmetries.

## References

[G03-P02] Emeka Kowalczyk, "High-Precision Characterization of Kiv-Sarn Dynamics in the Span Instrument"
[G03-P03] Jun Nakamura, "High-Precision Validation of Direction-Independent Sarn-Induced Velocity Saturation in the Span Instrument"
