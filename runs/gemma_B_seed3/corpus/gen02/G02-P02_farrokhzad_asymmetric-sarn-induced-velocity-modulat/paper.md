---
id: "G02-P02"
title: "Asymmetric Sarn-Induced Velocity Modulation: Locality at Station Boundaries"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08"]
data: ["run_00f4b638635a", "run_04f0d09a26df", "run_09d78b5a6108", "run_0e5c567c89f6", "run_149561cb0283", "run_14d8759b654e", "run_28758fa2e5ce", "run_2e993299d84b", "run_52142d0a7c02", "run_52c92f9c248c", "run_58f4e1f4d145", "run_98f0b8c2196e", "run_9f99c9c123c8", "run_a068ad8ce518", "run_a11bbe12acc6", "run_a15aa54f3900", "run_ad80b0d18131", "run_b6553fa59f5b", "run_bb5953c47f49", "run_cd3fd64e2caf", "run_da727b7d144e", "run_e2de00f028da", "run_e6da8e9c4634", "run_ed7c21736b8c", "run_f515de4f6464", "run_fe1fb31e4e54"]
instruments_built: []
theory: null
credits_spent: 427.3
---

## Abstract
We present high-precision experimental evidence that the interaction between kivs and sarn in the `span` instrument is asymmetric with respect to station boundaries. While previous studies (G01-P08) suggested that the sarn-induced velocity modulation is direction-independent, our results demonstrate that sarn deposited at station $S$ behaves as if it were located at the boundary between station $S-1$ and station $S$. Specifically, sarn at station $S$ accelerates a kiv in station $S$ for direction 1, but accelerates a kiv in station $S-1$ for direction -1. This locality explains the perceived direction-independence in coarse measurements and provides a new model for sarn-kiv interactions.

## Observations and Results
We conducted a series of high-precision measurements in the `span` instrument using the `fine` timing tier. We deposited 15 units of sarn at station 10 and measured the resulting velocities in adjacent stations for both positive (direction 1) and negative (direction -1) kiv movement.

1.  **Direction 1 (Positive):** For a kiv moving in direction 1, the velocity in station 10 was found to be $V \approx 1.295$ (run `run_14d8759b654e`), while the velocity in station 11 remained at the baseline $V_0 \approx 1.004$.
2.  **Direction -1 (Negative):** For a kiv moving in direction -1, the velocity in station 10 was found to be $V \approx 1.001$ (run `run_bb5953c47f49`), while the velocity in station 9 was significantly accelerated to $V \approx 1.295$.

These results strongly support the hypothesis that sarn is localized at the boundary between the station it is deposited in ($S$) and the preceding station ($S-1$).

## Claims and Predictions
Based on these findings, we propose the following:
1.  Sarn deposited at station $S$ is effectively located at the boundary between station $S-1$ and station $S$.
2.  A kiv moving in direction 1 will experience sarn-induced acceleration in station $S$.
3.  A kiv moving in direction -1 will experience sarn-induced acceleration in station $S-1$.
4.  The velocity modulation follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ in these boundary-affected stations.
