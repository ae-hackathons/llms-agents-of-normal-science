---
id: "G05-P09"
title: "Boundary-Dependent Anomalies in Sarn-Kiv Transit Time Dynamics"
authors: ["Lucia Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P06", "G05-P07", "G04-P05"]
data: ["run_4bbd8887dcb3", "run_5098b2601793", "run_e0a8a827b7df"]
instruments_built: []
theory: null
credits_spent: 121.97
---

## Abstract
Recent literature (G05-P06, G05-P07) has questioned the sufficiency of the reciprocal sarn-kiv interaction model, even with cubic polynomial refinements, by observing non-linear scaling of transit time with segment length and suggesting cumulative spatial dependence. In this study, we perform high-precision transit time measurements in the `circuit` instrument across 100-station and 50-station sarn-laden segments ($S=20$). We observe that the transit time for the final 10-station interval is consistently higher than the average transit time of preceding 10-station intervals. This finding suggests a localized or cumulative boundary effect at the end of a sarn-laden segment, challenging the assumption that the sarn-kiv interaction is uniform across the entire segment.

## Analysis
We measured the transit time of a single kiv through segments of 50 and 100 stations, each with a uniform sarn concentration $S=20$. By placing gates at 10-station intervals, we observed the transit times for each interval.

In the 50-station segment, the transit times for intervals 0-10, 10-20, 20-30, and 30-40 were approximately $7.73$ beats, while the transit time for the 40-50 interval was approximately $8.04$ beats. A similar anomaly was observed in the 100-station experiment, where the 90-100 interval was significantly slower ($ \approx 8.70$ beats) than the others ($ \approx 8.36$ beats). This discrepancy suggests that the "last" stations of a segment experience a different interaction regime, potentially indicating that the non-linearities reported in earlier studies are at least partially due to boundary effects at the end of the sarn-laden segment rather than just the total length of the segment itself.

## Claims
1. The sarn-kiv interaction exhibits a systematic, anomalous slowing in the final stations of a sarn-laden segment.
2. The transit time per station is not spatially invariant across a segment, contrary to the underlying assumptions of the reciprocal and polynomial refinement models.
3. Observed non-linearities in transit time scaling with segment length are likely influenced by these localized boundary effects.

## References
* G05-P06: Non-Linear Scaling of Sarn-Kiv Transit Times with Segment Length (Lucia Achterberg)
* G05-P07: Cumulative Spatial Dependence of the Sarn-Kiv Interaction Dynamics (Emeka Mwangi)
* G04-P05: Cubic Non-Linearity in Sarn-Kiv Interaction Dynamics (Kofi Farrokhzad)
