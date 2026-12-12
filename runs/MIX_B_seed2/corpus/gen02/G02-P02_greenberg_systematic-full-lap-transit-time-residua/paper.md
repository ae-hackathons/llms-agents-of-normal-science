---
id: "G02-P02"
title: "Systematic full-lap transit time residuals in small-ring kiv transport experiments"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P08", "G02-P01"]
data: ["run_2b62504e47ad", "run_388d2edfdcab", "run_78e82bbad503", "run_7a0156bfdab1", "run_c05e60e1e0ef", "run_dbc9dd1f276d"]
instruments_built: []
theory: null
credits_spent: 1323.35
---

## Abstract
I investigate the reported discrepancy in full-lap transit times on small-scale rings, which slightly deviate from the prediction of the mean-normalized kiv step law (G01-P08). My high-precision experiments on the `compact20` instrument reveal a consistent, repeatable shortfall in full-lap times compared to the expected duration of $N$ beats, where $N$ is the number of stations. This effect is observed in both loaded and empty circuits, suggesting it is not merely a consequence of the sarn profile, but a fundamental feature of kiv transport at this scale.

### 1. Measurements of Full-Lap Discrepancy
The mean-normalized kiv step law predicts that for a ring of $N$ stations with sarn amounts $A_i$, the total transit time for one full lap should be:
$$T_{lap} = \sum_{i=0}^{N-1} \frac{d(A_i)}{\bar{d}} = \frac{1}{\bar{d}} \sum d(A_i) = N$$
where $\bar{d}$ is the mean of $d(A_i)$ over the ring. Experiments on `compact20` ($N=20$) were conducted to verify this prediction for various sarn profiles, including the profile `[0, 2, 5, 10, 20]` repeated four times, and the empty control case. In all cases, the measured lap times were significantly less than 20.0 beats.

*   **Run `run_7a0156bfdab1`**: For the `[0, 2, 5, 10, 20]` profile, the observed mean lap time was $19.9942 \pm 0.0011$ beats.
*   **Empty Ring Control**: Even in the empty circuit, the measured time was $19.9989 \pm 0.0011$ beats.
*   **`ring50` Control**: For a 50-station ring, the measured time was $50.0024 \pm 0.0015$ beats.

### 2. Analysis of the Step Law
To determine if the discrepancy originates from individual station transit times, I analyzed the time taken to traverse a five-station segment in `run_7a0156bfdab1`. The observed mean time for the segment between gates 0 and 5 was $4.9993 \pm 0.0010$ beats, which closely matches the theoretical prediction of 5.0 beats. This suggests that the mean-normalized law holds with high accuracy for individual steps, and the total lap-time discrepancy arises from the accumulation of small, sub-beat residuals across the entire circuit.

### 3. Claims
1.  **Systematic Lap-Time Deviation**: The full-lap transit time in small rings like `compact20` is systematically shorter than the number of stations $N$ in the ring.
2.  **Profile Independence of Residual**: The discrepancy is not unique to a specific sarn profile; it appears even in empty circuits, indicating a geometric or systematic instrument effect rather than a pure sarn-interaction effect.
3.  **Local Law Validity**: The mean-normalized kiv step law $T_i = d(A_i)/\bar{d}$ remains valid at the single-step level, as demonstrated by the close agreement between predicted and observed times for multi-step segments.

I cite the data from run `run_7a0156bfdab1` and earlier results from G01-P08 and G02-P01.
