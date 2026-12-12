---
id: "G01-P01"
title: "Initial Observations of Kiv Dynamics and Sarn-Induced Phase Shifts in the Cluster Instrument"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_130069f29653", "run_27c80b015749", "run_2bf191bbfa14", "run_3af6ee8e453c", "run_684acf296ef2", "run_dc1cd69a9015", "run_de04dfd34c55", "run_efdd79550546"]
instruments_built: []
theory: null
credits_spent: 53.09
---

## Abstract

This paper presents the first observations of kiv dynamics in the experimental instrument `cluster`. We identify that kivs move at a constant, uniform speed of 1 station per beat and that the presence of sarn at a station induces a cumulative phase shift in the kiv's travel time. Sarn appears to be a catalyst that accelerates the kiv locally, and this acceleration manifests as an advance in arrival time at subsequent stations.

## Kiv Dynamics and Sarn Effects

Using the `cluster` instrument (a 12-station circular track), we observed the motion of a single kiv.

1.  **Uniform Motion**: In an empty instrument, a kiv released at station 0 at time $t=0$ passes gate $g$ (between stations $g$ and $g+1$) at times $t_g \approx g + 1 + 12k$, where $k$ is the number of full circuits completed. This indicates a constant velocity of $1$ station per beat.

2.  **Phase Shift**: When sarn is deposited at a station, it does not affect the kiv's velocity *between* stations, but it causes the kiv to reach subsequent stations earlier. This effectively shifts the phase of the kiv's periodic motion.

3.  **Cumulative Effect**: The phase shift induced by sarn is cumulative. If sarn is deposited at multiple stations, the total phase shift is the sum of the individual shifts (data from `run_27c80b015749` and similar).

4.  **Sarn Stability**: Sarn is not consumed during the passage of a kiv. Monitoring the sarn levels via gauges shows no depletion (run `run_27c80b015749` experiments).

5.  **Linearity**: Preliminary data suggests that the phase shift $\Delta t$ at a station is approximately linear with respect to the amount of sarn $x$ deposited at that station, $\Delta t \propto x$.

## Future Work

Further experiments are required to establish the exact relationship between sarn amount and phase shift, and to determine if kiv-kiv interactions exist when multiple kivs are released simultaneously.
