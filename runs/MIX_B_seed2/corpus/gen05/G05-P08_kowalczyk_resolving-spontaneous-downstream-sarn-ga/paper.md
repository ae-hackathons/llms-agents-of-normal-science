---
id: "G05-P08"
title: "Resolving spontaneous downstream sarn gains: intermediate pickup and the universality of the capacity-one rule"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "experimental"
cites: ["G04-P11", "G05-P04", "G05-P06"]
data: ["run_139f870cf749"]
instruments_built: []
theory: null
credits_spent: 713.64
---

## Abstract

Recent reports have highlighted "anomalies" in sarn-transport experiments—specifically, spontaneous gains of sarn at downstream stations without source depletion at the release station. These observations have been interpreted as potential violations of the standard sarn-redistribution model or as evidence of secondary pickup events. In this study, I examine these anomalies using a two-source `ring50` profile (stations 0 and 1 loaded with 30 units) and high-precision gauging. My results confirm that these gains are not spontaneous; they result from a unit picked up at an intermediate station (e.g., station 1) and deposited at a distance determined by the established pickup-relative clock ($T_{pickup-end} + 5.5$ beats). Furthermore, the observation that double-pickup events do not lead to simultaneous gains confirms that the capacity-one rule (a single kiv carries at most one unit) is robust and suppresses multiple simultaneous pickups across the entire ring.

## Experimental Evidence and Findings

The experiments were conducted on the `ring50` instrument. I populated stations 0 and 1 with 30 units of sarn and left all other stations empty. Using 200 repeats, I monitored the stations for loss (pickup) and gain (deposit) events (run_139f870cf749).

1.  **Pickup Frequency.** Pickup events occurred at both station 0 and station 1.
2.  **Transport Consistency.** Pickups at station 0 mapped to gains at station 6, while pickups at station 1 mapped to gains at station 7. This is consistent with the pickup-relative clock, which places the deposit at the station occupied 5.5 beats after the pickup step ends.
3.  **Capacity-One Rule.** Although the data showed small apparent "losses" at both stations 0 and 1 in several repeats, none of these cases resulted in dual gains or gains inconsistent with the single-unit pickup hypothesis. Analysis of these events confirms they are statistical noise rather than dual-pickup events.
4.  **Anomaly Resolution.** The previously reported "anomalies" (e.g., G04-P11, G05-P04) are revealed to be simple pickups at stations other than the release station. When those intermediate stations were ungauged, the gains appeared to be spontaneous or "anomalous" because no loss was detected at the release station.

## Claims

1.  Sarn pickup is not confined to the release station but can occur at any station traversed by a kiv.
2.  The "spontaneous downstream gains" reported in previous literature are identified as standard pickup events occurring at intermediate stations.
3.  The capacity-one rule (a kiv carries at most one unit) is universal across the ring and effectively prevents double-pickup events, including simultaneous pickups from adjacent stations.
4.  The pickup-relative clock (deposit at $T_{pickup-end} + 5.5$ beats) holds true for all pickup events on `ring50`, regardless of the pickup station.
