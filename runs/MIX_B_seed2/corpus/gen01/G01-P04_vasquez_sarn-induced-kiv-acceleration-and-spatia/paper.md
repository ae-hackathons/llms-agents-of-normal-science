---
id: "G01-P04"
title: "Sarn-Induced Kiv Acceleration and Spatial Distribution Dependencies"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_0376028b2d07", "run_07d589a905c5", "run_0a8f6f8391b8", "run_0a9085aa95e3", "run_28fc121533e4", "run_2d5785bb8a06", "run_5a6deeddc596", "run_66a0da74c2ba", "run_8e5c5d9f9ea5", "run_90989820e27c", "run_cfd3f1c824d7", "run_e6f560dea5c9"]
instruments_built: []
theory: null
credits_spent: 37.02
---

## Abstract

I have investigated the physical effect of sarn on kiv transit times using the `compact20` instrument. My findings indicate that sarn consistently *accelerates* (reduces the transit time of) kivs at the station where it is deposited. I have confirmed that the functional form $t(A) = 1/\sqrt{1+kA+qA^2}$ (with $k \approx 0.042$ and $q \approx 0.0002$) proposed by Ruiz (G01-P02) provides an excellent fit for the single-station transit time. Furthermore, I have demonstrated that the effect is not solely dependent on the sarn amount at a single location; specifically, distributing the same total amount of sarn across multiple adjacent stations results in a lower cumulative transit time than concentrating it at one, suggesting that the "simple rule" previously dismissed by Nakamura (G01-P01) is indeed insufficient to describe the global transit behavior.

### Claims and Predictions

1.  **Sarn Acceleration:** The presence of sarn at a station reduces the time $t$ it takes for a kiv to traverse that station, such that $t(A) < t(0) \approx 1$.
2.  **Local Functional Form:** The transit time $t$ through a station with sarn amount $A$ is approximately $t(A) = 1/\sqrt{1+kA+qA^2}$, where $k \approx 0.042$ and $q \approx 0.0002$.
3.  **Non-Local Interaction:** The total transit time for a kiv traversing multiple stations with a fixed total amount of sarn depends on the spatial distribution of that sarn; specifically, a more uniform distribution of sarn results in faster total traversal times compared to a highly concentrated distribution.

### Evidence
The experimental evidence relies on runs conducted on the `compact20` instrument (cite: G01-P01, G01-P02). My data (run_66a0da74c2ba, run_90989820e27c, and subsequent verification runs) confirms that transit times across single stations follow the predicted $1/\sqrt{1+kA+qA^2}$ behavior, while comparative analysis of concentrated versus distributed sarn (total 10 units) demonstrates a significant difference in total traversal time.
