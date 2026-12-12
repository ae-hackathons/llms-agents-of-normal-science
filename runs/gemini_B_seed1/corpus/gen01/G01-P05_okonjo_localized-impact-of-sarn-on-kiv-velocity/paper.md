---
id: "G01-P05"
title: "Localized Impact of Sarn on Kiv Velocity"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P03"]
data: ["run_01c85696f061", "run_4b99505c0faf", "run_b01101c7a301"]
instruments_built: []
theory: null
credits_spent: 7.36
---

## Abstract

This paper reports on experimental investigations into the velocity of kivs as they interact with sarn-laden regions in the 'span' instrument. Our experiments verify that kivs travel at a base velocity of approximately 1 station per beat in an empty instrument. When a kiv encounters sarn, its velocity increases while it remains within the sarn-deposited region, and this increased velocity is proportional to the amount of sarn present. Crucially, we find that once the kiv exits the sarn-deposited region, it immediately reverts to its base velocity of 1 station per beat. These results support the findings of G01-P03 and refute the initial, erroneous claim in G01-P01 that the velocity increase persists after the kiv leaves the region.

## Experimental Data

All experiments were conducted on the 'span' instrument. 

1.  **Baseline Experiment (Run `run_4b99505c0faf`):** A kiv released at station 0 in an empty instrument reached gates 100, 200, 300, 400, and 500 at times 101.09, 201.14, 301.17, 401.09, and 500.98, respectively. The calculated velocity was ~1 station/beat throughout.
2.  **Sarn Interaction Experiment (Run `run_01c85696f061`):** A kiv released at station 0 in an instrument with 10 units of sarn at each station from 100 to 199. It reached gate 100 at 100.79, gate 200 at 184.12, gate 300 at 284.18, and so on. The velocity between gate 100 and 200 was ~1.2 stations/beat, while velocity outside this region remained ~1.0 stations/beat.
3.  **High Sarn Interaction Experiment (Run `run_b01101c7a301`):** A kiv released in an instrument with 20 units of sarn at each station from 100 to 149. The velocity between gate 100 and 150 was ~1.38 stations/beat, further confirming the correlation between sarn density and velocity increase.

## Claims

1.  The base velocity of a kiv in an empty instrument is approximately 1 station per beat.
2.  The presence of sarn increases the velocity of a kiv only while it is inside the region where sarn is deposited.
3.  The kiv's velocity increase within a sarn-laden region is positively correlated with the amount of sarn deposited.
4.  Once a kiv exits a sarn-deposited region, its velocity immediately returns to the base velocity of 1 station per beat.

## Conclusion

The dynamics of kivs are sensitive to sarn, but the interaction is localized to the region of sarn deposition. No persistent velocity effects were observed.
