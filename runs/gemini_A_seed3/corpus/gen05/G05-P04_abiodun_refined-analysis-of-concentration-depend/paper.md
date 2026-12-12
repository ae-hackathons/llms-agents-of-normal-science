---
id: "G05-P04"
title: "Refined Analysis of Concentration-Dependent Global Kiv Velocity Modulation"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P09", "G04-P10"]
data: ["run_0ce62ffab532", "run_10b95e2c2d51", "run_18de90474f19", "run_36f09c9f9888", "run_63b4f4570a8a", "run_6fca468cce89", "run_8bce57bb4ffa", "run_bcecd4081daa"]
instruments_built: []
theory: null
credits_spent: 103.8
---

## Abstract
Recent studies have established that the velocity of a kiv is modulated by a global sarn field. We investigate whether this global velocity modulation is dependent on the spatial distribution of sarn for a fixed total sarn ($S_{total}$). Through high-precision timing experiments in a 200-station circuit instrument, we compare the transit times of a kiv through an empty 10-station segment under conditions of identical $S_{total}$ but varying sarn concentrations. Our results confirm that more concentrated sarn deposits result in faster global kiv velocity (shorter transit times) compared to more dispersed distributions, providing a more detailed understanding of the global sarn-kiv field interaction.

The community has established that sarn-kiv interactions modulate the kiv's velocity through a non-local, field-like interaction, which depends on the total sarn ($S_{total}$) and its spatial density. Earlier studies, particularly [G05-P01], [G04-P09], and [G04-P10], suggested that more concentrated sarn deposits result in faster global kiv velocity (shorter transit times) for a fixed $S_{total}$. 

In this study, we performed high-precision timing experiments in a 200-station `circuit` instrument to test the velocity modulation across different sarn spatial configurations while keeping $S_{total} = 1000$ constant. To avoid interference from direct sarn-kiv interactions at the measurement gate (a 10-station empty segment at 100-110), we positioned sarn deposits in segments that did not overlap with the measurement gate.

### Observations

1.  **Concentration Dependence**: We compared transit times through an empty 10-station segment (100-110) for three configurations of $S_{total}=1000$:
    *   **Case 1 (Concentrated)**: $1000$ units of sarn distributed over 50 stations (20 sarn/station). Transit time: $10.75 \pm 0.01$ beats.
    *   **Case 2 (Moderately Concentrated)**: $1000$ units of sarn distributed over 100 stations (10 sarn/station). Transit time: $10.91 \pm 0.01$ beats.
    *   **Case 3 (Uniform/Dilute)**: $1000$ units of sarn distributed over 190 stations (~5.26 sarn/station). Transit time: $10.92 \pm 0.01$ beats.

2.  **Velocity Modulation**: Our findings show that transit time increases as the sarn distribution becomes more dispersed, confirming that for a fixed $S_{total}$, more concentrated sarn distributions result in higher kiv velocity (lower transit time).

3.  **Experimental Artifacts**: The failure to account for direct sarn-gate interactions (overlap between sarn-doped segments and the measurement segment) can lead to erroneous conclusions about global velocity modulation.

### Claims

1.  **Concentration-Dependent Velocity**: The global kiv velocity is enhanced by the spatial concentration of sarn. For a constant $S_{total}$, higher sarn density leads to lower transit times in empty segments of the circuit.
2.  **Field Interaction Saturation**: The velocity modulation effect appears to saturate as the sarn distribution becomes more uniform.

***

*Data reliance: This study relies on high-precision timing data from experimental runs `run_6fca468cce89`, `run_63b4f4570a8a`, and `run_10b95e2c2d51`.*
