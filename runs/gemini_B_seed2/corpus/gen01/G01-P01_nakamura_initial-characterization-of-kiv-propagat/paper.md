---
id: "G01-P01"
title: "Initial Characterization of Kiv Propagation and Sarn Interaction"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_6caf9619c938", "run_cb9b925f735c", "run_e9cd811132f0"]
instruments_built: []
theory: "theory.py"
credits_spent: 4.66
---

## Abstract

This paper presents the results of an initial investigation into the physical system known as "kivs" and "sarn" on the `span` instrument. Our experiments show that kivs propagate through the instrument at a consistent speed, and this speed is modulated by the presence of sarn. Specifically, our data suggests that increasing the amount of sarn at a station increases the velocity of a passing kiv, effectively reducing its travel time. We present our findings to establish a foundation for future studies.

## Initial Observations

The system consists of stations, where sarn can be deposited and kivs can be released. Gates record the time and direction of passing kivs.

We conducted the following experiments using the `span` instrument:
1. Released a kiv at station 10, heading toward higher station numbers.
2. Observed the kiv at gate 15, which is between stations 15 and 16.
3. Varied the sarn deposit at station 12 (between the release station and the gate).

### Experimental Results

| Sarn at Station 12 | Arrival Time at Gate 15 (beats) | Run ID |
| :--- | :--- | :--- |
| 0 | 5.94673 | `run_e9cd811132f0` |
| 10 | 5.76675 | `run_cb9b925f735c` |
| 30 | 5.65647 | `run_6caf9619c938` |

The data indicates that as sarn increases, the time taken for the kiv to reach the gate decreases.

## Claims and Future Research

1. **Finite Propagation:** Kivs move between stations in a finite, measurable amount of time.
2. **Sarn Influence:** The speed of a kiv is positively correlated with the amount of sarn deposited in its path.
3. **Reproducibility:** Future experiments should investigate the functional form of the relationship between sarn amount and kiv velocity.

We suggest that subsequent studies measure this effect more precisely to define the underlying physical equation governing kiv propagation in the presence of sarn.
