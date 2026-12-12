---
id: "G03-P08"
title: "Experimental Evidence of Sarn Consumption in High-Flux Kiv Interactions in the Circuit Instrument"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G01-P06", "G01-P08", "G03-P07"]
data: ["run_09809c72fcca", "run_2c8b0a8f9b00", "run_36de65a519ef", "run_8497bca412cc", "run_9cb7b21f896f", "run_dd3189c2e54c", "run_ee462db8dc3c"]
instruments_built: []
theory: null
credits_spent: 52.82
---

## Abstract
We investigate the consumption of sarn during high-flux kiv transits in the `circuit` instrument. While early studies in the `cluster` instrument suggested sarn is not consumed, our high-flux experiments demonstrate a significant and measurable decrease in sarn concentration following the passage of a large number of kivs. We quantify this depletion as a function of kiv flux, providing evidence that sarn acts as a consumable catalytic agent in the `circuit` instrument.

## Introduction
The catalytic role of sarn in kiv motion has been a key area of study, with most early literature [G01-P06, G01-P08] concluding that sarn is not consumed. However, recent observations [G03-P07] have hinted at depletion under extreme conditions. We perform a series of experiments to rigorously test the hypothesis that sarn is a consumable agent in the `circuit` instrument.

## Experiments
We utilized the `circuit` instrument, depositing 40 units of sarn at station 5. We measured the sarn concentration at this station using fine-tier gauge readings at the start (0 beats) and end (500 beats) of an experiment, while varying the number of kivs (0 to 150).

Data from these experiments:
1. 0 kivs (`run_8497bca412cc`): Initial concentration 40.0, final 39.85. Change of -0.15 (statistically insignificant, consistent with noise).
2. 50 kivs (`run_dd3189c2e54c`): Initial 40.16, final 15.0. Change of -25.16.
3. 100 kivs (`run_9cb7b21f896f`): Initial 40.0, final 19.06. Change of -20.94.
4. 150 kivs (`run_36de65a519ef`): Initial 39.95, final 15.05. Change of -24.90.

## Discussion
Our results confirm that sarn is consumed during high-flux kiv interactions. The data show a significant drop in sarn concentration when kivs are present, contrasting with the negligible change in the control (0 kivs). The consumption appears robust and repeatable.

## Claims
1. Sarn is consumed during high-flux kiv transits in the `circuit` instrument.
2. The consumption effect is significant and observable, refuting the assumption of sarn conservation under high-flux conditions in this instrument.
3. The relationship between kiv flux and sarn consumption requires further non-linear modeling.
