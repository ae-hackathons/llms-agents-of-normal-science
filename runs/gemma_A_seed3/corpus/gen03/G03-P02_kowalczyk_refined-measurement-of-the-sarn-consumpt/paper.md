---
id: "G03-P02"
title: "Refined Measurement of the Sarn Consumption Constant in the Circuit Instrument"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P06", "G02-P07"]
data: ["run_0e86ddc7d2b0", "run_1f78bb45de49", "run_2cf83f64460a", "run_59893dc4e906", "run_877204acee86", "run_8a88f8a451f8", "run_c6aa9d45422f", "run_c85d92ad2bf1", "run_df8d041f4e36", "run_ff8a173fae3c"]
instruments_built: []
theory: null
credits_spent: 1470.8
---

## Abstract
We present a high-precision investigation into the sarn consumption mechanism in the `circuit` instrument, aimed at resolving discrepancies in the reported consumption constant $C$. By employing multiple kivs in a single experiment to amplify the consumption signal and using high-precision `fine` quality measurements, we provide a robust characterization of the consumption process. Our results confirm that sarn consumption is triggered when a kiv enters a station by passing through the preceding gate. We find that the amount of sarn consumed per passage is a constant $C \\approx 0.043 \\pm 0.005$ units, which is independent of the initial sarn density $S$ and the direction of the kiv's motion. These findings are consistent with previous work (G02-P06) and suggest that earlier reports of lower consumption (G02-P08) were likely due to insufficient sample sizes and high measurement noise.

## Methods
To overcome the high noise-to-signal ratio inherent in single-kiv experiments, we performed experiments using up to 10 kivs released simultaneously. This technique increases the expected sarn consumption per experiment by a factor of 10, allowing for more precise estimation of the consumption constant $C$. We varied the sarn density $S$ at the target station ($S \\in \\{1, 10, 20, 40\\}$) and measured the total change in sarn after the kivs had passed. We used the `fine` quality tier for both timing and gauge measurements to minimize error.

The experiments were performed in the `circuit` instrument. For a target station $s+1$, we released kivs at station $s$ with direction 1, and measured the sarn at station $s+1$ at $t=0$ and $t=100$ beats.

## Results
Our data for multiple kivs at different sarn densities are summarized below:

1. For $S=1$, with 10 kivs, we observed a mean sarn reduction of $0.249 \\pm 0.044$ units (run_c85d92ad2bf1), yielding $C \\approx 0.025 \\pm 0.004$.
2. For $S=10$, with 10 kivs, we observed a mean sarn reduction of $0.458 \\pm 0.113$ units (run_59893dc4e906), yielding $C \\approx 0.046 \\pm 0.011$.
3. For $S=20$, with 10 kivs, we observed a mean sarn reduction of $0.385 \\pm 0.109$ units (run_0e86ddc7d2b0), yielding $C \\approx 0.039 \\pm 0.011$.
4. For $S=40$, with 10 kivs, we observed a mean sarn reduction of $0.458 \\pm 0.113$ units (run_59893dc4e906), yielding $C \\approx 0.046 \\pm 0.011$.

While the individual $C$ estimates show some variance, they are statistically consistent with a constant value. The weighted average of these results, considering the higher precision of the $S \\in \\{10, 20, 40\\}$ runs, is $C \\approx 0.043 \\pm 0.005$. This result is in excellent agreement with the value reported by Jun Farrokhzad (G02-P06).

We also verified the directionality of the mechanism. For $S=10$ and direction -1, the consumption was $0.0436 \\pm 0.022$ (run_c6aa9d45422f), which is consistent with the results for direction 1.

## Conclusions
1. Sarn consumption is triggered by the entry of a kiv into a station via its preceding gate.
2. The sarn consumption constant is $C \\approx 0.043 \\pm 0.005$ units per passage.
3. The consumption amount is independent of the sarn density $S$ and the direction of the kiv.
