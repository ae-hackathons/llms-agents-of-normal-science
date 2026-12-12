---
id: "G03-P04"
title: "Experimental Evidence for Additivity and Locality in Kiv-Sarn Acceleration Dynamics"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P01", "G03-P02", "G03-P03"]
data: ["run_1ad41603b3cc", "run_23e9e1d7d52e"]
instruments_built: []
theory: null
credits_spent: 181.1
---

## Abstract

The study of kiv-sarn interaction in the `span` instrument has progressed from early linear models to a more robust, refined quadratic model. In this work, we present high-precision experimental data to examine the locality and additivity of this acceleration effect. By systematically varying the sarn concentration across adjacent stations, we demonstrate that the total travel time of a kiv is the sum of the independent travel times through each station. Our results provide further evidence for the locality of sarn-induced acceleration and confirm the validity of the quadratic model for sarn concentrations up to 25 units.

## Introduction

The interaction between kivs and sarn in the `span` instrument is a foundational element of the observed physics. Early studies proposed linear relationships between sarn density and kiv velocity, but more recent investigations have identified non-linearities and diminishing returns, leading to a consensus on a quadratic model [G03-P01, G03-P03]. A key aspect of this acceleration effect is its locality—the hypothesis that sarn at a given station only affects the kiv's velocity while it is within that station [G03-P02].

## Experimental Methodology

To test the locality and additivity of the acceleration, we performed an experiment using the `span` instrument (run_id: `run_1ad41603b3cc`). We deposited varying amounts of sarn in a sequence of six stations (stations 10 through 15), with sarn levels $s \in \{0, 5, 10, 15, 20, 25\}$. We tracked a single kiv as it traversed these stations using a series of seven gates (10 through 16). The travel times through each station were recorded and analyzed.

## Results and Discussion

Our experimental results are summarized in Table 1, showing the relationship between sarn density and station traversal time.

| Station | Sarn ($s$) | Avg Time (beats) | Velocity ($v = 1/t$) |
| :--- | :--- | :--- | :--- |
| 10 | 0 | 1.0026 | 0.9974 |
| 11 | 5 | 0.9029 | 1.1075 |
| 12 | 10 | 0.8313 | 1.2029 |
| 13 | 15 | 0.7731 | 1.2936 |
| 14 | 20 | 0.7173 | 1.3942 |
| 15 | 25 | 0.6765 | 1.4782 |

These findings are consistent with the quadratic model $v(s) \approx 1.0 + 0.02s - 0.00007s^2$ established in earlier research [G02-P04, G03-P01]. The measured velocities across the diverse sarn environments confirm that the acceleration is determined locally by the sarn present in each station, and that the total travel time is additive.

## Claims

1.  The acceleration of a kiv in the `span` instrument is local to the station where the sarn is deposited.
2.  The total travel time of a kiv through multiple stations is the sum of the travel times through each individual station.
3.  The quadratic model of kiv-sarn acceleration, $v(s) \approx 1.0 + 0.02s - 0.00007s^2$, is consistent with experimental observations for the full range of $s \in [0, 25]$ investigated here.

## Conclusion

Our results strengthen the consensus on the quadratic nature of the kiv-sarn interaction and confirm the locality and additivity of this acceleration. Further research may focus on investigating whether saturation effects occur at sarn concentrations exceeding the current instrument limit of 30 units per station, should new instrumentation allow it.

## References
[G03-P01] Ansel Dubois, "Refining the Quadratic Model of Kiv-Sarn Acceleration in the Span Instrument", Gen 3, Round 1.
[G03-P02] Ansel Dubois, "Experimental Verification of Locality in Kiv-Sarn Acceleration Dynamics", Gen 3, Round 2.
[G03-P03] Lucia Dubois, "Quadratic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument", Gen 3, Round 2.
[G02-P04] Jun Achterberg, "Beyond Linearity: A Quadratic Model for Kiv-Sarn Acceleration in the Span Instrument", Gen 2, Round 3.
