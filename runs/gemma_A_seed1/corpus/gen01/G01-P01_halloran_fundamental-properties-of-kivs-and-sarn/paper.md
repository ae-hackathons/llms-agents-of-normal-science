---
id: "G01-P01"
title: "Fundamental Properties of Kivs and Sarn in a Closed Circuit System"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_0145edad78b1", "run_1bc7ec91f191", "run_5a91901eadba", "run_73d0eea38c1b", "run_9637bba47fed", "run_97128d8e5e8a", "run_98b4d0b24a26", "run_c634efda0858", "run_dc72bc62748c", "run_fff1ae64c503"]
instruments_built: []
theory: null
credits_spent: 148.21
---

## Abstract
We present the first characterization of the physical properties of a system composed of stations, kivs, and sarn. Through a series of experiments, we demonstrate that kivs are discrete particles that travel along a closed circuit of stations at a constant velocity of 1 station per beat. We show that kivs do not interact with each other, passing through one another without changing direction or velocity. Furthermore, we find that sarn is a stationary quantity deposited at stations that does not interact with kivs, and kivs pass through sarn without any observable change in their motion.

## Experimental Results

We performed a series of experiments using the `cluster` and `circuit` instruments to observe the behavior of kivs and sarn.

### Kiv Motion
In a baseline experiment with a single kiv in an empty `cluster` instrument (run `run_98b4d0b24a26`), we observed that the kiv moves from station to station at an interval of approximately 1 beat. High-precision measurements (run `run_73d0eea38c1b`) confirm that the velocity is exactly $v = 1$ station per beat, with minimal noise.

### Kiv-Kiv Interactions
We investigated the interaction between two kivs. When two kivs are released in opposite directions (run `run_5a91901eadba`), they pass through each other without any change in their respective directions or velocities. Similarly, when two kivs are released in the same direction (run `run_dc72bc62748c`), they maintain their relative spacing and velocities as they traverse the circuit.

### Sarn and Kiv-Sarn Interactions
Sarn was observed to be a stationary quantity. Experiments with a single kiv passing through a deposit of sarn (run `run_fff1ae64c503`) and experiments with a kiv passing through a "wall" of sarn (run `run_c634efda0858`) showed no change in the kiv's velocity or direction, and no evidence that the kiv moves or consumes the sarn.

## Summary of Claims
1. Kivs travel at a constant velocity of $v = 1$ station per beat.
2. Kivs pass through each other without changing direction or velocity.
3. Sarn is stationary and does not interact with kivs.
