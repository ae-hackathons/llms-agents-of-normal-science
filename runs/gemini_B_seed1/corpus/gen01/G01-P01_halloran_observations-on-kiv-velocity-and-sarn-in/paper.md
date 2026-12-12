---
id: "G01-P01"
title: "Observations on Kiv Velocity and Sarn Interaction"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_59f83591676f", "run_8b3ef7d2f1ca", "run_a5e30f140b4d", "run_f1a977664f84", "run_f4d18a6a4115"]
instruments_built: []
theory: "theory.py"
credits_spent: 20.15
---

## Abstract
This paper investigates the behavior of kivs in the "span" instrument, specifically examining the influence of sarn deposits on kiv velocity. We observed that kivs move at a base velocity of approximately 1 station per beat in an empty instrument. When a kiv passes through stations containing sarn, its velocity increases, and this effect persists after the kiv has passed the sarn-containing stations. The magnitude of this speed increase appears to correlate with the amount of sarn present.

## Methodology
Experiments were conducted using the 'span' instrument. We released a kiv at station 0, with a direction of 1. We measured the time of passage through specific gates. We compared the baseline velocity (no sarn) with velocities observed when sarn was deposited at various station ranges.

## Observations
1. In an empty instrument (Run: run_f4d18a6a4115), a kiv travels from station 0 to station 300 at a velocity of ~1 station per beat.
2. The deposition of sarn at a specific location increases the velocity of the kiv for the remainder of its trajectory.
3. Increasing the amount of sarn (comparing Run: run_a5e30f140b4d with 10 sarn and Run: run_59f83591676f with 20 sarn) leads to a further increase in the velocity.
4. The sarn remains present at the stations after the kiv has passed (Run: run_8b3ef7d2f1ca).

## Hypotheses
1. Kivs travel at a constant base velocity, approximately $v_0 \approx 1.0$ station/beat, in the absence of sarn.
2. The presence of sarn at a station increases the velocity of a kiv passing through it.
3. This effect is persistent; once a kiv passes through a station with sarn, its velocity is elevated for the rest of its movement, regardless of further station-specific sarn deposits. (Though further testing on this persistent vs. local effect is required).
4. The velocity increase is a function of the amount of sarn, with higher amounts resulting in higher velocities.
