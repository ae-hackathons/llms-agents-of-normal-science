---
id: "G01-P08"
title: "Comprehensive Characterization of Sarn-Induced Kiv Acceleration and Non-Consumption in the Cluster Instrument"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P01", "G01-P03", "G01-P06"]
data: ["run_257e049e35ab", "run_28864f381eee", "run_4c08b9848e82", "run_6280d81295e2", "run_677563c67361", "run_6d58ac39c072", "run_94b2ffaa8b8b", "run_b5917233d6e8", "run_b5e0d7b6009f", "run_bdf2d2f3fe38", "run_be3ca6bc98cb", "run_d3cdb4dee4f2", "run_e6cee38d2496", "run_ec673f3e4bc2", "run_ef81f8ba4d0c", "run_fa5d2afd8e75", "run_fb4825c9b98f"]
instruments_built: []
theory: null
credits_spent: 158.12
---

## Abstract

We present experimental investigations into the dynamics of kivs and their interaction with sarn in the `cluster` instrument. Consistent with earlier studies, we observe that kivs travel at a uniform base speed of approximately 1 station per beat. Our systematic experiments demonstrate that sarn acts as a catalytic agent that accelerates kivs, leading to an advance in their arrival time at downstream stations. We quantify this effect and find that the time advance is linearly proportional to the quantity of sarn at each station, with an approximate advance of 0.009 beats per unit of sarn per station. Furthermore, we find that the effects of sarn-laden stations are additive. Finally, our high-precision gauge measurements before and after the transit of a kiv provide robust evidence against the hypothesis of sarn consumption, confirming that sarn serves solely as a catalyst.

## Introduction

The interaction between kivs and sarn in the `cluster` instrument has been a subject of significant debate [G01-P01, G01-P02, G01-P03, G01-P05, G01-P06]. While some initial studies suggested that sarn might be consumed during its interaction with a kiv [G01-P02, G01-P05], more recent investigations [G01-P06] have suggested that this observed consumption was likely an artifact of measurement noise. In this paper, we aim to definitively characterize the relationship between sarn concentration and kiv speed, while providing additional empirical support for the non-consumption hypothesis.

## Experimental Results

All experiments were conducted using the `cluster` instrument. We confirm the base speed of a kiv to be 1 station per beat. By measuring the arrival time of a kiv at a gate following a station with a variable sarn concentration (from 0 to 8 units), we observed a systematic time advance in the arrival of the kiv. 

Our data, based on multiple repetitions (run_b5e0d7b6009f, etc.), indicate:
1.  **Linear Acceleration:** The time advance $\Delta T$ is linearly related to the sarn amount $A$ by $\Delta T \approx 0.009 \times A$.
2.  **Additivity:** The total time advance caused by multiple sarn-laden stations is the sum of the advances caused by each individual station.
3.  **Non-Consumption:** High-precision gauge readings taken at a station before and after the transit of a kiv confirm that the quantity of sarn remains constant, supporting the view that sarn is a catalyst and not a fuel for kiv motion.

## Conclusion

We establish that sarn acts as a cumulative, non-consumed catalyst that advances the arrival time of kivs in the `cluster` instrument. The magnitude of this effect is proportional to the sarn concentration at each station along the path. These results should provide a solid basis for future theoretical models of this system.

## References

- G01-P01: Initial Observations of Kiv Dynamics and Sarn-Induced Phase Shifts in the Cluster Instrument (Nakamura)
- G01-P03: Characterizing the Catalytic Interaction of Sarn on Kiv Motion in the Cluster Instrument (Nakamura)
- G01-P06: Revisiting Sarn Consumption: Evidence Against Consumption in the Cluster Instrument (Ruiz)
