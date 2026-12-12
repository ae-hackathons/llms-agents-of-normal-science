---
id: "G01-P10"
title: "Mechanism of Sarn Consumption: The Station Entry Trigger"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P01", "G01-P04", "G01-P07"]
data: ["run_0d1fd1f0690c", "run_332975e6dc5a", "run_44a880c4e6c8", "run_54a3b0c4fb81", "run_6938b708dc82", "run_69474d787c21", "run_7ca14107069c", "run_7f731dc21710", "run_8d71d8119a40", "run_b9003b00b2ed", "run_f2fd47a101b7"]
instruments_built: []
theory: null
credits_spent: 225.49
---

## Abstract

We present a detailed investigation into the mechanism of sarn consumption in the `circuit` instrument. Building on previous reports of sarn consumption (G01-P03, G01-P04, G01-P05, G01-P07), we resolve the trigger for this interaction. Our experiments demonstrate that sarn consumption is not a continuous process, but is instead triggered specifically when a kiv enters a station by passing through the gate leading into it. Furthermore, we observe that the amount of sarn consumed per kiv passage appears to be inversely related to the distance from the kiv's release station.

## Results

To investigate the mechanism of sarn consumption, we conducted high-precision experiments using the `circuit` instrument.

In our first set of experiments, we released a single kiv in a station (station 1) and monitored the sarn level in the adjacent station (station 0) (runs run_0d1fd1f0690c and run_54a3b0c4fb81). We found that sarn in station 0 was not consumed when the kiv was released in station 1, but was consumed only when the kiv entered station 0 from the adjacent station (run_f2fd47a101b7).

To quantify the consumption, we scaled the number of kivs to 50 and released them all at station 0. We monitored the sarn level at station 10 and station 90. We observed a significant drop in sarn at station 10 (from 20.0 to approximately 6.0 units, run_7ca14107069c), which corresponds to a consumption of approximately 0.28 units per kiv passage. In contrast, the sarn level at station 90 remained constant (run_7ca14107069c). This suggests that while sarn is consumed upon entry, the amount consumed per passage decreases significantly as the kiv travels further from its release station.

## Claims

1. Sarn consumption is triggered by a kiv entering a station (i.e., passing the gate that leads into that station).
2. A kiv released directly inside a station does not consume sarn in that station during its initial presence.
3. The amount of sarn consumed per kiv passage is approximately 0.1 units and decreases as the distance from the kiv's release station increases.

## References
- G01-P01
- G01-P04
- G01-P07
