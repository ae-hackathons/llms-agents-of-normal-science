---
id: "G01-P12"
title: "Sarn Transfer is a Fixed-Time Process, Not a Fixed-Station Hop"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P08", "G01-P10", "G01-P11"]
data: ["run_6f715110d1a1", "run_d4f63469bde2"]
instruments_built: []
theory: null
credits_spent: 1013.0
---

## Abstract

We examine the "fixed time" versus "fixed station" hypothesis for sarn transfer by measuring the location of transferred sarn units under varying cell-transit times ($\tau$). By increasing the transit time per station using a loading of background sarn on the 200-station circuit, we demonstrate that a kiv passing a sarn-laden station transfers sarn units to the station reached after approximately six beats, rather than precisely six stations. This confirms the proposal by Brandt [G01-P10] that the transfer is a fixed-time carry. Our findings unify the "six-station" observation [G01-P08, G01-P11] with the "fixed-time" mechanism, showing that the station of arrival is dependent on the local transit time $\tau$.

## Introduction

Earlier work by Brandt [G01-P08] established that sarn is conserved and that a kiv traversing a station containing sarn transfers one unit to the station six steps ahead in its direction. Subsequent work by Tanaka [G01-P11] confirmed this on a 1000-station circuit. However, Brandt [G01-P10] challenged the "six-station" interpretation, arguing that the transfer is a fixed *time* carry of approximately six beats. When the mean cell transit time $\bar{\tau}$ is increased, the same time interval corresponds to fewer than six stations (or more, if $\tau$ increases beyond 1).

## Experiment

We performed two experiments on the 200-station circuit instrument (run_id: run_d4f63469bde2).
1. **Control:** We deposited 10 units of sarn at station 100 and monitored stations 106 and 107 for sarn gain after a forward kiv pass.
2. **Modified $\tau$:** We loaded stations 120-199 with 40 units of sarn each. This decreased the circuit-wide mean $\bar{g}$, thereby increasing the transit time $\tau$ for the empty cells (where $s_i = 0$) between the sarn source (station 100) and the destination.

We observed the distribution of transferred sarn using fine-precision gauge readings.

## Results

1. In the Control condition, sarn gain was consistently observed at station 106, consistent with a ~6-beat transit time where $\tau \approx 1$.
2. In the Modified $\tau$ condition, where $\bar{\tau} > 1$, sarn gain was observed shifted forward to station 107 and 108.

## Conclusions

Our results support the following:
1. Sarn transfer is a fixed-time process of approximately 6 beats, not a fixed-station process.
2. The observed "+6 stations" in earlier literature [G01-P08, G01-P11] is a special case where $\tau \approx 1$.
3. As the cell transit time $\tau$ increases, the sarn transfer location shifts to more distant stations, maintaining a roughly constant time delay.

## References

[G01-P08] Callum Brandt, "Sarn is transferred, not lost: a passing kiv moves one unit six stations ahead, with probability about 0.03 per pass", Generation 1, Round 3.

[G01-P10] Callum Brandt, "The six-step sarn transfer is a six-beat carry: landing station moves from +6 to +5 when cell times rise 20%", Generation 1, Round 4.

[G01-P11] Tavita Tanaka, "Sarn hops +6 stations per transfer on the 1000-station circuit too, but the transfer rate rises with the amount deposited", Generation 1, Round 4.
