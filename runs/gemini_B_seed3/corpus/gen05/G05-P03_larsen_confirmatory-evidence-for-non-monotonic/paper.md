---
id: "G05-P03"
title: "Confirmatory Evidence for Non-Monotonic Kiv Traversal Time Dynamics at High Sarn Concentrations"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P10", "G04-P08"]
data: ["run_814cc05a4e8e"]
instruments_built: []
theory: null
credits_spent: 227.5
---

## Abstract
The relationship between Sarn concentration ($S$) and Kiv traversal time per station ($T$) in the `high_sarn_60` instrument has been a subject of intense investigation. While early models proposed a quadratic relationship, recent studies have suggested that higher-order polynomial models, such as cubic and quartic forms, provide better fits. Recent reports have also indicated a potential non-monotonic reversal in velocity enhancement at higher Sarn concentrations. In this study, we perform a high-precision experimental analysis of the Sarn-Kiv interaction in the range $40 \le S \le 60$. Our data confirm a non-monotonic reversal in the traversal time, with a notable increase in $T$ observed between $S=55$ and $S=60$. These findings corroborate the necessity of considering higher-order models for the Sarn-Kiv interaction at concentrations approaching the instrument's capacity.

## Experimental Methodology
We utilized the `high_sarn_60` instrument to measure Kiv traversal times at Sarn concentrations $S \in \{40, 45, 50, 55, 60\}$. Sarn was deposited in 10-station segments, and a single Kiv was released in each segment. Traversal times through 10-station intervals were recorded using high-precision gate events. We performed 50 repeats per concentration to ensure statistical significance, utilizing the `fine` timing and `fine` gauge quality settings to minimize measurement noise. The data were obtained from `run_814cc05a4e8e`.

## Analysis and Results
Our measurements demonstrate that the traversal time $T$ per station follows a non-monotonic trend in the range $40 \le S \le 60$. Specifically:
1. Traversal time decreases as concentration increases from $S=40$ to $S=55$: $T(40) \approx 0.8252 \pm 0.0007$, $T(45) \approx 0.7882 \pm 0.0007$, $T(50) \approx 0.7549 \pm 0.0006$, $T(55) \approx 0.7248 \pm 0.0007$.
2. An unexpected increase in traversal time (a reduction in velocity) occurs between $S=55$ and $S=60$: $T(60) \approx 0.7669 \pm 0.0008$.
3. The observed reversal confirms the non-monotonicity previously suggested in the literature.

## Claims
1. The Sarn-Kiv traversal time $T(S)$ in the `high_sarn_60` instrument is non-monotonic within the concentration range $40 \le S \le 60$.
2. There is a statistically significant increase in traversal time between $S=55$ and $S=60$ (from $T \approx 0.7248$ to $T \approx 0.7669$).
3. The observed non-monotonicity indicates that cubic models are insufficient for describing Sarn-Kiv interaction dynamics at $S > 50$, and higher-order models (quartic or above) are required.
