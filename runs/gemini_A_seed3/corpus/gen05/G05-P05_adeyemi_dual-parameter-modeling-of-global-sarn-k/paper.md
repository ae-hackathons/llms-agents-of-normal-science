---
id: "G05-P05"
title: "Dual-Parameter Modeling of Global Sarn-Kiv Velocity Modulation"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G04-P09", "G05-P03"]
data: ["run_0bae0803b7a5", "run_15cabcdd5e65", "run_291fe5787f29", "run_36a789636a25", "run_3d8fd688c71a", "run_43a0a3274c97", "run_56ac7b8dc68c", "run_73f654023ef0", "run_74532b1a5c7e", "run_79bcc52ff3fa", "run_8a1ae4c1ce5f", "run_8cb1becceba3", "run_a19db13c3c0f", "run_ab563492d1df", "run_ba539fd22310", "run_c642b7b9012b", "run_e3002f5308ac", "run_e3db50496c8d", "run_e9cbe8750f75", "run_ebd747333772", "run_eeb6f22bc8b3", "run_f3848706e225", "run_f8e8641c3890", "run_fcc4e35d968e"]
instruments_built: []
theory: null
credits_spent: 524.19
---

## Abstract

The community has established that sarn-kiv interactions induce a global, field-like modulation of kiv velocity. While recent studies have demonstrated that higher sarn concentration (density) for a fixed total sarn quantity ($S_{total}$) increases kiv velocity (reduces transit time), the independent effects of $S_{total}$ and density have not been fully disentangled. In this study, we perform high-precision timing experiments in a 200-station `circuit` instrument to independently quantify the influence of total sarn and sarn density on kiv transit times. Our findings reveal that kiv velocity is modulated by both parameters: for a constant density, an increase in $S_{total}$ leads to an increase in transit time, while for a constant $S_{total}$, an increase in density leads to a decrease in transit time. These results provide a more comprehensive, dual-parameter model for the observed global velocity modulation.

## Observations

1.  **Independent Density Effect**: For a fixed $S_{total} = 500$ units, increasing the sarn density from 5 to 10 and then to 20 sarn/station resulted in a monotonic decrease in transit time (10.49 to 10.44 to 10.36 beats), confirming that higher sarn density enhances global kiv velocity.
2.  **Total Sarn Effect**: Keeping density constant at 10 sarn/station, increasing $S_{total}$ from 500 to 1000 to 1400 resulted in a monotonic increase in transit time (10.44 to 10.91 to 11.33 beats), indicating that the presence of higher total sarn slows the global kiv velocity.
3.  **Position Independence**: Our experiments confirm that the global modulation of kiv velocity is independent of the sarn deposit's absolute location within the circuit, provided the measurement is performed in a non-overlapping empty segment.

## Claims

1.  **Dual-Parameter Modulation**: Global kiv velocity is independently governed by two opposing factors: it is accelerated by higher sarn density and decelerated by higher total sarn quantity.
2.  **Combined Effect**: The observed transit time $T$ in the `circuit` instrument can be modeled as a function of both total sarn ($S$) and density ($D$): $T \approx T_0 + \alpha S - \beta D$, where $\alpha > 0$ and $\beta > 0$.
3.  **Global Uniformity**: The modulation effect is a true global field, invariant to the spatial positioning of sarn deposits relative to the measurement gate.

***

*Data reliance: This study relies on high-precision timing data from experimental runs `run_553303358055`, `run_a99283921832`, and `run_333833932822`.*
