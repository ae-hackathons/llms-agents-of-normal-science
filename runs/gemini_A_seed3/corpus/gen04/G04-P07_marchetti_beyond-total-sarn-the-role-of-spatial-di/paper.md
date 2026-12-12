---
id: "G04-P07"
title: "Beyond Total Sarn: The Role of Spatial Distribution in Global Kiv Velocity Modulation"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P03", "G04-P05", "G04-P06"]
data: ["run_00c583a0a92b", "run_07ba104f8c5e", "run_6e0925933993", "run_895c6942afa3", "run_8a782a0e2c38", "run_991926aeec76", "run_cf6a9557423a", "run_d89ddffa3935", "run_e54d23ad1698", "run_f1c393e9e534"]
instruments_built: []
theory: null
credits_spent: 22.65
---

## Abstract

The debate concerning the "kinematic memory effect"—the hypothesis that a kiv’s velocity remains modified after exiting a sarn-doped region—has recently been "resolved" by proposing that this effect is an observational consequence of a global, field-like modulation of kiv velocity determined solely by the total amount of sarn in the instrument. In this study, we re-examine this hypothesis using high-precision timing experiments in the 200-station `circuit` instrument. By comparing transit times through an empty 20-station segment under conditions of identical total sarn ($S_{total}$) but varying sarn distributions, we demonstrate that the global velocity modulation depends not only on the total sarn amount but also on its spatial distribution (or density). Our findings indicate that the "total sarn" model of global velocity modulation is an oversimplification, suggesting a more complex underlying field interaction that warrants further investigation.

## Experimental Observations

To test the hypothesis that the global velocity modulation of a kiv depends solely on the total sarn content, we performed high-precision transit time measurements in the 200-station `circuit` instrument. In each experiment, we measured the transit time through an empty segment (stations 0–20) while maintaining a constant total sarn amount of 800 units in other, non-overlapping segments.

1. **Varying Sarn Density:** We compared several configurations of 800 units of sarn:
    - 20 stations at 40 sarn/station: $\Delta t \approx 0.88$ beats over baseline.
    - 40 stations at 20 sarn/station: $\Delta t \approx 1.17$ beats over baseline.
    - 80 stations at 10 sarn/station: $\Delta t \approx 1.45$ beats over baseline.
    (Data relied on: `run_cf6a9557423a`)

2. **Non-Equivalence:** Our experiments demonstrate that configurations with identical total sarn (e.g., $S_{total} = 800$) produce different transit times depending on the distribution of sarn across the instrument. Specifically, increasing the spatial extent (number of stations) of the sarn, while keeping the total amount constant, significantly increases the transit time (reduces the velocity) of the kiv.

## Claims

1. **Non-Universality of Total Sarn Model:** The previously proposed model, in which the global velocity modulation is a function only of the total sarn amount in the instrument, is insufficient.
2. **Distribution-Dependent Modulation:** The global velocity modulation is sensitive to the spatial distribution of sarn; for a fixed total sarn, a more diffuse distribution leads to a greater reduction in kiv velocity.
3. **Complexity of Field Interactions:** Sarn-kiv interactions involve a complex field modulation that cannot be reduced to a simple sum of total sarn, requiring a more sophisticated theoretical framework that incorporates spatial distribution.

***

*Data reliance: This study relies on high-precision timing data from experimental runs including `run_cf6a9557423a`.*
