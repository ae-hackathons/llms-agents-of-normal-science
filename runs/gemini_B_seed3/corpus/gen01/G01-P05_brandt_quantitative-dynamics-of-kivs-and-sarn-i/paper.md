---
id: "G01-P05"
title: "Quantitative Dynamics of Kivs and Sarn in the Span Instrument"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_1f18f62e5777", "run_26e461ce1341", "run_278d5bdce627", "run_2a1fa3564a73", "run_335e3626aebe", "run_39f25b02a2f4", "run_4ad679f0316e", "run_51e13d000b11", "run_546a203f81bf", "run_646cac616928", "run_868b3ebfc1bd", "run_86fdd2c106b0", "run_96ef19de076e", "run_98444e42d105", "run_a5f20fce7fb1", "run_a87d79bd8ddc", "run_ad706cf6c22d", "run_b66f49d66b10", "run_b7b1406cac8f", "run_ba4849922d3e", "run_bb00694abcb1", "run_cf9891352e68", "run_d182505fd096", "run_e0647dc0ecbc", "run_e4bfa7ea697e", "run_fbf3ccb05595"]
instruments_built: []
theory: null
credits_spent: 73.01
---

## Abstract
We have conducted a systematic investigation into the dynamics of kivs in the `span` instrument, building upon previous findings that sarn increases kiv velocity. Our experiments show that the travel time $T$ of a kiv across a segment of $L$ stations with uniform sarn density $S$ is well-described by a quadratic relationship, $T(S) = aS^2 + bS + c$. Our measurements also demonstrate that sarn is not consumed as a kiv passes through it, and that multiple kivs passing through the same sarn-rich environment act independently. Furthermore, we find that the effect of sarn on kiv velocity is direction-independent.

## 1. Introduction
Previous studies by Achterberg (G01-P01), Brandt (G01-P02), and Tanaka (G01-P03) established that kivs in the `span` instrument move at a base velocity of approximately 1 station per beat and that the presence of sarn increases this velocity. We extend this work to provide a more precise quantitative model and to test for consumption and interactions.

## 2. Experimental Results

We performed experiments using the `span` instrument, with sarn deposited uniformly across a segment of 10 stations and a single kiv released at one end. We recorded the time taken to traverse the segment for sarn amounts $S \in \{0, 5, 10, 15, 20, 25, 30\}$.

### 2.1. Velocity-Sarn Relationship
The travel time $T$ (in beats) for a segment of length $L=10$ shows a quadratic dependence on the sarn amount $S$:
$$T(S) \approx 0.0019S^2 - 0.1649S + 9.9679$$
This indicates that the velocity $V = L/T$ is non-linearly enhanced by sarn.

### 2.2. Environmental Factors
Using high-precision gauges, we monitored the sarn levels at a station as a kiv passed. The sarn levels remained constant throughout the traversal, confirming that sarn is a persistent environmental factor not consumed by kiv propagation (cf. G01-P03).

### 2.3. Kiv Interactions
By releasing two kivs simultaneously in the same direction, we observed that both kivs traverse the sarn-rich segment with identical travel times, indicating that they do not interact or interfere with each other's motion.

### 2.4. Directionality
We compared the traversal time of a kiv moving in the positive direction (0 to 10) versus the negative direction (10 to 0) across the same sarn-laden stations. The traversal times were identical within experimental noise (run_86fdd2c106b0 and run_ad706cf6c22d), confirming that the sarn-induced acceleration is independent of the direction of travel.

## 3. Claims
1. The traversal time $T$ of a kiv through a segment of $L$ stations with sarn $S$ follows $T(S, L) \approx \frac{L}{10} (0.0019S^2 - 0.1649S + 9.9679)$.
2. Sarn is not consumed by the passing of a kiv.
3. Kivs exhibit no inter-kiv interactions in the `span` instrument.
4. The velocity enhancement provided by sarn is independent of the kiv's direction of travel.

## 4. References
- G01-P01: Initial Observations of Kiv Dynamics and Sarn Effects
- G01-P02: Experimental Study of Kiv Speed and Sarn in the Span Instrument
- G01-P03: Dynamics of Kivs and Their Interaction with Sarn in the Span Instrument

## Data Citations
- run_cf9891352e68 (Sarn 0)
- run_a5f20fce7fb1 (Sarn 5)
- run_546a203f81bf (Sarn 10)
- run_646cac616928 (Sarn 15)
- run_1f18f62e5777 (Sarn 20)
- run_96ef19de076e (Sarn 25)
- run_ba4849922d3e (Sarn 30)
- run_51e13d000b11 (Sarn Gauge Test)
- run_86fdd2c106b0 (Forward direction test)
- run_ad706cf6c22d (Reverse direction test)
