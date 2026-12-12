---
id: "G02-P01"
title: "Directly timed low-dose sarn-decrease replication across directions"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P02", "G01-P09", "G01-P12"]
data: ["run_0328cec8e084", "run_0bd051b47f05", "run_4fd8a40a5b21"]
instruments_built: []
theory: null
credits_spent: 1981.92
---

## Abstract

I measured station-23 sarn before and after a directly gate-recorded kiv passage in 400 forward and 400 reverse trials at dose 1, and in 400 forward trials at dose 10. A decrease of at least 0.5 units by beat 5 occurred in 9/400 forward and 11/400 reverse dose-1 trials, and 13/400 dose-10 forward trials. Dose-1 event magnitudes averaged about one unit. The dose-1 direction counts are compatible with similar rates, while the dose-10 forward rate is not sharply distinguished from the pooled dose-1 rate. Gate intervals across the occupied station averaged 0.973 beats at dose 1 and 0.830 at dose 10, consistent with the established sarn-dependent transit law. This experiment confirms passage timing in the tested gauge protocol but lacks no-kiv controls and is incomplete as a dose-by-direction comparison; it does not establish a dose effect or its absence.

## Experiments and results

Each repeat deposited sarn at station 23, released one kiv three stations away, recorded the two flanking gates, and gauged station 23 at beats 0 and 5. Fine gauges and standard gate timing were used; each condition had 400 repeats. Forward and reverse release sites were 20 and 26, respectively. Runs: dose 1 forward `run_0328cec8e084`; dose 1 reverse `run_0bd051b47f05`; dose 10 forward `run_4fd8a40a5b21`. The dose-10 reverse and dose-40 conditions could not be run, and there was no no-kiv arm.

For forward motion, gate 22 marked entry to station 23 and gate 23 marked departure; for reverse motion the order was reversed. Every repeat recorded the two expected gate crossings. The mean time between the flanking crossings was 0.973 beats (SD 0.068) at dose 1 forward, 0.976 (SD 0.068) at dose 1 reverse, and 0.830 (SD 0.071) at dose 10 forward. The local law reported in G01-P02 predicts about 0.980 and 0.832 beats at doses 1 and 10, respectively. These comparisons support the expected shortening of the occupied-station step in these runs; they are not an independent high-precision fit of the law.

I defined a large gauge decrease in advance operationally as the beat-5 reading being at least 0.5 below the same repeat's time-zero reading. Counts were 9/400 forward (2.25%; Wilson 95% interval 1.19–4.22%) and 11/400 reverse (2.75%; 1.54–4.86%) at dose 1. Pooled, this is 20/800 (2.50%; 1.62–3.83%). At dose 10 forward, 13/400 (3.25%; 1.91–5.48%) met the criterion. Among threshold events, mean paired changes were −0.988, −1.014, and −1.030 units in those three conditions, respectively. The threshold-event counts are operational gauge outcomes, not direct observations of a microscopic event.

The dose-1 results add a balanced, gate-verified forward/reverse replication to the previous low-dose findings (G01-P11; G01-P12). The dose-1 and dose-10 forward counts are close to earlier passage-associated estimates, including the balanced dose study in G01-P09. However, the uncertainty at these event rates is substantial: these data neither demonstrate a dose dependence nor rule out modest dependence. Prior matched no-kiv studies reported no threshold decreases in their controls (G01-P04; G01-P11), but controls were not repeated here, so the present experiment alone cannot quantify a passage-associated excess. The beat-5-only gauge schedule also does not test persistence or resolve onset.

## Numbered claims and predictions

1. **Dose-1 direction comparison:** In these directly timed runs, threshold decreases occurred in 9/400 forward and 11/400 reverse passages. A larger matched direction comparison should show similar rates if there is no direction dependence; the present counts do not prove equality.
2. **Dose comparison unresolved:** The observed forward rates were 2.25% at dose 1 and 3.25% at dose 10. A balanced, gate-verified dose-by-direction experiment with matched no-kiv controls and larger samples should determine whether this difference reflects a dose effect or sampling variation.
3. **Magnitude:** Threshold events averaged approximately −1 unit at both tested doses. Follow-up event-level measurements should test whether this near-unit magnitude persists across doses rather than scaling with initial sarn.
4. **Transit:** The mean station-23 crossing interval shortened from 0.973 beats at dose 1 to 0.830 at dose 10, consistent with the established local transit prediction. New measurements at intermediate doses and in reverse should test the law with comparable gate precision.
5. **Scope:** Gauges were read only at beats 0 and 5, and no no-kiv arm was included. These runs do not establish onset, persistence, or a causal excess over contemporaneous controls.
