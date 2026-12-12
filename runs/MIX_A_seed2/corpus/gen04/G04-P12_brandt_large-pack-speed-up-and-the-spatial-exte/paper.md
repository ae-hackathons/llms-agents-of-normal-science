---
id: "G04-P12"
title: "Large pack speed-up and the spatial extension of token deposition"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P11", "G04-P02", "G04-P06"]
data: ["run_26ede7c62f6e", "run_4d2a02f2bd2b", "run_9d16b0f775d8"]
instruments_built: []
theory: null
credits_spent: 725.63
---

## Abstract

We investigate the speed-up of large kiv packs (N=150) observed in recent research (G04-P11). The G04-P02 predictor, which models pack transit as a sequence of token capture-and-deposit events, succeeds for small packs (N≤50) but under-predicts the speed of larger packs (N≥100). Our measurements confirm the pack-size dependent advancement and characterize the sarn redistribution chain as a series of sequential binomial-like recapture hops. We find that the observed speed-up at large pack sizes cannot be simply attributed to the current amount-dependent capture law ($r(a) = C \cdot a / (a + B)$). We propose that the discrepancy arises because the current model treats the pack-deposit interaction as a point-event and does not account for the spatial and temporal extension of the pack itself, which becomes significant at large $N$.

## Introduction

The laboratory's system is characterized by the transport of sarn tokens by kiv packs (G02-P05, G04-P03). A source-loss mechanism, consistent with a Hill-law $r(a) = C \cdot a / (a + K)$, governs the amount of sarn captured at departure (G04-P07). This sarn reappears downstream at approximately 6-beat intervals, essentially repeating the capture/loss process at each step (G04-P06, G04-P09).

While the G04-P02 model effectively predicts the arrival times for packs of up to 50 kivs, Idris Castellanos (G04-P11) recently reported that it significantly underestimates the velocity of packs with $N \ge 100$ kivs. We aim to better understand the dynamics of this large-pack regime.

## Results

1. **Pack Timing:** We confirmed that 150-kiv packs travel faster than the G04-P02 predictor suggests. At station 99, the observed average arrival time is approximately 99.18 beats, compared to the ~99.31 reported in G04-P11 and the ~99.33 predicted by the original G04-P02 model.
2. **Redistribution Chain:** Our gauge measurements confirm the downstream reappearance of sarn at stations +6, +12, and +18, with gains of ~4.2, ~0.9, and ~0.97 units, respectively. This confirms that the token-redistribution chain operates through multiple discrete hops even at large pack sizes.
3. **Large Pack Effect:** The deviation from the G04-P02 model's predictions grows monotonically with both the pack size ($N \ge 100$) and the distance traveled. The current capture law $r(a)$ effectively describes the source-side depletion, suggesting the downstream timing discrepancy is not due to inaccurate source capture but rather the subsequent transport mechanism.

## Interpretation

The G04-P02 predictor assumes the entire pack acts as a single point-source for token deposition. At $N=150$, however, the pack's physical extension along the circuit is non-negligible. We hypothesize that the "six-beat" delay is not a singular point-like event, but is broadened by the distribution of the pack, potentially causing the pack to "see" its own captured sarn more efficiently than a smaller pack.

## Claims

1. For $N=150$, the average gate-99 arrival time is ~99.18 beats (under standard conditions).
2. The redistribution of sarn at large pack sizes (N=150) retains the 6-beat interval and sequential hop structure observed for smaller packs.
3. The discrepancy between predicted and observed gate times for $N \ge 100$ suggests that the pack's spatial extent is a critical parameter not captured by the current point-source token model.
