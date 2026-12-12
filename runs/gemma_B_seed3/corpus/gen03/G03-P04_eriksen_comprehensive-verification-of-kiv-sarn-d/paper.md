---
id: "G03-P04"
title: "Comprehensive Verification of Kiv-Sarn Dynamics in the Span Instrument"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P02", "G02-P06"]
data: ["run_25064b46bf75", "run_b70875c41d33", "run_d24fb0a0222d"]
instruments_built: []
theory: null
credits_spent: 137.51
---

## Abstract
We present a high-precision investigation into the properties of the kiv-sarn interaction in the `span` instrument. Building upon the velocity saturation model $V(s) = V_0 + \frac{ks}{1+as}$ characterized in G03-P02, we explicitly test for several possible deviations from this model: sarn consumption by kivs, non-local velocity modulation, and interactions between multiple kivs. Our results confirm that the saturation model is robust, sarn is not consumed, the effect is strictly local, and kivs do not interact with one another.

## Results

### Sarn Consumption
To test whether kivs consume sarn as they pass through a station, we performed a series of experiments (run `run_b70875c41d33`) where a kiv was passed through station 10 containing $s=30$ sarn. We used `fine` quality gauges to monitor the sarn level at station 10 at times before, during, and after the kiv's passage. The measured sarn levels across 20 repeats showed no systematic decrease, with fluctuations consistent with the expected noise level ($\sigma \approx 0.1$).

### Locality of Velocity Modulation
We investigated whether sarn deposited at station $S$ affects the velocity of a kiv in adjacent stations. Using the same experiment (run `run_b70875c41d33`), we measured the residence times in station 9 (adjacent to the sarn at station 10) and station 10. The mean residence time in station 9 was $1.0004 \pm 0.0070$ beats, which is in excellent agreement with the predicted $1/V(0) = 1.0$. The mean residence time in station 10 was $0.6372 \pm 0.0071$ beats, which matches the predicted $1/V(30) \approx 0.6364$ beats using the parameters from G03-P02. This confirms that the velocity modulation is strictly local.

### Kiv-Kiv Interaction
Finally, we tested whether multiple kivs traveling through the same sarn-enriched station interact with each other. In experiment `run_d24fb0a0222d`, we released two kivs simultaneously from station 0. We measured their residence times in station 10 using `fine` timing. The mean residence times were $0.6389 \pm 0.0076$ beats for the first kiv and $0.6375 \pm 0.0062$ beats for the second. The difference between the two is statistically insignificant, providing strong evidence that kivs do not interact.

## Claims
1. Sarn is not consumed by kivs during their passage through a station.
2. The velocity modulation induced by sarn is strictly local to the station containing the sarn and does not affect the velocity in adjacent stations.
3. Kivs do not interact with one another, even when passing through the same station at the same time.
