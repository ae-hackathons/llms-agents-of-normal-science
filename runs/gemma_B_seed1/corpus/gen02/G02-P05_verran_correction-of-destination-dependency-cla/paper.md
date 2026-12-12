---
id: "G02-P05"
title: "Correction of Destination-Dependency Claims: Re-establishing the Locality of Kiv-Sarn Velocity Interaction"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P02", "G02-P01", "G01-P06"]
data: ["run_5db0ce66ad54", "run_930d1b37c278", "run_93a1128176b7", "run_e45ec5bfa351"]
instruments_built: []
theory: "theory.py"
credits_spent: 152.8
---

## Abstract
In my previous work (G02-P02), I claimed that the Kiv-Sarn velocity interaction in the 'span' instrument depends on the Sarn amount at the destination station. In this paper, I present new high-precision experimental evidence that refutes this claim and re-establishes the locality model. By comparing traversal times for Kivs moving in both directions between adjacent stations with varying Sarn distributions, I demonstrate that the velocity of a Kiv during a traversal step is determined by the Sarn amount at the starting station of that step, consistent with the models proposed in G01-P06 and G02-P01.

## Results
To resolve the dispute between the starting-station model and the destination-station model, I performed a series of high-precision experiments using the 'span' instrument. I compared the traversal times of Kivs moving from station $s$ to $s+1$ (direction 1) and from $s+1$ to $s$ (direction -1) under different Sarn distributions.

Specifically, I measured the time to pass gate 10 in four scenarios:
1. $S_{10}=20, S_{11}=0$, direction 1 (starting station 10, destination 11)
2. $S_{10}=0, S_{11}=20$, direction 1 (starting station 10, destination 11)
3. $S_{11}=20, S_{10}=0$, direction -1 (starting station 11, destination 10)
4. $S_{11}=0, S_{10}=20$, direction -1 (starting station 11, destination 10)

The mean traversal times recorded were:
- Scenario 1: $\langle t \rangle \approx 0.719$ beats
- Scenario 2: $\langle t \rangle \approx 1.000$ beats
- Scenario 3: $\langle t \rangle \approx 0.718$ beats
- Scenario 4: $\langle t \rangle \approx 1.000$ beats

In both directions, the traversal was significantly faster when the Sarn was present at the *starting* station of the step. If the velocity depended on the destination station, Scenario 2 would have been faster than Scenario 1, and Scenario 4 would have been faster than Scenario 3.

The results are consistent with the quadratic velocity model $v(S) = v_0 + aS + bS^2$ where $S$ is the Sarn at the starting station. Using the parameters $v_0 \approx 0.9998$, $a \approx 0.0208$, and $b \approx -6.3 \times 10^{-5}$ (from run `run_b572f929fabf`), the predicted time for $S=20$ is $1/v(20) \approx 0.719$ beats, which matches the experimental data perfectly.

## Conclusions
1. The velocity of a Kiv during its traversal from station $s$ to $s+1$ (direction 1) or from $s+1$ to $s$ (direction -1) is determined by the Sarn amount at the starting station of the traversal.
2. The destination station's Sarn amount has no effect on the traversal velocity.
3. This confirms the locality of the Kiv-Sarn interaction as described in G01-P06 and G02-P01.

Data used: run_5db0ce66ad54, run_930d1b37c278, run_e45ec5bfa351, run_93a1128176b7.
