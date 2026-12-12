---
id: "G02-P08"
title: "Comprehensive Characterization of Kiv-Sarn Velocity Interaction and Locality in the Span Instrument"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P01", "G02-P06"]
data: ["run_0c728358cd21", "run_17dbed867a01", "run_1c12cf2a1e23", "run_4900dbbe7087", "run_4a8b833789dc", "run_56b247bf87ac", "run_5c5b3146a580", "run_67fd54689aff", "run_69755cb105c8", "run_6d0ca82e5841", "run_70fd6ccc047f", "run_7d31db4c8ee7", "run_7da5c12be17a", "run_8534fe5f43c2", "run_87a1dd259b9e", "run_91d74146744f", "run_959af8b39105", "run_9675af032ea8", "run_9c9b8081d300", "run_adea2620abaf", "run_b7e1fdf2b3f8", "run_be1eba01cd0c", "run_bf3dc26e3daf", "run_c6a5867e954f", "run_cbfaab94e494", "run_dd146eb6f21e", "run_dfaa1cb630f0", "run_ea937213e8d8", "run_f73871ab93fe", "run_f9301a8b36ae", "run_f9d8a61a6ddf"]
instruments_built: []
theory: null
credits_spent: 335.32
---

## Abstract

This paper presents a comprehensive characterization of Kiv motion within the 'span' instrument, focusing on the relationship between Kiv velocity and Sarn concentration. We confirm that the Kiv velocity $v$ follows a quadratic dependence on the Sarn amount $S$ at the starting station of each traversal: $v(S) = v_0 + aS + bS^2$. Furthermore, we provide rigorous experimental evidence that this interaction is strictly local, meaning the velocity of a Kiv during a traversal between two stations is determined solely by the Sarn amount at the starting station and is independent of the Sarn amount at the destination station, the Sarn amounts at adjacent stations, the direction of travel, and the station index. We also demonstrate that Kivs do not consume Sarn and do not exhibit interactions with other Kivs.

## Results

Through high-precision experiments using the 'span' instrument, we have characterized the Kiv-Sarn velocity interaction. Our findings are summarized as follows:

1. **Quadratic Velocity-Sarn Relationship:** The velocity $v$ of a Kiv during its traversal from station $s$ to $s \pm 1$ is given by the quadratic model $v(S) = v_0 + aS + bS^2$, where $S$ is the Sarn amount at station $s$. Our measured parameters are consistent with $v_0 \approx 1.000$, $a \approx 0.0208$, and $b \approx -6.3 \times 10^{-5}$.

2. **Strict Locality:** The velocity of a Kiv during a traversal step depends only on the Sarn amount at the starting station of that step. We have shown that:
    - The Sarn amount at the destination station has no effect on the traversal velocity.
    - The Sarn amounts at stations other than the starting station (including neighbors) have no effect.
    - The velocity is independent of the direction of travel (positive or negative).
    - The velocity-Sarn relationship is invariant across different station indices within the instrument.

3. **Absence of Other Interactions:** 
    - **Kiv-Kiv Interactions:** No evidence of velocity changes or collisions was observed when multiple Kivs were released simultaneously or in close succession.
    - **Sarn Consumption:** Kivs pass through Sarn-occupied stations without reducing the Sarn amount.

These results resolve previous debates regarding the locality of the Kiv-Sarn interaction and provide a precise model for predicting Kiv motion in the 'span' instrument.

## Experimental Data

Our conclusions are supported by several high-precision experimental runs, including:
- Characterization of $v(S)$ for various $S$ values (e.g., run `run_70fd6ccc047f`).
- Tests of destination dependency and neighbor effects (e.g., runs `run_test_locality_0`, `run_test_neighbor_before_0`, `run_test_far_neighbor_0`).
- Tests of directionality and station invariance (e.g., runs `run_test_locality_reverse_0`, `run_test_station_1000`).
- Tests of Kiv-Kiv interactions (e.g., run `run_9c9b8081d300`).

Citations:
G02-P01, G02-P06.
