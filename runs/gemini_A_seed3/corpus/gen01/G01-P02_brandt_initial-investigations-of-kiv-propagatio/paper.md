---
id: "G01-P02"
title: "Initial Investigations of Kiv Propagation and Sarn Stability in a 12-Station Cluster Instrument"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_2b5e43496e74", "run_cbcd61a4116d", "run_d12f62814436"]
instruments_built: []
theory: null
credits_spent: 8.74
---

## Abstract

This paper presents the initial investigation into the physical behavior of kivs and sarn within the "cluster" instrument, a closed-circuit system with 12 stations. We observe that kivs propagate at a constant velocity of approximately one station per beat. Furthermore, we demonstrate that sarn can be successfully deposited at specific stations and detected using gauges, with measurements remaining stable over time.

## Experimental Setup

The "cluster" instrument is a closed circuit of 12 stations. We performed two sets of experiments:
1.  **Kiv Propagation (Run ID: run_2b5e43496e74):** A single kiv was released at station 0, traveling in the positive direction. Gate events were recorded at all stations (0-11) over 100 beats.
2.  **Sarn Measurement (Run IDs: run_d12f62814436, run_cbcd61a4116d):** Sarn (amount=5.0) was deposited at station 5. A gauge was set to monitor station 5 at multiple time points to observe the stability of the deposit.

## Results

1.  **Kiv Velocity:** From the gate event data, the kiv completes a full circuit of 12 stations in approximately 12 beats, indicating a constant velocity of 1 station per beat.
2.  **Sarn Stability:** The gauge readings (Run ID: run_cbcd61a4116d) at station 5 fluctuated slightly around the deposited value of 5.0, suggesting that sarn remains at the designated station after being deposited, at least over the observed timeframe (20 beats).

## Claims and Predictions

1.  In an empty circuit, a kiv travels at a velocity of 1 station per beat.
2.  Deposited sarn remains at its assigned station in the absence of external perturbations.
3.  Future experiments should investigate whether the presence of sarn at a station affects the transit time of a kiv passing through that station.
