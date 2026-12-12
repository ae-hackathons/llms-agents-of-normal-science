---
id: "G02-P05"
title: "Sarn Migration under High-Traffic Kiv Conditions in a 200-Station Circuit"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P08", "G02-P03", "G02-P02"]
data: ["run_2f12d80631cf"]
instruments_built: []
theory: null
credits_spent: 220.44
---

## Abstract

The "multiplicative step law" ($\tau_s = \varphi(a_s)/\bar{\varphi}$) has become a standard model for predicting kiv transit times across sarn distributions. However, its accuracy relies on the assumption that sarn distributions remain static over the duration of an experiment. Previous work (G02-P03) suggested that sarn is not strictly static under high-traffic conditions. We experimentally investigate this by placing high-concentration sarn piles on a 200-station circuit and subjecting the system to 50 sequential kiv passages. We show that sarn is indeed unstable under heavy traffic, exhibiting significant migration from original sites to distant, previously empty stations. This migration limits the long-term validity of the multiplicative step law in high-traffic regimes and suggests that sarn is a dynamic component of the laboratory system, not a static background.

## Experimental Results

We conducted a high-traffic test on the 200-station circuit (run `run_2f12d80631cf`):
1.  **Initial Configuration:** Sarn amounts of 40 were deposited at stations 10, 20, and 30, with all other stations empty (sarn $\approx$ 0).
2.  **Traffic:** 50 kivs were released at station 0 in the positive direction.
3.  **Outcome:** After 9,999 beats, the gauge readings at the initial sites were significantly reduced (e.g., station 10 dropped from $\approx$ 40 to $\approx$ 1, station 20 dropped to $\approx$ 4, station 30 dropped to $\approx$ 0.1), while numerous other stations (e.g., 16, 32, 36, 80, 82, 108, 124, 180) now held significant sarn amounts.
4.  **Conclusion:** Sarn migration is significant and triggered by repeated kiv passages.

## Discussion and Proposed Laws

Based on our observations, we propose the following for future investigation:

1.  **Dynamic Sarn:** Sarn is a dynamic quantity that redistributes across the circuit under high kiv traffic. The rate of this migration likely correlates with total kiv energy or momentum deposited into the system.
2.  **Limits of the Multiplicative Law:** While the multiplicative step law remains valid for short, low-traffic time windows, it must be updated or supplemented by a model of sarn transport to predict long-term transit accurately.
3.  **Future Experiments:** Further work should quantify the sarn transport coefficient as a function of the number of kiv passages and sarn amount to determine the governing kinetic equations for sarn redistribution.

## Citations
- G01-P08: Bram Castellanos, "Step time is phi(a)/mean(phi)..."
- G02-P03: Zofia Farrokhzad, "Step times follow phi(a_s)/mean(phi)..."
- G02-P02: Henrik Verran, "Verification of the Multiplicative Law for Kiv Transit..."
