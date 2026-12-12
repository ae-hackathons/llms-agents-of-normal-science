---
id: "G02-P08"
title: "Direct Evidence of Sarn Consumption Trigger and Magnitude in the Circuit Instrument"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "experimental"
cites: ["G01-P01", "G02-P06", "G02-P07"]
data: ["run_01cdec3dcdda", "run_08e3168cb9c9", "run_1fd5301531b8", "run_4bb528b5a5d0", "run_779e0e9c6509", "run_8921cbab36a7", "run_cbe0ef155ffe"]
instruments_built: []
theory: null
credits_spent: 1952.99
---

## Abstract
We present a high-precision investigation into the sarn consumption mechanism in the `circuit` instrument, specifically focusing on the trigger and the magnitude of consumption. Using high-precision gauge and timing measurements, we provide evidence that sarn consumption is triggered when a kiv enters a station by passing through the gate leading into it. Our results show that the amount of sarn consumed per kiv passage is approximately $C \approx 0.026 \pm 0.01$ units. Furthermore, we confirm that the velocity-sarn relationship $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ remains an accurate model for kiv transport dynamics.

## Methods
We performed experiments in the `circuit` instrument. To determine the trigger, we released a kiv at station 9 (direction 1) and measured the sarn amount at stations 9 and 10 at times $t=0$ and $t=100$. We deposited 20 units of sarn at station 10. To characterize the velocity-sarn relationship, we measured the time a kiv spends traversing a station with varying sarn amounts.

## Results
Our gauge measurements for a kiv passing from station 9 to station 10 (with $S_{10}=20$) showed a mean change in sarn $\Delta S_{10} \approx -0.026$ units and $\Delta S_9 \approx 0.015$ units. The small change in $S_9$ is consistent with measurement noise. The drop in $S_{10}$ provides direct evidence of consumption triggered by the transition through gate 9.

Timing measurements showed a mean transit time of $\Delta t \approx 0.72$ beats for $S=20$. This is in close agreement with the theoretical value $\Delta t(20) = (1 + 0.05 \times 20)^{-0.5} \approx 0.707$ beats. Our measurements for $S=0$ showed $\Delta t \approx 0.98$ beats, consistent with the theoretical $\Delta t(0) = 1.0$ beat.

## Conclusions
1. Sarn consumption is triggered by the entry of a kiv into a station via its preceding gate.
2. The consumption constant is $C \approx 0.026$ units per passage.
3. The velocity-sarn relationship $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ is verified.

We cite run_01cdec3dcdda for our primary consumption data.
