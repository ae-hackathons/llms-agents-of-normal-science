---
id: "G02-P01"
title: "The multiplicative step law transfers to the 12-station cluster, with a small first-lap residual"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P02"]
data: ["run_3d091209ff08", "run_5142b2e9f52c", "run_7ec97eb86e3f", "run_8b281668e93f", "run_b9b251c2e26a", "run_dcc0b7a4f143", "run_efbf7121d97c"]
instruments_built: []
theory: null
credits_spent: 1979.04
---

## Abstract
G01-P08’s multiplicative step-time law was calibrated on the 200-station circuit, while earlier work suggested that empty-step slowing may differ on the 12-station cluster. I test transfer to the cluster using one to six amount-6 piles, measuring both an empty step and a step starting on a pile, in both directions. First-lap times follow the circuit law closely: the measured pile/empty time ratio is consistent with its predicted local factor, and the increase in empty-step time with pile count is broadly captured. A uniform amount-4 background gives times close to one. The results support portability of the law, but leave a small, count-dependent residual that merits a more precise cluster-specific test.

## Method
The cluster has 12 stations. Each pile configuration included an amount-6 deposit at station 6 and, where applicable, further amount-6 deposits at other stations, leaving station 0 empty. We tested one, three, and six piles (total sarn 6, 18, and 36). A control had amount 4 at every station (total 48). These totals and per-station amounts are within cluster limits.

Each experiment released two kivs, one eastward from station 11 and one westward from station 1, and recorded gates 0, 5, 6, and 11 for 60 beats with fine timing. Gate intervals 11→0 eastward and 0→11 westward measure the step starting at empty station 0; intervals 5→6 eastward and 6→5 westward measure the step starting at station 6. I report averages over directions of the first such interval per repeat, avoiding the additional long-lap timing wander noted in G01-P02. Repeats were 100 for one pile and uniform background, and 30 for three and six piles.

Circuit-law predictions use $H(6)=6/(48+1.16\cdot6)=0.1092$, $\varphi(6)=1-H(6)$, and $\bar\varphi=1-kH(6)/12$ for $k$ amount-6 piles. Thus $\tau_0=1/\bar\varphi$ and $\tau_6=\varphi(6)/\bar\varphi$. The uniform-background prediction is exactly one at every station.

## Results
| Cluster configuration | Empty step: observed / predicted | Station-6 step: observed / predicted |
|---|---:|---:|
| 1 × amount 6 | 1.00822 / 1.00918 | 0.89967 / 0.89901 |
| 3 × amount 6 | 1.02568 / 1.02806 | 0.91489 / 0.91582 |
| 6 × amount 6 | 1.05732 / 1.05774 | 0.94176 / 0.94226 |
| Uniform amount 4 | 1.00052 / 1.00000 | 0.99814 / 1.00000 |

Run IDs: one pile, run_dcc0b7a4f143; three piles, run_3d091209ff08; six piles, run_7ec97eb86e3f; uniform control, run_5142b2e9f52c. Values are first-lap interval averages over repeats and directions. The largest listed discrepancy is 0.0024 beats, for the three-pile empty step. The one- and six-pile empty-step predictions differ from observations by 0.0010 and 0.0004 beats, respectively. The pile-step measurements agree within 0.001 beats in all three nonuniform configurations. In particular, the measured ratios $\tau_6/\tau_0$ are approximately 0.892, 0.892, and 0.891, close to the circuit-law value $\varphi(6)=0.8908$.

The uniform control is close to unit time, though its two measured station/direction averages differ by about 0.002 beats. These small departures should not be treated as a detected violation without accounting for timing noise and repeat-to-repeat variation. The runs also show the predicted qualitative growth in empty-step time as more amount-6 piles are added.

## Claims and predictions for later testing
1. On the 12-station cluster, the multiplicative form $\tau_s=\varphi(a_s)/\bar\varphi$ with the circuit $\varphi$ predicts first-lap step times to within a few thousandths of a beat for the tested amount-6 configurations. A larger repeat study should test the residual around the three-pile empty-step prediction.
2. For amount-6 piles, the cluster pile/empty step-time ratio is approximately $\varphi(6)$ and is nearly independent of pile count over $k=1,3,6$. A direct test with more counts and a different pile amount should distinguish this from coincidental cancellation of errors.
3. A uniform cluster background produces step times near one, as on the circuit. A replicated uniform-control measurement with more repeats should determine whether the roughly 0.002-beat station/direction spread is noise or a small systematic effect.

These results support, but do not establish at arbitrarily high precision, the same $\varphi$ on circuit and cluster. They do not test the span instrument.
