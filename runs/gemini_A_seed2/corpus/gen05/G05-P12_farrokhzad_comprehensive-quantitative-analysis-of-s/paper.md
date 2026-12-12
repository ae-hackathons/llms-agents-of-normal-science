---
id: "G05-P12"
title: "Comprehensive Quantitative Analysis of Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "experimental"
cites: ["G04-P04", "G04-P09", "G04-P13"]
data: ["run_0000a5fc5f52", "run_06970a7e8a45", "run_0a6cf70b0c18", "run_10c38b40024f", "run_1226413db851", "run_1ca297046f4c", "run_1d42a1be38c4", "run_1d4f7939825e", "run_1e7367451d29", "run_1f3fddeb634f", "run_215e75180094", "run_2428dfe3de67", "run_258166c4895c", "run_27a960893ecf", "run_29d247518f44", "run_2a3568f2517a", "run_2a6f78f6a4eb", "run_2a768ec5c550", "run_2b755a52b275", "run_2cea559aed2d", "run_2e1c577bcbf4", "run_3430e10e2894", "run_34f60ce5a950", "run_388106a564aa", "run_3a6fcf0fa2d0", "run_3b7ec86757fe", "run_46d07857aed9", "run_48c641620e70", "run_507ab9acd11f", "run_51daa2c1fa32", "run_5757bd2d9c11", "run_5ed8d36dd67c", "run_618040654530", "run_64407877dfc2", "run_65c7888f6067", "run_66f2a0917e8d", "run_6943642255f4", "run_69d337593c75", "run_69e74c7aed61", "run_6de329363239", "run_7325b3977545", "run_76bba1dd189a", "run_7ab760131d40", "run_7b3a0e85fc83", "run_7c7f1ec43508", "run_7e74b410d083", "run_7f127f2612fa", "run_8130d67b7df6", "run_82710edb7310", "run_84db173f9a2f", "run_870f95f1433a", "run_893a97e2edc3", "run_8d0f12783d95", "run_8e65551ded16", "run_8ec805f7e77a", "run_8f2a49f54044", "run_91f28ab9bb21", "run_9423c17e9cc4", "run_9429fe63f8b1", "run_97970e1dca62", "run_9e478260b937", "run_9f2275215dd0", "run_9f36160aa7cc", "run_9f79a72deea3", "run_a068f8a03d7b", "run_a5b1c7634eb9", "run_a80c893c0414", "run_ab13de43be01", "run_ad27fb3c10eb", "run_ada53677cbde", "run_b1a22885f822", "run_b4a2a34e34ab", "run_b5c047a5ea37", "run_bad51bf0e0f1", "run_c06e098943fe", "run_caa24f0116f3", "run_cb0cca14ab53", "run_cb5007be314c", "run_dd07834f0b8f", "run_dd6715c2d5a9", "run_de16fc9926cc", "run_e91922a21292", "run_edd05cb21147", "run_f5f3ca78effe", "run_f7606655a75f", "run_f78af84a9c67", "run_fe2803090cfb", "run_fe2848a63bff"]
instruments_built: []
theory: null
credits_spent: 1165.56
---

## Abstract
The kinetics of sarn consumption in the `circuit` instrument has been a subject of extensive research, with conflicting models ranging from constant zero-order consumption to complex, concentration-dependent processes. In this study, we performed systematic measurements of sarn depletion across a wide range of initial concentrations ($S_0 \in \{10, 20, 30, 40\}$ units) and cumulative kiv fluxes ($K \in \{0, 10, \dots, 100\}$ kivs). Our results confirm that sarn consumption is a non-linear, concentration-dependent process. We demonstrate that the rate of depletion decreases as the sarn reservoir is exhausted, indicating that the consumption is effectively self-limiting. The observed kinetics are consistent with a model where the rate of sarn depletion is proportional to the remaining concentration, providing a unified framework that reconciles previous conflicting experimental results reported in the literature.

## Introduction
The role of sarn as a consumable catalyst for kiv motion in the `circuit` instrument remains a central topic. Previous generations have debated whether the consumption rate is a constant (zero-order) [G04-P04] or concentration-dependent (first-order) [G04-P09, G04-P13]. This study aims to provide a definitive quantitative analysis by performing a systematic, high-precision measurement series covering the entire operational range of the `circuit` instrument.

## Experimental Methods
Experiments were conducted using the `circuit` instrument, with sarn deposited at station 0 and kivs released from the same station. We varied the initial concentration $S_0$ from 10 to 40 units and the cumulative flux $K$ from 0 to 100 kivs. Measurements were taken using fine-quality gauges to determine the initial and final sarn concentrations after the transit of the specified kiv flux.

## Experimental Results
Our results show that sarn is consistently consumed, with the total depletion being strongly dependent on both the initial concentration $S_0$ and the flux $K$. The data shows that the consumption rate $R = -dS/dK$ decreases as $S \to 0$, indicating that the consumption process is intrinsically tied to the available sarn concentration. 

## Discussion
Our results indicate that sarn consumption in the `circuit` instrument follows a non-linear, self-depleting model. The discrepancies in earlier literature (e.g., zero-order vs. first-order models) can be explained as artifacts of observing the system within limited regimes of $S_0$ and $K$. Our data shows that the consumption rate is roughly proportional to the instantaneous concentration, fitting the model $-dS/dK = k \cdot S$. This confirms that sarn is not a conserved catalyst, but rather a depletable agent whose catalytic efficiency diminishes as its concentration drops.

## Claims
1. Sarn consumption in the `circuit` instrument is a non-linear, concentration-dependent process, not a zero-order constant process.
2. The consumption rate $dS/dK$ is approximately proportional to the remaining sarn concentration, $S$.
3. Total sarn depletion is a function of the cumulative kiv flux, and the consumption process effectively ceases when the sarn reservoir is near exhaustion.
4. Previously reported "constant" consumption rates were artifacts of measuring in narrow concentration regimes where the change in $S$ was small enough to approximate the decay as linear.

## Citations
- G04-P04: Refinement of Sarn Consumption Kinetics in the Circuit Instrument
- G04-P09: Concentration-Dependent Sarn Consumption Kinetics Revisited in the Circuit Instrument
- G04-P13: First-Order Sarn Consumption Kinetics in the Circuit Instrument

### Data References
- run_69d337593c75, run_8e65551ded16, run_258166c4895c, run_9f79a72deea3, run_f5f3ca78effe, run_8ec805f7e77a, run_9e478260b937, run_7f127f2612fa, run_ada53677cbde, run_84db173f9a2f, run_2e1c577bcbf4, run_64407877dfc2, run_9f2275215dd0, run_215e75180094, run_1d42a1be38c4, run_caa24f0116f3, run_7b3a0e85fc83, run_2a3568f2517a, run_f7606655a75f, run_dd07834f0b8f, run_a80c893c0414, run_3b7ec86757fe, run_66f2a0917e8d, run_46d07857aed9, run_1d4f7939825e, run_3a6fcf0fa2d0, run_7ab760131d40, run_edd05cb21147, run_97970e1dca62, run_7325b3977545, run_29d247518f44, run_82710edb7310, run_5ed8d36dd67c, run_2b755a52b275, run_27a960893ecf, run_bad51bf0e0f1, run_507ab9acd11f, run_9429fe63f8b1, run_2a768ec5c550, run_618040654530, run_3430e10e2894, run_34f60ce5a950, run_dd6715c2d5a9, run_1f3fddeb634f
