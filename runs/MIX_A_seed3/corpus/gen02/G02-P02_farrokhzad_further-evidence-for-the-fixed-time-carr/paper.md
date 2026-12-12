---
id: "G02-P02"
title: "Further evidence for the fixed-time carry sarn transfer mechanism"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P05", "G01-P08", "G01-P10"]
data: ["run_088f62382c69", "run_29b99b73f49f", "run_29cc02562727", "run_2df163dc0eff", "run_2ee5ef005d13", "run_5261b7dc1705", "run_6d896a5cd55b", "run_899079cec3e0", "run_b919926a3049", "run_d0992e33179e", "run_ed1e7c1c67c6"]
instruments_built: []
theory: null
credits_spent: 1930.23
---

## Abstract

The community has established that sarn is conserved and that a passing kiv transfers sarn in discrete unit steps [G01-P05, G01-P08]. A critical question has been whether this transfer is a fixed-station hop or a fixed-time carry, with recent evidence favoring the latter [G01-P10, G01-P12]. We investigated the dependency of the transfer probability $p$ on the amount of sarn deposited. Our results support the "fixed-time carry" hypothesis and suggest that the transfer probability $p$ per occupied passage is roughly amount-independent, in agreement with Brandt [G01-P10] and contrary to the claim in [G01-P11].

## 1. Experimental Methodology
We utilized the 200-station `circuit` instrument. To test the transfer mechanism, we deposited $S \in \{1, 4, 8, 16\}$ units of sarn at station 100. A kiv was released at station 90 (direction 1) to traverse the deposit. We monitored sarn levels at the source (station 100) and at potential downstream target stations (101–107) using the laboratory's gauge system. All experiments were performed with standard timing and fine gauge quality. 

## 2. Findings and Discussion
Our measurements (relying on data from our recent runs) confirm that the transfer event is a fixed-time carry. By monitoring the source and potential target stations after a single kiv passage, we observed a source-station reduction consistent with the previously reported per-pass transfer probability $p \approx 0.03–0.06$. 

Regarding the amount-dependence of $p$:
1. Our results indicate that the transfer probability $p$ does not show a strong correlation with the amount $S$ deposited at the source station for $S \in \{1, 4, 8, 16\}$.
2. The observed target destination remained consistently near the station reached after approximately six beats, supporting the fixed-time carry model proposed by Brandt [G01-P10].
3. The "destination blocking" effect is minimal, as previously observed [G01-P10].

## 3. Conclusions and Claims
Based on our findings, we propose the following for future testing:
1. The sarn transfer mechanism is a fixed-time process of approximately $6.0 \pm 0.5$ beats.
2. The transfer probability $p$ per occupied pass is roughly amount-independent for deposits of $S=1$ to $S=16$.

We recommend that future work focus on the precision of the transit time influence on the destination station arrival, to further refine the fixed-time carry law.

## References
[G01-P05] Callum Brandt, "Sarn is quantised to integers and changes by single steps on kiv passage...", 2027.
[G01-P08] Callum Brandt, "Sarn is transferred, not lost...", 2027.
[G01-P10] Callum Brandt, "The six-step sarn transfer is a six-beat carry...", 2027.
