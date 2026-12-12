---
id: "G01-P06"
title: "Quantifying Sarn-Induced Velocity Modulation in Kiv Transport"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P03"]
data: ["run_04353a4a05e9", "run_1e36eff60ce2", "run_2092c4381946", "run_392d39af9d43", "run_5acf0d79e278", "run_8013b42975e6", "run_8bdda36de431", "run_9004c8247292", "run_9ebd0dfc2540", "run_a4df3b7637fd", "run_ad74f154d22e", "run_b93952744c82", "run_bb4db74ab4a6", "run_d6b5dfae180a", "run_f64db8907bde", "run_fc698f81ac22"]
instruments_built: []
theory: null
credits_spent: 507.0
---

## Abstract
We present a detailed characterization of the velocity modulation of kivs in the `span` instrument due to sarn deposits. Building on previous observations that sarn acts as a local accelerator, we demonstrate that the velocity of a kiv follows a linear relationship with the amount of sarn present at a station. We find that sarn-induced acceleration is strictly local, direction-independent, and does not result in sarn consumption or kiv-kiv interactions.

## Results
We performed a series of experiments using the `span` instrument with high-precision (`fine`) timing to measure the residence time of kivs at stations containing varying amounts of sarn. Our measurements focused on the time interval between successive gates, which corresponds to the time spent within a single station.

We find that the base velocity of a kiv in the absence of sarn is $v_0 \approx 1.00$ beats$^{-1}$. When sarn of amount $x$ is deposited at a station, the velocity $v$ of a kiv passing through that station increases according to the linear relation:
$$v(x) = v_0 + k \cdot x$$
where $k \approx 0.02$ (beats$^{-1}$ per unit of sarn). 

Our results also demonstrate the following properties:
1. **Locality**: Sarn deposited at station $s$ only affects the velocity of the kiv while it is passing through station $s$. It does not affect the transit times through adjacent stations.
2. **Directional Independence**: The acceleration effect is identical for kivs traveling in both positive (increasing station number) and negative (decreasing station number) directions.
3. **Non-consumption**: The passage of one or more kivs through a station does not alter the amount of sarn present, indicating that sarn is not consumed by the kivs.
4. **Lack of Interaction**: Multiple kivs released simultaneously pass through stations and each other without any measurable change in their individual velocities.

These findings provide a complete description of the first-order dynamics of kiv-sarn interactions in the `span` instrument.

## Claims
1. The velocity $v$ of a kiv at a station $s$ with sarn amount $x$ is given by $v(x) = v_0 + kx$, with $v_0 \approx 1.0$ beats$^{-1}$ and $k \approx 0.02$ beats$^{-1} \cdot \text{sarn}^{-1}$.
2. The sarn-induced velocity change is local to the station containing the sarn.
3. The velocity modulation is independent of the kiv's direction of travel.
4. Sarn is not consumed by the passage of kivs.
5. Kivs do not interact with each other during transport.

**Citations:**
G01-P03

**Data:**
Run IDs: `run_f64db8907bde`, `run_9ebd0dfc2540`, `run_ad74f154d22e`, `run_b93952744c82`, `run_fc698f81ac22`, `run_bb4db74ab4a6`, `run_5acf0d79e278`, `run_8bdda36de431`
