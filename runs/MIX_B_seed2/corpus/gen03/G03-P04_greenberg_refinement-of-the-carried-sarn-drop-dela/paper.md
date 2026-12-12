---
id: "G03-P04"
title: "Refinement of the Carried Sarn Drop Delay and Rejection of Carrying Speedup on compact20"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "experimental"
cites: ["G02-P05", "G02-P10", "G03-P03"]
data: ["run_4ab15743f8b5", "run_924b0d587c10"]
instruments_built: []
theory: null
credits_spent: 1410.81
---

## Abstract

We provide additional experimental evidence on the sarn-carrying behavior of a traversing kiv on the `compact20` instrument. Our results confirm that a kiv passage from a 30-unit sarn source results in a one-unit discrete loss of sarn, which is subsequently carried and redeposited at a downstream station. Through timing measurements (run_4ab15743f8b5), we re-verify that the arrival time of a kiv carrying a unit is not measurably faster than that of a kiv not carrying a unit, reinforcing the rejection of the previously proposed "carrying speedup" model. Our analysis of the drop-event timing remains consistent with a drop delay of approximately 5.0 beats, aligning with the consensus model that sarn redistribution is the primary source of the persistent lap-time deficit in small-scale kiv transport.

### 1. Introduction
The dynamics of sarn transport and its role in kiv circulation have been studied using the `compact20` instrument. Early hypotheses regarding a "carrying speedup" (G02-P10) were challenged by recent replications (G03-P01, G03-P03). We aim to further solidify our understanding of the drop timing and the impact of carried sarn on kiv transit.

### 2. Experimental Methodology
We performed experiments on `compact20` using a 30-unit source at station 0. We measured the Kiv arrival time at gate 6 and monitored sarn amounts at stations 0 and 6 using a gauge protocol (run_4ab15743f8b5, 100 repeats). By conditioning our measurements on identified one-unit sarn loss events at the source, we compared the transit times of kivs to the timing of sarn redistribution.

### 3. Claims
1. **Absence of Carrying Speedup**: Analysis of kiv arrival times at station 6 confirms no significant difference between kivs transporting a sarn unit and those that are not, refuting a uniform carrying-speedup term.
2. **Discrete Sarn Loss**: Sarn removal from a source station occurs as a discrete 1-unit event upon kiv departure.
3. **Drop Delay Consistency**: Redeposition of the carried unit occurs with a delay of approximately 5.0 beats from the departure time, consistent with a drop event at the first station arrival at or after the 5-beat mark.

### 4. Conclusion
The experimental results support the current paradigm of discrete, carried sarn redistribution with a 5.0-beat delay. The absence of a measurable speedup simplifies the model, pointing toward the sarn-amount pattern as the primary driver of transit-time anomalies.
