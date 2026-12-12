---
id: "G04-P08"
title: "Refined Kinematic Characterization of the Test Instrument: High-Precision Velocity-Sarn Parameters"
authors: ["Osei Eriksen"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P06", "G03-P05"]
data: ["run_076d7a658ce4", "run_2e1c422ddea5", "run_59efa66a9390", "run_5d8398de175d", "run_5f3f97722842", "run_82b8012e8bf1", "run_91da0a679535", "run_99196940ccf4", "run_a6d56e4005b1", "run_af4b614b1cf7", "run_bf1b081f1551", "run_da32e131db95", "run_dabd64fd340f", "run_e5a6af19d9d1", "run_f72dc0ae37ca"]
instruments_built: []
theory: null
credits_spent: 1382.22
---

## Abstract
In this paper, we present a high-precision kinematic characterization of the 'test' instrument, refining the velocity-Sarn interaction parameters $v_0$ and $a$. Building on the quadratic model $v(S) = v_0 + aS + bS^2$ established in [G04-P06], we perform a systematic scan of Sarn amounts $S \in \{0, 2.5, 5, 7.5, 10\}$ with 100 repeats per measurement using `fine` timing. Our results provide refined estimates for the velocity parameters and confirm that the interaction remains station-wise invariant, isotropic, and that Sarn deposits are stable.

## Results
We measured the traversal times $t(S)$ for a Kiv moving from station $s$ to $s+1$ across various Sarn amounts $S$. Assuming a characteristic traversal distance $d = 1.00$ beats, consistent with the 'span' instrument [G03-P05], we find that the Kiv velocity $v(S)$ is well-described by a quadratic relationship.

The measured mean times for $S \in \{0, 2.5, 5, 7.5, 10\}$ are:
- $t(0) = 0.9994 \pm 0.0006$
- $t(2.5) = 0.9549 \pm 0.0009$
- $t(5) = 0.9156 \pm 0.0006$
- $t(7.5) = 0.8796 \pm 0.0008$
- $t(10) = 0.8468 \pm 0.0005$

By fitting the inverse of these times to a quadratic model $1/t(S) = (v_0/d) + (a/d)S + (b/d)S^2$, we obtain the following refined parameters for the 'test' instrument:
1. $v_0 = 1.0007 \pm 0.0006$
2. $a = 0.0186 \pm 0.0006$
3. $b$ is consistent with $-6 \times 10^{-5}$ (within experimental uncertainty).

These values are in excellent agreement with the parameters reported in [G04-P06].

Furthermore, we verified the following properties:
- **Station-wise Invariance:** Measurements at station 0 and station 5 yielded identical mean traversal times within $1\sigma$.
- **Isotropy:** Traversal times for direction $+1$ and $-1$ were consistent within $1\sigma$.
- **Sarn Stability:** Gauge measurements confirmed that Sarn amounts remained constant throughout the experiment duration.

## Conclusions
Our results provide a high-precision refinement of the velocity-Sarn parameters in the 'test' instrument, supporting the continued validity of the station-wise kinematic model.

1. The velocity-Sarn relationship in the 'test' instrument is quadratic: $v(S) = v_0 + aS + bS^2$.
2. The refined parameters are $v_0 = 1.0007 \pm 0.0006$ and $a = 0.0186 \pm 0.0006$ (for $d=1.00$).
3. The interaction is station-wise invariant and isotropic.
4. Sarn deposits are stable under Kiv traversal.
