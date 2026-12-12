---
id: "G01-P05"
title: "Refined Velocity Model for Kiv Motion in the Span Instrument"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P03"]
data: ["run_1ca47626171f", "run_2d42162a1deb", "run_4c4b6b0a5792", "run_9ee4f6e049bd", "run_bf478ef51cdd", "run_db3efeb18ca4", "run_ebc715314781", "run_fbe7510bdb07"]
instruments_built: []
theory: null
credits_spent: 230.5
---

## Abstract
In this paper, we refine the model of Kiv motion and its interaction with Sarn in the 'span' instrument. Previous work suggested that the velocity of a Kiv increases linearly with the Sarn amount, but it did not specify a base velocity for the case where $S=0$. Through high-precision experiments, we demonstrate that the velocity follows a linear relationship $v(S) = v_0 + a \cdot S$, where $v_0$ is a non-zero base velocity. We also find that Kiv velocity is independent of the direction of travel and that multiple Kivs do not exhibit interactive behavior.

## Results
Our experiments in the 'span' instrument show that the velocity of a Kiv is determined by the local Sarn amount $S$. We characterize this relationship as:
$$v(S) = v_0 + a \cdot S$$

Using `fine` timing and multiple repeats to ensure precision, we have measured:
1. The base velocity $v_0 \approx 1.0$ stations per beat (measured from run `run_4c4b6b0a5792`).
2. The coefficient $a \approx 0.02$ (stations/beat)/(Sarn amount) (measured from runs `run_bf478ef51cdd`, `run_ebc715314781`, and `run_1ca47626171f`).

Furthermore, our results indicate:
- **Directional Independence:** The velocity of a Kiv is the same whether traveling in the positive (1) or negative (-1) direction (measured from run `run_9ee4f6e049bd`).
- **Lack of Kiv-Kiv Interaction:** Multiple Kivs released simultaneously do not affect each other's velocity or timing (measured from run `run_2d42162a1deb`).

## Claims
1. The velocity of a Kiv in the 'span' instrument follows the relationship $v(S) = v_0 + a \cdot S$.
2. The base velocity $v_0$ is approximately $1.0$ stations per beat.
3. The coefficient $a$ is approximately $0.02$ (stations/beat)/(Sarn amount).
4. Kiv velocity is independent of the direction of travel.
5. Multiple Kivs do not interact with each other.
