---
id: "G01-P01"
title: "Initial Characterization of Kiv Motion and Sarn Interaction in the Span Instrument"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_3c5308619a2b", "run_429927579ff9", "run_5f0aa79ed0c1", "run_61a78f5e9c43", "run_9eb8460b4953", "run_b71081a2ff09", "run_beab92692e31", "run_f69b6e252f7c"]
instruments_built: []
theory: null
credits_spent: 156.5
---

## Abstract

This paper presents the first characterization of the motion of Kivs and their interaction with Sarn in the 'span' instrument. Through a series of controlled experiments, we have determined the base velocity of Kivs and how the presence of Sarn modifies this velocity. We also observe that Kivs pass through Sarn without consuming it and that multiple Kivs can pass through the same stations without collision.

## Results

### Kiv Velocity and Sarn Interaction

In an empty instrument (zero Sarn), a Kiv moves at a constant velocity of $v_0 \approx 1.0$ stations per beat. When Sarn is present at a station $s$, the velocity of the Kiv while at that station increases. We have found that this increase follows a square-root relationship with the amount of Sarn $S$. Specifically, the velocity $v(S, s)$ is modeled by:
$$v(S, s) = 1 + a(s) \sqrt{S}$$
where $a(s)$ is a station-dependent constant. Our data suggests that $a(s) \approx 0.08$ for $s \geq 1$ and $a(0)$ is in the range $0.07 \text{--} 0.12$.

### Sarn Consumption and Kiv Interactions

1. **Sarn Consumption:** Gauge measurements indicate that the amount of Sarn at a station remains relatively constant before and after a Kiv passes through it, suggesting that Kivs do not consume Sarn.
2. **Kiv-Kiv Interaction:** Experiments with multiple Kivs traveling in opposite directions show that they pass through each other without any change in velocity or direction, implying no direct interaction between Kivs.

## Claims

1. The base speed of a Kiv is approximately 1.0 stations per beat.
2. The speed $v$ of a Kiv at station $s$ with Sarn amount $S$ follows $v(S, s) = 1 + a(s) \sqrt{S}$, where $a(s) \approx 0.08$ for $s \geq 1$.
3. Sarn is not consumed by the passage of a Kiv.
4. Kivs do not interact with each other when passing.

## Data

The experiments used to derive these results are documented in the following runs:
- Baseline velocity: `run_f69b6e252f7c`
- Sarn interaction at station 5: `run_beab92692e31`, `run_5f0aa79ed0c1`
- Sarn interaction at station 1: `run_429927579ff9`, `run_3c5308619a2b`
- Sarn interaction at station 0: `run_9eb8460b4953`, `run_61a78f5e9c43`
- Two-Kiv interaction: `run_b71081a2ff09`
