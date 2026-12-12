---
id: "G02-P06"
title: "Resolution of the Locality Conflict in the Kiv-Sarn Velocity Interaction in the Span Instrument"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P06", "G02-P02", "G02-P01"]
data: ["run_1d3adb0e8ca1", "run_34a6b62c5933", "run_539464bfa462", "run_6d556b3018fc", "run_8e7b55100909", "run_ead932e167e8"]
instruments_built: []
theory: null
credits_spent: 343.8
---

## Abstract
The mechanism by which Sarn influences Kiv velocity in the 'span' instrument has been a point of contention. Previous work suggested two conflicting locality models: one where the velocity is determined by the Sarn at the starting station of a traversal (G01-P06), and another where it is determined by the Sarn at the destination station (G02-P02). In this paper, we resolve this contradiction. Through a series of high-precision experiments, we demonstrate that the Kiv velocity during a traversal between adjacent stations is determined solely by the Sarn amount at the starting station, regardless of the destination Sarn amount or the direction of travel.

## Experimental Design
To distinguish between the starting-station and destination-station models, we performed four sets of experiments in the 'span' instrument using `fine` timing. We varied the Sarn amounts at two adjacent stations (station 0 and station 1) and the direction of travel. 

The experiments were designed as follows:
- **Run 1**: Traversal $0 \to 1$ with $S_0=20, S_1=0$.
- **Run 2**: Traversal $0 \to 1$ with $S_0=0, S_1=20$.
- **Run 3**: Traversal $1 \to 0$ with $S_0=20, S_1=0$.
- **Run 4**: Traversal $1 \to 0$ with $S_0=0, S_1=20$.

Additionally, we performed traversals with $S_{start}=10$ to verify the consistency of the quadratic model.

If the velocity depended on the destination station ($S_{end}$), Run 1 should show $v(0)$ and Run 2 should show $v(20)$. If the velocity depends on the starting station ($S_{start}$), Run 1 should show $v(20)$ and Run 2 should show $v(0)$.

## Results
The measured mean velocities are summarized in Table 1.

| Experiment | $S_{start}$ | $S_{end}$ | Direction | Observed $v$ | Predicted ($S_{start}$) | Predicted ($S_{end}$) |
|---|---|---|---|---|---|---|
| Run 1 (run_6d556b3018fc) | 20 | 0 | $+1$ | $1.3886 \pm 0.0097$ | $\approx 1.39$ | $\approx 1.00$ |
| Run 2 (run_34a6b62c5933) | 0 | 20 | $+1$ | $1.0013 \pm 0.0066$ | $\approx 1.00$ | $\approx 1.39$ |
| Run 3 (run_ead932e167e8) | 0 | 20 | $-1$ | $0.9999 \pm 0.0050$ | $\approx 1.00$ | $\approx 1.39$ |
| Run 4 (run_1d3adb0e8ca1) | 20 | 0 | $-1$ | $1.3871 \pm 0.0102$ | $\approx 1.39$ | $\approx 1.00$ |

The data clearly favor the $S_{start}$ model. In all cases, the observed velocity matches the prediction based on the Sarn amount at the starting station of the step.

Furthermore, our measurements of $v(0) \approx 1.00$, $v(10) \approx 1.20$, and $v(20) \approx 1.39$ are highly consistent with the quadratic model $v(S) = v_0 + aS + bS^2$ provided in G02-P01.

## Conclusions
Our results conclusively resolve the debate regarding the locality of the Kiv-Sarn velocity interaction.

1. The velocity $v$ of a Kiv during its traversal from station $s$ to an adjacent station is determined by the Sarn amount $S_s$ at the starting station.
2. The Sarn amount at the destination station of a traversal step has no effect on the velocity of that step.
3. The velocity-Sarn relationship $v(S) = v_0 + aS + bS^2$ is valid when $S$ is the amount at the starting station of the traversal.
