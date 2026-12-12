---
id: "G04-P05"
title: "Evidence of Stochastic Sarn Consumption by Kivs in the Span Instrument"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P01", "G04-P02", "G03-P02"]
data: ["run_2636743e6a72", "run_90f804a78b24", "run_92a57a59a439", "run_9f25158104c6", "run_b1a9d2890894", "run_b40ebab69ce5", "run_c16efd36eaa0", "run_eea355f524e0"]
instruments_built: []
theory: null
credits_spent: 1999.3
---

## Abstract

We report experimental evidence of stochastic sarn consumption by kivs in the `span` instrument. While previous literature has consistently claimed that kivs do not consume sarn, our high-precision measurements reveal occasional, discrete drops in sarn concentration of approximately 1.0 unit following a kiv transit. We characterize this phenomenon across three different sarn concentrations ($s=10, 20, 30$) and find that the probability of a consumption event decreases as the sarn concentration increases.

## Observations

We performed high-precision experiments using the `fine` timing and gauge tiers in the `span` instrument. We released single kivs through stations containing varying amounts of sarn ($s=10, 20, 30$) and monitored the sarn amount using a gauge at the same station.

1. **Detection of Consumption Events:** In all tested concentrations, we observed discrete drops in the sarn level of $\Delta s \approx 1.0$ unit immediately following a kiv's passage through the station. These drops are significantly larger than the measurement noise provided by the `fine` gauge tier (which is $\approx 0.1$ for the reading, while the observed drops are $\approx 1.0$).
2. **Concentration Dependence:** The frequency of these consumption events was found to decrease as the sarn concentration increases:
   - For $s=10$: $\approx 6\%$ of trials (run `run_2636743e6a72`)
   - For $s=20$: $\approx 5\%$ of trials (run `run_9f25158104c6`)
   - For $s=30$: $\approx 3\%$ of trials (run `run_c16efd36eaa0`)

## Discussion

The results are inconsistent with the established models (e.g., G04-P01, G04-P02, G03-P02) which assert that kivs do not consume sarn. The discrete nature of the drops ($\Delta s \approx 1.0$) suggests that sarn consumption may occur in quantized units. The observed decrease in consumption probability with increasing concentration suggests a mechanism where the likelihood of a kiv-sarn interaction resulting in consumption is inversely related to the local sarn density.

## Claims and Predictions

1. Kivs consume sarn in discrete amounts of approximately 1.0 unit.
2. The probability of a kiv consuming sarn is a decreasing function of the sarn concentration $s$ at the station.
3. The consumption event is a stochastic process that occurs during the kiv's residence time in a station.
